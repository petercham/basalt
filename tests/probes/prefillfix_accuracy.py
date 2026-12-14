#!/usr/bin/env python3
"""OPS-1214-PREFILLFIX-1 ③-4 精度对照探针（工程师席·白名单 prefillfix*）。

两用法：
  record  --engine <bin> --model <pack> --out <json> [--args ...]
      起引擎（--serve --max-running 3＝batch>1 激活面），跑固定剧本，落逐请求输出 token 序列 JSON。
  diff    --a <json> --b <json>
      逐请求 token 序列比对：全等＝退出码 0（IDENTICAL）；任一不一致＝退出码 1 并打首个差。

剧本（确定性＝seed=20261214 伪随机 id＋temperature=0）：
  R0：先灌两路长解码（slot0/slot1 各 96 token 解码窗在跑）；
  R1：随后 slot2 投一段 ~4096 token 长 prompt 读——读与两路 in-flight window 并行
      ＝loan lend/归还面被激活（E2 门放开后走异步归还；E1 只动读数计时不动采样路径）。
  每路 BADM/BDONE 收 T/BT 行 token 序列。零第三方依赖（标准库）。
"""
from __future__ import annotations

import argparse
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

SEED = 20261214
DECODE_TOKENS = 96
READ_PROMPT_TOKENS = 4096


def ids_of(n: int, tag: int) -> list[int]:
    rnd = random.Random(SEED + tag)
    return [rnd.randrange(1000, 30000) for _ in range(n)]


class Engine:
    def __init__(self, cmd: list[str], log_path: Path):
        self.log = open(log_path, "w")
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=self.log, text=True, bufsize=1)
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError(f"engine exited before READY (see {log_path})")
            if line.startswith("READY"):
                break

    def send(self, line: str) -> None:
        self.p.stdin.write(line + "\n")
        self.p.stdin.flush()

    def read(self) -> str:
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError("engine exited unexpectedly")
        line = line.rstrip("\n")
        if line.startswith("ERR"):
            raise RuntimeError(line)
        return line

    def stop(self) -> None:
        try:
            self.send("QUIT")
            self.p.wait(timeout=60)
        except Exception:
            self.p.kill()
        finally:
            self.log.close()


def collect(eng: Engine, until: str = "BDONE") -> tuple[list[int], str]:
    toks: list[int] = []
    finish = ""
    while True:
        f = eng.read().split()
        if f[0] == "T":
            toks.append(int(f[1]))
        elif f[0] == "BT":
            toks.extend(int(x) for x in f[2:])
        elif f[0] == "BADM":
            if until == "BADM":
                return toks, "admitted"
        elif f[0] == "BDONE":
            return toks, f[4] if len(f) > 4 else "done"


def record(args) -> int:
    a = ids_of(512, 1)
    b = ids_of(512, 2)
    c = ids_of(READ_PROMPT_TOKENS, 3)
    with tempfile.TemporaryDirectory(prefix="basalt_prefillfix_") as tmp:
        eng = Engine([args.engine, "--model", args.model, "--serve", "--max-running", "3",
                      "--max-context", "16384", "--conversation-cache-mib", "256",
                      *args.engine_args], Path(tmp) / "engine.log")
        out: dict[str, object] = {"model": args.model, "seed": SEED, "requests": {}}
        try:
            # R0/R1: two decode streams occupy slots 0/1 (batch windows running)
            eng.send(f"BGEN 0 {DECODE_TOKENS} temperature=0 seed={SEED} {','.join(map(str, a))}")
            t0, f0 = collect(eng)
            eng.send(f"BGEN 1 {DECODE_TOKENS} temperature=0 seed={SEED} {','.join(map(str, b))}")
            t1, f1 = collect(eng)
            # R2: long prompt read beside the two running streams (loan return window active)
            eng.send(f"BGEN 2 64 temperature=0 seed={SEED} {','.join(map(str, c))}")
            t2, f2 = collect(eng)
            out["requests"] = {
                "r0_slot0": {"tokens": t0, "finish": f0},
                "r1_slot1": {"tokens": t1, "finish": f1},
                "r2_longread": {"tokens": t2, "finish": f2},
            }
        finally:
            eng.stop()
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"recorded -> {args.out}")
    return 0


def diff(args) -> int:
    A = json.loads(Path(args.a).read_text(encoding="utf-8"))
    B = json.loads(Path(args.b).read_text(encoding="utf-8"))
    bad = 0
    keys = sorted(set(A["requests"]) | set(B["requests"]))
    for k in keys:
        ta = A["requests"].get(k, {}).get("tokens", [])
        tb = B["requests"].get(k, {}).get("tokens", [])
        if ta == tb:
            print(f"{k}: IDENTICAL ({len(ta)} tokens)")
        else:
            bad += 1
            i = next((i for i, (x, y) in enumerate(zip(ta, tb)) if x != y), min(len(ta), len(tb)))
            print(f"{k}: DIFFER at {i}: a={ta[i:i+8]} b={tb[i:i+8]}")
    if bad == 0:
        print("prefillfix accuracy diff: IDENTICAL")
        return 0
    print(f"prefillfix accuracy diff: {bad} request(s) differ = RED")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode", choices=["record", "diff"])
    ap.add_argument("--engine")
    ap.add_argument("--model")
    ap.add_argument("--out")
    ap.add_argument("--a")
    ap.add_argument("--b")
    ap.add_argument("--engine-args", nargs="*", default=[])
    args = ap.parse_args()
    if args.mode == "record":
        if not (args.engine and args.model and args.out):
            ap.error("record needs --engine --model --out")
        return record(args)
    if not (args.a and args.b):
        ap.error("diff needs --a --b")
    return diff(args)


if __name__ == "__main__":
    sys.exit(main())
