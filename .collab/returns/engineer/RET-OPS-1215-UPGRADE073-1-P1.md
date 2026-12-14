# RET-OPS-1215-UPGRADE073-1-P1 — 工程师席回执（升版票施工腿：建分支＋cherry-pick＋构建回归）

票＝OPS-1215-UPGRADE073-1（全量档）；租约 78a3dc4e196（leases.jsonl 现读在册＝path_globs 与票面租约段一致）；席位＝engineer-16（一票一新鲜实例）。

## 开端回执

- 开端 HEAD＝`381b1d736`（branch=main，`git rev-parse --short HEAD` 现读）。票面 ANCHOR＝55819c3bc＝其后治理笔在册＝main 史账本席零动。
- tag 现读＝`v0.7.0 / v0.7.1 / v0.7.2 / v0.7.3` 四枚在位；`v0.7.3`→`fc721dec2`（`git log --oneline -1 v0.7.3` 现读相符）。
- 补丁笔现读＝`146995ccf OPS-1214-PREFILLFIX-1 dev leg: E1 … E2 …`（母票完工笔在册）。
- 工作树未跟踪件：`.collab/decisions/REPORT-20261213-KVMEAS-FULL.md`、`.scratch/QA-OPS-1213-KVMEAS-P2/`、`.scratch/sop/`＝他票遗留，不入本票写域、不触碰。
- 环境：RAM 现读 free≈7.45 GiB / total 95.15 GiB（8787 引擎在岗）＝构建并行度自调保守值；CPU 32 核；CUDA/ninja/cmake 沿母票同环境。
- 票体四字段获取＝票原件 `.collab/tickets/OPS-1215-UPGRADE073-1.md` 全文现读成功（114 行，无敏感值拦截＝无需 sed 备用通道）。
- 冲突面票面登记核实（本席现读）：`git show v0.7.3:src/models/qwen4exp/serve/prompt_read.cpp` 通道于解冲突步现读重定行锚。

---

## 完工段（回流四型＝完成）

回流四型＝**完成**：分支形制＋补丁落位＋构建绿＋CPU 回归不退红＋E1/E2 锚在新基线在位＋差异清单在册；GPU 面＝候让位窗（票面在册＝不卡本票收口）。

### 一、施工摘要

- 分支＝`upgrade/v0.7.3`（母链含 `fc721dec2`＝tag v0.7.3）；worktree＝`.scratch/OPS-1215-UPGRADE073-1/upgrade`（照票面 ②-2 形制）。
- 补丁落位 commit＝`7e4d0b4aa`（`git cherry-pick 146995ccf` 单枚＋解一处冲突）；读数件 commit 随后。
- 唯一冲突＝`prompt_read.cpp` 门段（rename 检测自动映射成功＝content 冲突）。解法＝按票面 ②-3 语义重放：类名随 v0.7.3（`Engine::`）、门内 clause 集随 v0.7.3（`pipe_on` 已被上游 `7b0a6fa38` 移除＝不复活）、补丁语义（`batch_return_safe` 谓词＋注释改写）全落。
- 内建等价核查＝E1 四处 r0 分母原样＋`o.batch > 1` 原样＋谓词原语（`verify.hpp:209 max_t()`／`:219 loan_cpu_misses()`）形制不变＝**无内建等价＝补丁全量保留＝D-1 未触发**。
- E2 (a)-(e) 安全底线新基线逐条重证（非照抄母票）＝(a) `batch.cpp:292` 每轮窗复核＋residency not-resident 表记；(b) 发布单点 `prompt_read.cpp:255→res_put`；(c) `slots.cpp:158` room_take 钉死；(d) 门内其余 clauses 逐枚保留（v0.7.3 侧集）＋`loan_moves.hpp:41/45` reserves 面；(e) 注释随新形制改写。现读证据行锚入读数件。

### 二、③ 逐条读数

| 判据 | 读数 | 态 |
|---|---|---|
| ③-1 分支形制 | 母链含 fc721dec2（`--is-ancestor` YES）；main HEAD＝381b1d736 零动；tag 四枚不变；主工作树 branch＝main | 绿 |
| ③-2 构建绿 | 配置 exit 0＋`cmake --build build -j 8` exit 0（1340 目标全量） | 绿 |
| ③-3 回归不退红 | ctest cpu＝159/162 绿（98%）＋3 枚环境性归因在册；差集 162 vs 156＝上游新增 6 枚全绿＋减少 0；pytest 18 枚失败逐枚归因（11 枚沿母票同因＋6 枚＝0.7.3 新测试件 symlink 特权缺失＋1 枚转绿）＝无一落解析面 | 绿（环境性失败具名） |
| ③-4 E1 锚 | `"Clock::now() - r0"` 两文件＝0 行（全仓 src＝0）；起点赋值 `:507` ＞ RESUME printf `:506`；finish 承载 1 行（:134） | 绿 |
| ③-5 E2 锚 | `o.batch > 1`＝0 行；谓词 `:149`＋门内 `:152`；兜底 `begin_loan_return(rt_.pf_parts[0], hist)`＝1 行（:651） | 绿 |
| ③-6 差异清单 | 入本回执第三节；`git diff --name-only v0.7.3..upgrade/v0.7.3`＝8 枚全落 ②-1 闭集（∩补集＝空） | 绿 |
| ③-7 零越界 | 差集 ∩ {tests(非prefillfix)/docs/serve/include}＝空；main/tag/运行树零触碰（构建测试全在 worktree 内） | 绿 |
| ③-8 scratch 清理 | worktree 现随 QA fresh eyes 复跑＋GPU 让位窗复跑在场＝收口时 `git worktree remove .scratch/OPS-1215-UPGRADE073-1/upgrade`＋目录归零（清理步在册·非现势） | 候收口步 |
| ③-9 QA | 候主理排 fresh eyes 腿 | 候排 |

### 三、rebase 差异清单（逐项＝文件·冲突型·解法·保留/丢弃·理由）

1. `src/models/qwen4exp/serve/prompt_read.cpp`·rename＋content 冲突（门段）·解法＝语义重放·**保留补丁全部语义**＋门内 clause 集从 v0.7.3（弃 `pipe_on`＝上游 `7b0a6fa38` 已移除该机制＝非补丁触点）·理由＝②-3「按更名落点重放＋行锚现读重定」。
2. `src/program/serve/{request.hpp, request_restore.cpp, request_prefill.cpp, session_engine.cpp}`·自动合并零冲突·保留补丁原语义（行锚漂移到 :507/:104/:1732/:2157/:2205 与票面登记逐一相符）。
3. `tests/probes/prefillfix_accuracy.py`＋`.collab/evidence/20261214-prefillfix-acceptance.md`＋`.collab/returns/engineer/RET-OPS-1214-PREFILLFIX-1-P1.md`·cherry-pick 随迁新增·保留（探针随迁＝票面 ②-1 白名单；母票两件入史账无害＝不触禁动面）。
4. 头面 `prompt_read.hpp`／`engine.hpp`·未触·不写（谓词为函数体内局部量＝无需声明承载＝票面「不触则不写」条款）。

**不随迁项具名（fork 侧取舍结论）**：票面登记「`v0.7.2..main`＝45 笔（代码面唯二＝`36ce9ad1c`＋`146995ccf`）」——现读修正＝`36ce9ad1c`（community runs 笔）**已在 v0.7.3 史账内**（`--is-ancestor` YES）＝实际不随迁＝`v0.7.3..main` **48 笔全部为治理/collab/租约/host 面**（票面/账本/决策/租约/权重包落地记录等）＋补丁笔 146995ccf 已单独 cherry-pick＝结论＝**零代码面丢失**。

**环境注记**：vcvars64 触沙箱 reg.exe 黑名单＝改手动 INCLUDE/LIB/PATH 注入（MSVC 14.51＋SDK 26100＋CUDA 13.3 同效形制）；构建 -j 8（RAM free 7.45 GiB＋8787 在岗）。

### 四、GPU 面与后续

- GPU 点名组＋精度对照＝候让位窗（主理排窗次；复跑形制沿母票在册）。
- 本票零触运行树／零换件（OPS-1214-DEPLOY-1 硬门在册）。
- 升版分支 commit 不 push＝候主理史账处置；scratch worktree 收口清理沿 ③-8。
