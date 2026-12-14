# 20261215-upgrade073-cherrypick — 升版票 cherry-pick 与锚点读数件（OPS-1215-UPGRADE073-1）

席位＝engineer-16；worktree＝`.scratch/OPS-1215-UPGRADE073-1/upgrade`（branch=upgrade/v0.7.3）。

## 分支形制（③-1 前置读数）

- `git worktree add .scratch/OPS-1215-UPGRADE073-1/upgrade -b upgrade/v0.7.3 v0.7.3` exit 0；worktree HEAD＝`fc721dec2`（tag v0.7.3 现读相符）。
- 主工作树 `git rev-parse --short HEAD`＝`381b1d736`（branch=main）＝开端读数零动。
- `git tag --list 'v0.7*'`＝v0.7.0/v0.7.1/v0.7.2/v0.7.3 四枚不变。
- 母票派工串所指 worktree 路径形制＝票面 ②-2 `.scratch/OPS-1215-UPGRADE073-1/upgrade`（照票面，非仓外路径）。

## cherry-pick 过程读数

- `git cherry-pick 146995ccf`（单枚补丁笔）→ 自动合并成功面＝`request.hpp`／`request_restore.cpp`／`request_prefill.cpp`／`session_engine.cpp`＋新增件三枚（evidence／RET／`tests/probes/prefillfix_accuracy.py`）；唯一冲突＝`UU src/models/qwen4exp/serve/prompt_read.cpp`。
- 冲突型＝rename＋content：git 已按 rename 检测把 `qfn_read.cpp` 补丁映射到 `prompt_read.cpp`（modify/modify content 冲突，非 modify/delete）。冲突块＝`begin_loan_return` 门段。
- 差异根因现读（非臆造）：
  1. 更名＝`1ceae23cc qfn prefix is gone from file and type names`（v0.7.2..v0.7.3 段）＝类名 `QfnEngine`→`Engine`；
  2. `pipe_on` clause 在 v0.7.3 门内已不存在＝`7b0a6fa38 qwen4exp: drop the one-slot pair path` 移除此前经 fork 侧 community 笔 `36ce9ad1c` 引入的该 clause（v0.7.3 已含 `36ce9ad1c`＝`git merge-base --is-ancestor 36ce9ad1c v0.7.3`＝YES）。
- 解法＝按票面 ②-3 语义重放（非逐字节搬）：保留 v0.7.3 侧 `Engine::` 类名与门内 clause 集（不含 pipe_on），落补丁语义＝`o.batch > 1` 硬门 → 具名谓词 `batch_return_safe = o.batch <= 1 || ver.loan_cpu_misses(ver.max_t())`＋注释按新形制改写（注释内 `qfn_slots.cpp` 指称随更名改注 `slots.cpp`）。
- `git cherry-pick --continue` exit 0 → 补丁落位 commit＝`7e4d0b4aa`（父＝`fc721dec2`）。

## 谓词原语在 v0.7.3 在场性现读（E2 可平移前提）

- `include/basalt/models/qwen4exp/decode/verify.hpp:209` `int max_t() const`＋`:219` `bool loan_cpu_misses(int segmented_rows = 0) const`＝原语形制不变（母票补丁依赖成立）。
- `batch.cpp:292` `finish_loan_return(!ver.loan_cpu_misses(R), e)`＝每轮窗复核在位（(a) 二层链）。
- `slots.cpp:158-159` `room_take()` 首行 `if (loan_return_.state.active()) return;`＝(c) 槽地址钉死在位。
- `prompt_read.cpp:255/261` `finish_loan_return`→`res_put(d_res)`＝(b) 单点发布在位。
- `loan_moves.hpp:41/45` `protected_experts`／`reserves()`＝(d) ranked swaps 跳过在途专家在位。

## E2 锚（③-5 升版分支现读）

- `grep -n "o.batch > 1" src/models/qwen4exp/serve/prompt_read.cpp`＝**0 行**。
- 具名谓词行锚＝`:149` `const bool batch_return_safe = o.batch <= 1 || ver.loan_cpu_misses(ver.max_t());`＋`:152` 门内 `!batch_return_safe ||`。
- 兜底 refill＝`grep -n "begin_loan_return(rt_.pf_parts\[0\], hist)"`＝1 行（:651＝票面登记 :643＋行锚漂移相符）。

## E1 锚（③-4 升版分支现读）

- `grep -n "Clock::now() - r0" src/program/serve/session_engine.cpp src/program/serve/request_prefill.cpp`＝**0 行**（全仓 `grep -rn "now() - r0" src/`＝0 行）。
- 起点赋值行＝`request_restore.cpp:507` `t_read = Clock::now();` **＞** RESUME printf 行号 `:506`（票面现读 :506 相符）。
- 四处分母换基准＝`session_engine.cpp:1732/2157/2205`＋`request_prefill.cpp:104`（与票面冲突面登记行锚逐一相符）。
- finish 承载＝`grep -n "1000.0 \* read_n / prompt_ms" request_finish.cpp`＝1 行（:134）。

## 内建等价核查（D-1 前提读数）

- 补丁落位后 E1/E2 锚均按补丁语义在位＝**0.7.3 无内建等价在场**（上游四处 r0 分母原样＋`o.batch > 1` 原样＝cherry-pick 全冲突面仅此一处＝与票面起草登记相符）＝D-1 未触发。

## 构建配置读数

- ②-2 配置命令在 MSVC 环境下 exit 0（vcvars64 通道触沙箱 reg.exe 黑名单＝改手动 INCLUDE/LIB/PATH 注入同效形制＝编译器＝MSVC 14.51.36231＋Win SDK 10.0.26100＋CUDA 13.3 nvcc；Ninja；BASALT_MODELS=all＋BUILD_TESTING=ON＋CUDA arch 120＋WERROR=OFF）。
- 构建 `-j 8`（RAM free≈7.45 GiB 现读＋8787 引擎在岗＝并行度自调保守值）。

## CPU 回归用例差集（③-3 前置·ctest -N -L cpu -LE avx512 现读）

- v0.7.3（升级 worktree）＝162 枚；main 基线（v0.7.2＋补丁）＝156 枚。
- 新增 6 枚（0.7.3 侧独有）＝`admission_floor_test`／`pipe_gate_test`／`qwen4exp_peer_deal_test`／`qwen4exp_phase_sampler_test`／`qwen4exp_prefill_tap_slot_test`／`qwen4exp_reading_claims_test`。
- 减少 0 枚。母票基线读数对照＝`99% passed, 2 failed out of 156`（失败＝`qwen4exp_kv_line_test`／`qwen4exp_dense_i8_test`＝沙箱执行拦截非代码失败，QA-ACCEPT 在册）。

## 构建完工读数（③-2）

- `cmake --build build -j 8` exit **0**（末行 [1339/1340] Linking `mid_chain_hold.exe`；全量 1340 目标）。

## CPU 回归完工读数（③-3）

- `ctest --test-dir build -L cpu -LE avx512 -j 4 --output-on-failure --timeout 300`＝`98% tests passed, 3 tests failed out of 162`／`Total Test time = 113.31 sec`／1 Skipped（`inkling2_tokenizer_test`＝沿例）。
- 母票基线两枚沙箱拦截失败（`qwen4exp_kv_line_test`／`qwen4exp_dense_i8_test`）＝本窗**转绿**（Passed 行在册）＝沙箱 exe 执行策略窗间差异＝非代码面。
- 本窗失败 3 枚逐枚归因（全部环境性·无一落 E1/E2/loan 语义面）：
  1. `layout_check_test`（BAD_COMMAND）＝exe 已链接落盘（`build/layout_check_test.exe`＋.obj 在册）＝复跑 `Permission denied`（bash＋PowerShell 两路同拒）＝同母票 kv_line/dense_i8 拦截形制（沙箱对新落盘 exe 执行策略）；复跑形制＝主窗 `ctest --test-dir build -R "layout_check_test|gpu_select_test"`。
  2. `gpu_select_test`（BAD_COMMAND）＝同上（`build/gpu_select_test.exe` 落盘＋两路拒绝访问）。
  3. `community_row_fix_test`（Failed）＝失败点＝`subprocess.run([exe, "--ids", *files])` 抛 `FileNotFoundError: [WinError 206] 文件名或扩展名太长`＝命令行超 Windows 32767 字符上限。现读成因＝该测试把 docs/community 全部 run 文件路径拼入单条命令行＝0.7.3 侧 run 文件 339→376 枚＋本 worktree 路径深度每文件再增 ~36 字符（估算 ~45K 字符）。测试件与文件集来源＝`36ce9ad1c`（已在 v0.7.3 史账）＝非本补丁触点；母票窗在册未失败＝同件不同数据量/路径深度＝环境性＋基线数据增长交互项＝具名登记非回归（上游修否归 QA/架构裁定面）。
- 用例差集具名（不退红对照面）：162 枚 vs 母窗 156 枚＝新增 6 枚（`admission_floor_test`／`pipe_gate_test`／`qwen4exp_peer_deal_test`／`qwen4exp_phase_sampler_test`／`qwen4exp_prefill_tap_slot_test`／`qwen4exp_reading_claims_test`＝0.7.3 上游新增用例＝本窗全绿）＋减少 0 枚＝差集如实登记无少跑。
- 母票点名的 loan/prefill/restore 相关在册件在新基线全绿（Passed 行在册）。

## 壳侧 pytest 完工读数（③-3 附）

- `python -m pytest serve/tests -q`＝`18 failed, 1962 passed, 54 skipped, 2915 subtests passed in 418.83s`（python 3.13.14 env＋pytest 9.2.0）。
- 失败 18 枚归因表：与母票 12 枚同面＝crash_traceback×1（POSIX 信号语义）／death_note×2（Win 无 SIGKILL）／image_sources×1（LAN 403）／lifecycle SUBFAILED×2（POSIX 错误串）／lifeline×2（无 os.setpgid）／protocol_facts×3（沙箱临时文件锁）／totals_paths×1（POSIX 路径硬编码）＝12 枚中 11 枚复现（母票 `test_server.py::OwnPage` 本窗转绿＝网络面窗间差异）；＋新增 6 枚＝`test_salty_api.py::Index` ×6＝测试件＝v0.7.3 新增（v0.7.2 不存在＝`git cat-file -e` 现读），六枚同一失败点＝setUp `symlink_to` 抛 `OSError [WinError 1314] 客户端没有所需的特权`＝本机非管理员无 symlink 特权＝环境性。
- 判定＝无一枚落 DONE 行/进度行字段解析面（F1 17 字段沿例）＝壳侧不因 E1/E2 语义迁移报错。

## GPU 面（候让位窗·不跑不判）

- GPU 点名组＋精度对照（`tests/probes/prefillfix_accuracy.py` record×2＋diff）＝候主理让位窗（8787 引擎在岗＋RAM free≈7.45 GiB 现读＝引擎装载必撞）。复跑形制沿母票在册（worktree 基线件 vs 本分支件对跑）＝本票不跑不判＝如实登记。
