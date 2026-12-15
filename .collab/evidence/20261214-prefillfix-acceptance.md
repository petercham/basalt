# 20261214-prefillfix-acceptance — OPS-1214-PREFILLFIX-1 ③ 验收读数件（工程师席 engineer-15）

票＝OPS-1214-PREFILLFIX-1；租约 c855de4e；ANCHOR＝1fd444c1；开端 HEAD＝d485c509；读数时刻＝本机现跑（2026-12-14 上午·CST）。
性质＝**改后代码·本机形制**实测读数（＝票面 ③-1 注语口径）。

## ③-1 构建绿（退出码 0）

| 步骤 | 命令 | 读数 |
|---|---|---|
| 配置 | `cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DBASALT_MODELS=all -DCMAKE_CUDA_ARCHITECTURES=120 -DBUILD_TESTING=ON` | `-- Configuring done (8.7s)`／`-- Generating done (0.9s)`／exit 0 |
| 构建 | `cmake --build build -j 16` | exit **0**；改动 TU 重编＋`bin/basalt.exe`（203,768,320 B·06:51）重链在案 |

缓存坐实（build/CMakeCache.txt 现读）：BASALT_MODELS=all、BUILD_TESTING=ON、CMAKE_BUILD_TYPE=Release、CMAKE_CUDA_ARCHITECTURES=120、WERROR=OFF、CMAKE_GENERATOR=Ninja。
GPU＝NVIDIA GeForce RTX 5090（32,607 MiB）×1；toolkit＝CUDA 13.3 nvcc＋MSVC 14.42.34433＋Win SDK 10.0.26100；cmake 3.29.3；ninja；python 3.13.14（venv）。

## ③-2 E1 口径锚（改后现读 grep）

| 判据 | 读数 | 判定 |
|---|---|---|
| `grep -n "Clock::now() - r0" session_engine.cpp request_prefill.cpp` | 两文件各 **0 行** | ✓（原 :1702/:2118/:2166/:98 全换基准） |
| 读段起点赋值行号 ＞ RESUME printf 行号 | 赋值＝`request_restore.cpp:503`；RESUME printf＝`request_restore.cpp:502` | ✓ 503＞502 |
| `grep -n "1000.0 \* read_n / prompt_ms" request_finish.cpp` | **1 行**（:134） | ✓ 分母字段承载不变＝语义已换 |

`t_read` 全锚现读清单：声明 `request.hpp:160`；赋值 `request_restore.cpp:503`；消费 `request_prefill.cpp:98`（prompt_ms）、`session_engine.cpp:1702`（progress_line）、`:2118`、`:2166`（PL live）。
DONE 行字段数＝17（`request_finish.cpp:114-118` printf 格式串现读）＝F1 形制沿例；壳侧 `serve/` 面零改动（②-1 禁动面）。
`r0` 残留消费面现读＝仅 `request_restore.cpp:66`（赋值）＋`:494 runtime_.pp_t0 = r0`（pp_t0 全仓无消费者＝不触本票口径）＝读数分母面零残留。

## ③-3 E2 门锚（改后现读 grep）

| 判据 | 读数 | 判定 |
|---|---|---|
| `grep -n "o.batch > 1" src/models/qwen4exp/serve/qfn_read.cpp` | **0 行** | ✓ 硬门已细化 |
| 具名谓词行锚 | `qfn_read.cpp:149` `const bool batch_return_safe = o.batch <= 1 \|\| ver.loan_cpu_misses(ver.max_t());`；门内替代位 `:152` | ✓ 具名谓词＋行号（QA 现读复核面） |
| `grep -n "begin_loan_return(rt_.pf_parts\[0\], hist)" qfn_read.cpp` | **1 行**（`qfn_read.cpp:632`） | ✓ 兜底调用形制在位 |

`o.batch > 1` 全仓其余命中＝`kv.cpp:450`／`qfn_session.cpp:499,547`＝非 loan 归还门＝不在本票射程（如实登记不改动）。

## ③-4 E2 精度对照 — **受阻（环境阻断·如实申报）**

- 阻断读数：`nvidia-smi`＝RTX 5090 **31,374/32,607 MiB used**；进程面＝`basalt.exe` PID 41336（63 GB 提交内存）＝运行树引擎常驻占卡。
- 实跑证据＝本席按 ②-2 GPU 点名组现跑 `conversation_restore_test`（ctest exit 8）＝engine.log 末行：
  `basalt: error: RAM ran out loading (958 MiB free); the resident copy is only 0 MiB, so something else is holding the memory (other programs, or file pages read while loading)`
  → 引擎在 READY 前退出＝注入面不可达（非代码回归信号）。日志件＝`.scratch/OPS-1214-PREFILLFIX-1/ctest-gpu-named.log`（清理前在场）。
- 纪律约束＝票面「运行树 D:\Strata-toolkit 整树零触碰」＋候裁点 D-1（换件重启）＝另票归决策者＝本席不得停运行树腾卡＝不得双构建注入。
- 载体已备＝`tests/probes/prefillfix_accuracy.py`（`record`／`diff` 两段；剧本＝`--serve --max-running 3`＋temperature=0＋固定 seed 20261214＝slot0/slot1 两路 96-token 解码在跑时投 slot2 4096-token 长 prompt 读＝loan lend/归还面激活＝谓词在射程；输出逐请求 token 序列 JSON＋IDENTICAL/DIFFER 判定与退出码）。
- 复跑形制（主理排让位窗／双机）：
  1. `git worktree add .scratch/OPS-1214-PREFILLFIX-1/anchor 1fd444c1` → 同②-2 配置构建 → 基线 `bin/basalt.exe`；
  2. 改后件＝本票 HEAD `bin/basalt.exe`；
  3. `python tests/probes/prefillfix_accuracy.py record --engine <基线exe> --model D:/models/Qwen/basalt-pack/Qwen3.8-FN-ISTA-IQ3_S.basalt --out .scratch/OPS-1214-PREFILLFIX-1/before.json`；同法 `--engine <改后exe> --out after.json`；
  4. `python tests/probes/prefillfix_accuracy.py diff --a before.json --b after.json` → exit 0＝IDENTICAL＝③-4 绿；exit 1＝任一请求 token 序列不一致＝票红开 DEF 票（票面③-4 判定）。
- 形制风险注记：E1 面＝仅计时赋值＋printf 分母（零触采样路径）＝不改 token 序列；E2 面＝同步回填→异步归还＝并发形制变化＝③-4 是其唯一机械判定面＝复跑不可省。

## ③-5 回归读数

### CPU（票面②-2 原命令）

`ctest --test-dir build -L cpu -LE avx512 -j 4 --output-on-failure --timeout 300`
＝`99% tests passed, 2 tests failed out of 156`／`Total Test time (real) = 91.13 sec`／1 Skipped（`inkling2_tokenizer_test`）。

- 失败 2 枚＝`qwen4exp_kv_line_test`／`qwen4exp_dense_i8_test`＝**非代码失败＝沙箱执行拦截**：
  - 构建面＝两 exe 链接绿（`cmake --build build --target …` exit 0＋exe 落盘时间戳现读在案）；
  - ctest 面＝`***Not Run`／复跑 `BAD_COMMAND`；直接调＝`Permission denied`／`拒绝访问`（bash、cmd //c、PowerShell `&`、Start-Process 四路同拒＝本会话沙箱对新落盘 exe 的执行策略）；
  - 相关性＝两源件＝纯 host 字符串/查表断言（`tests/models/qwen4exp/serve/kv_line_test.cpp`＝elastic KV 行文本；`tests/models/qwen4exp/cli/kv_batch_test.cpp`＝kv_has_batch_kernels 查表）＝与本票改动面零相关；
  - 复跑形制＝主窗 `ctest --test-dir build -R "qwen4exp_kv_line_test|qwen4exp_dense_i8_test"`。
- 票面③-5 点名的 loan/prefill/restore 相关在册件（`loan_moves_test`／`image_loan_test`／`engine_session_test`／`load_summary_test`／`prompt_parts_test`）＝CPU 集内**全绿**（ctest-cpu.log Passed 行在册）。

### GPU 点名组 — 受阻（同③-4 阻断）

`ctest --test-dir build -L gpu -R "conversation_restore_test|reply_checkpoint_test|sleep_wake_test|batch_spec_identity_test"`：四枚均已注册（ctest -N 现读＝#143 sleep_wake／#144 batch_spec_identity／#146 reply_checkpoint／#147 conversation_restore；模型 pack 已在缓存＝`BASALT_BATCH_IDENTITY_MODEL`/`BASALT_SLEEP_WAKE_MODEL`＝`D:/models/Qwen/basalt-pack/Qwen3.8-FN-ISTA-IQ3_S.basalt`）＝**跑不起＝引擎装载撞运行树占卡**（conversation_restore_test 实测＝engine exited before READY＋RAM ran out）。复跑随③-4 让位窗。

### 壳侧 pytest

`python -m pytest serve/tests -q`＝`12 failed, 1918 passed, 54 skipped, 2896 subtests passed in 405.57s`。
12 枚失败逐枚归因（明细件＝.scratch/pytest-fails-detail.log，清理前在场）＝**全部环境性**：

| 失败用例 | 归因 |
|---|---|
| test_crash_traceback.py::test_a_segfault_after_the_server_is_imported_dumps_a_python_traceback | POSIX 信号语义（断言 `-11 != 11`＝Win 无 SIGSEGV 退出码形制） |
| test_death_note.py ×2 | `module 'signal' has no attribute 'SIGKILL'`（Win 无 SIGKILL） |
| test_image_sources.py::test_http_url_on_the_lan | LAN 图 URL HTTP 403（本机网络面） |
| test_lifecycle.py ×2 (SUBFAILED) | POSIX 错误串（`[WinError 2]` vs `'no-such-engine'`） |
| test_lifeline.py ×2 | `os.setpgid` 不存在（POSIX-only） |
| test_protocol_facts.py::RequestLines ×3 | 沙箱临时文件锁（`PermissionError [WinError 32] … engine.log`＝sitecustomize shim 占用）＝非解析面断言失败 |
| test_server.py::OwnPage::test_a_trusted_origin_is_server_s_own_page | 本机 origin/网络面 |
| test_totals_paths.py::test_each_model_gets_a_lowercase_file_without_spaces | POSIX 路径硬编码（`'\m\…'` != `'/m/…'`＝Windows 分隔符） |

判定＝无一枚落 DONE 行/进度行字段解析面（`serve/service.py` 解析面沿 17 字段＝F1 未改）＝壳侧断言面未因本票语义变更报错；`serve/` 面零改动复算见 ③-6。

## ③-6 零越界

- `git diff --name-only 1fd444c1..HEAD`（commit 后现读）＝本票五枚 src＋`tests/probes/prefillfix_accuracy.py`＋本票回执＋本读数件＝**全落 ②-1 声明闭集**。
- ∩ 闭集补集＝空；∩ {tests/**（prefillfix* 白名单除外）, docs/**, serve/**, include/**}＝**空** ✓。
- 他票 untracked 件（`.collab/decisions/REPORT-20261213-KVMEAS-FULL.md`、`.scratch/QA-OPS-1213-KVMEAS-P2/`、`.scratch/sop/`）＝未触碰、未入库（保持 untracked）。
- 运行树 `D:\Strata-toolkit`＝零写入（仅 nvidia-smi/tasklist 进程面观测）。

## ③-7 临时面

收口时 `ls .scratch/OPS-1214-PREFILLFIX-1 2>/dev/null | wc -l`＝**0**（本轮读数件已转录入本文件与回执，临时件清理）。

## 明文 key 自查

入库面（本件＋回执＋探针＋src diff）key 本体正则自查＝**0 命中**；探针剧本 token 为伪随机整数 id（1000–30000 域）＝无凭据样值。
