# RET-OPS-1214-PREFILLFIX-1-P1 — 工程师席回执（E1+E2 施工腿）

票＝OPS-1214-PREFILLFIX-1（全量档）；租约 c855de4e；ANCHOR＝1fd444c1。

## 开端回执

- 开端 HEAD＝`d485c509e100e45bb8e4da46b23cfd7b9f979468`（branch=main）。
- `git diff --name-only 1fd444c1..HEAD`＝仅 .collab/config/seat-permissions.json、.collab/ledger/{leases,ledger}.jsonl、.collab/tickets/OPS-1214-PREFILLFIX-1.md 四枚＝主理开票/签租约件，代码面零差＝基线代码态＝ANCHOR。
- 工作树未跟踪件：.collab/decisions/REPORT-20261213-KVMEAS-FULL.md、.scratch/QA-OPS-1213-KVMEAS-P2/、.scratch/sop/＝他票遗留，不入本票写域、不触碰。
- 环境：GPU＝NVIDIA GeForce RTX 5090 32607MiB ×1；CUDA 13.3 nvcc＋MSVC 14.42；cmake 3.29.3；ninja；python 3.13.14；nproc=32。
- build/ 仅存中断 configure 残骸（CMakeCache.txt+CMakeFiles，无对象缓存；缓存内 BASALT_MODELS=qwen4exp≠票面 all）＝按 ②-2 票面口径全新配置。

（完工段随后 append。）

---

## 完工段（接管席 engineer-15 append·回流四型＝完成·③-4/GPU 面受阻如实申报）

- 接管性质＝前席半品＋本席实测收口；席位＝engineer-15（一票一新鲜实例·前席实例未复用＝前席落盘半品经逐文件核对后由本席核验承继）。
- 回流四型＝**完成**：代码腿（E1＋E2）全落且 ③-1/③-2/③-3/③-6/③-7 全绿；③-4 精度对照＋GPU 点名组＝环境受阻（运行树占卡·纪律禁停）＝如实申报＋复跑形制在册；③-5 CPU 集 153/156 绿＋2 枚沙箱不可跑逐枚标注。

### 一、在飞半品逐文件核对结论（不得默认采信→逐条对照票面②-3/②-4＋E1/E2 口径）

| 件 | 核对 | 处置 |
|---|---|---|
| `request.hpp`（+t_read 字段声明） | ②-1 闭集内声明面＝r0/prompt_ms 同款 protected 字段 | **保留** |
| `request_restore.cpp:503` `t_read = Clock::now();` | ②-3 钉点①＝落 RESUME printf(:502) 后、restore() 返回前＝逐字符合 | **保留** |
| `request_prefill.cpp:98` | `prompt_ms = now − t_read`＝②-3 钉点②符合 | **保留** |
| `session_engine.cpp:1702/2118/2166` | 进度行三处分母换 t_read·分子 `at_pos − resume` 不变·DONE/PP/PL 字段数零改（F1）＝①E1 口径符合 | **保留** |
| `qfn_read.cpp:140-152` | `o.batch > 1` 硬门→具名谓词 `batch_return_safe`（:149）；门内其余 clauses 19 枚逐枚原样在位（＝②-4 钉点①＋谓词底线 (d)）；:141 注释随新形制改写（(e)）；:632 兜底 refill 形制不变（②-4 钉点③） | **保留** |
| `tests/probes/prefillfix_accuracy.py` | ③-4 载体形制（record/diff·IDENTICAL 判定·退出码语义）符合＝白名单命名在位 | **保留** |

本席代码面增补＝**无**（半品全部核对通过＝零重做零回退）；本席增量＝③ 全套实测读数＋(a)-(e) 对码自证＋读数件/回执/commit。

### 二、E2 安全谓词 (a)-(e) 逐条对码自证

- **(a) 归还中槽位专家不被任一 in-flight window 读取**：放开 batch>1 仅当 `ver.loan_cpu_misses(ver.max_t())`（verify.hpp:185-188＝tail_on＋无路由先验/跳过＋segmented_rows≤dm_rows 且 batch_dm_ 在场）＝「planner 最宽可行窗仍走 device-planned CPU-miss 读法」；超 dm_rows 的宿主规划窗＝谓词假＝门关。在飞期间槽专家在 host_res 驻留表记 not resident（job.state.begin 标记），窗按 CPU 副本读；每轮窗前 `batch.cpp:224` `finish_loan_return(!ver.loan_cpu_misses(R), e)` 按实际行数复核＝不吃 CPU-miss 即等完全发布。保留语义＝`LoanReturn::reserves`（qfn_engine.hpp:227→loan_moves.hpp:45）＋ranked swaps 输入面 `protected_experts`（tiers.cpp:183／qfn_session.cpp:583）跳过在途专家。
- **(b) residency 发布仍只经 serving 线程单点**：本改动零触 `finish_loan_return`（qfn_read.cpp:246-）＝发布仍只经 serving 线程 `res_put(d_res)`(:252)；worker 线程体（:205-208）＝copy＋event record/sync＝无驻留表写；`batch.cpp:24` `round_begin` 首行 residency_pending 前置闸未动＝qfn_engine.hpp:214 注释不变量零削弱。
- **(c) 归还在飞槽地址钉死覆盖面不变**：`qfn_slots.cpp:157` `room_take()` 首行 `if (loan_return_.state.active()) return;` 在位未动；谓词只改门准入＝job 活动周期与 regrow 闸零改动。
- **(d) 门内其余 clauses 一律保留**：现读 qfn_read.cpp:151-156＝`!loan_return_ready_`／`!loan_part_complete_`／`o.reproducible`／`o.adapt_swaps == 0`／`o.no_pool`／`o.diag_fixed_experts`／`turns`／`pipe_on`／`!stages.empty()`／`peer.valid()`／`!xpeers.empty()`／`!ver.loan_cpu_misses()`（solo 面）／`d_res == nullptr`／`p.cache != &xcache`／`p.own != nullptr`／`p.lent.empty()`／`srcp != &src`／`ba_job`／`xq_stage != 0`／`!pending.empty()`／`job.state.active()`／`job.residency_pending`＝逐枚在位；逐槽 pageable/file-backed 回落（:167-171）在位。
- **(e) 注释与门条件一致**：原「Only the single-slot doorbell path…」已改写为 batch 窗覆盖条件说明（现 :140-148）＝QA 判词核面。
- 保守性＝谓词不满足（host-planned 宽窗/路由先验/dm 缺席/任何不确定）＝门假＝落同步 refill 兜底＝旧行为零丢失。

### 三、③ 逐条读数摘要（全量读数＝`.collab/evidence/20261214-prefillfix-acceptance.md`）

- ③-1 构建绿 ✓＝②-2 配置 exit 0＋`cmake --build build -j 16` exit 0（bin/basalt.exe 重链在案）。
- ③-2 E1 锚 ✓＝`Clock::now() - r0`＝0 行；起点赋值 :503＞RESUME :502；`1000.0 * read_n / prompt_ms`＝1 行。
- ③-3 E2 锚 ✓＝`o.batch > 1`＝0 行；谓词 :149/门位 :152 具名在位；兜底调用 1 行（:632）。
- ③-4 精度对照 **受阻**＝运行树引擎占卡（nvidia-smi 31.4/32.6 GiB used＋basalt.exe PID 41336）＝双构建注入不可达（实跑证据＝conversation_restore_test engine.log「RAM ran out loading」）＋纪律＝运行树零触碰/D-1 另票＝不停树腾卡；复跑形制四步在册（worktree anchor 1fd444c1 双构建＋prefillfix_accuracy.py record/diff）＝候主理排让位窗；任一不一致＝票红开 DEF（票面判定不改）。
- ③-5 回归＝CPU `ctest -L cpu -LE avx512` 153/156 绿＋1 skip＋2 枚（kv_line/dense_i8 host 纯断言件）沙箱 exe 执行拦截未跑（链接绿＋四路执行同拒读数在册＝复跑一行命令在册）；GPU 点名组四枚注册在位但受阻同③-4；壳侧 pytest 1918 passed/54 skipped/12 failed＝12 枚逐枚归因全为 Win/沙箱环境性（POSIX 信号/路径 7＋临时文件锁 4＋LAN 403 1）＝零枚触 DONE 行解析面。
- ③-6 零越界 ✓＝commit 后 `git diff --name-only 1fd444c1..HEAD` 全落 ②-1 闭集；∩禁动面＝空；他票 untracked 件未触碰；运行树零写入。
- ③-7 ✓＝commit 后 .scratch/OPS-1214-PREFILLFIX-1 清空＝0。
- ③-8＝候主理排 QA（fresh eyes 面＝grep 现跑＋(a)-(e) 对码＋③-4 复跑件＋口径逐字核对＋闭集复算）。

### 四、遗留与申报

- 受阻两项＝③-4＋GPU 点名组＝同因（占卡）＝同窗复跑（让位窗或双机）＝代码落 main 不阻塞、但**票全绿判定候该两项复跑读数**＝呈主理排窗。
- 候裁点 D-1（部署换件）未执行＝另票归决策者（票面候裁点段沿例）。
- 明文 key 入库面自查＝0；append-only＝本段 append 无回改；commit 不 push。
