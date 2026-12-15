# OPS-1216-U080EVAL — Basalt 0.7.3→0.8.0 升级评估票（P1·评估性质·第一阶段零换件动作）

- 票号：OPS-1216-U080EVAL
- 开票：主理人（team-lead）派发 · 架构席 arch-u080eval 起草 · 2026-12-16
- 席位：software-team-architect（唯一在飞席位·串行纪律）；fresh eyes 终验归后续 QA 席，本席不兼审自己
- 仓库：D:/Projects/basalt-fork · 分支 main · 开票基线 tip 76ddc1b7b（fork/main 已平）· worktree 干净要求沿例
- 裁决出处（逐字）：皮总 2026-12-16 06:33「官方现在主干已经正式升级到 0.8.0 了？」/ 06:34「比较一下 0.7.3→0.8.0 有没有必要跟进」（主理比对后结论「值得跟但需先过构建门」）/ 06:38 拍板「立票」
- 口径出处：本票属 GOV-1216-FORK-CHARTER §③ D4「升级另立票走 upgrade/* 补丁线先例」射程

## 〇 分档声明与 HOOK 必答行（2026-12-16 修单 OPS-1216-U080EVAL-FIX 补写·读数出处＝QA-1216-U080EVAL 判词②节代记）

- **档位＝标准档**。依据：改动量 ＋105 行／1 文件 ＞微档 10 行界；入线四词 T1-T4 逐条零命中（真源形态／文件域结构／席位职权／工序链本体四项均零触碰）。以上读数采信 QA-1216-U080EVAL 判词②节代记结果并在此行注明出处；施工期声明闭集 ≈核心 3~5 件（≤5 件预期），审制随动＝机检一次＋单席 QA 全量独立。
- **HOOK 三词必答**：休眠能力激活＝**NO**（第一阶段零换件动作，三腿仅读数/纸面产出）；装载语义变化＝**第一阶段 NO**（但 E1-E3 施工期续持标准档）；射程扩至外部宿主面＝**NO**（依判词②节原文口径：三腿零装载动作，落点全在仓内 `.collab/`，D:\Strata-toolkit\** 只读引用非外扩）→ 不强制升档。
- **预判申明**：日后换件另立 D 字头票时，装载语义变化必命中（引擎换件＋exit 78/KV floor/config check 行为变化达生产 8787 服务面）→ HOOK 命中强制 ≥标准档，微档失效；是否触全量档依该票自身声明闭集与四词读数定夺，双闸取更严。

## ① 事由

官方上游已于 2026-12-15 挂出 v0.8.0。按 D4 纪律，升级不在 fork 侧自动发生，经比对评估后另立本票。比对工作已由主理完成，本票为立项固化。

### ①-A 采信读数（主理现读·出处指针＝OPS-1216-U080EVAL 任务书〔2026-12-16 team-lead 派发令〕·均有对象指针可复核）

1. **版本坐标**：v0.8.0 tag=e55eb3f2 → commit bb70ebec（2026-12-15 挂出）；上游 main tip=983aae9f7（tag 后又 +28 笔）。本地基线 fc721dec2=v0.7.3。区间量级 598 commit / 1319 文件 / +199742 −147680。
2. **LOOPFIX 两刀已被官方吸收**：54a12eadb（假标记重写一次·markup 持起族）与 39b6b0540（截断调用丢弃）`merge-base --is-ancestor` 均 YES @bb70ebec；且 serve/markup.py 在 v0.8.0 树内在场，`def finish(self, capped: bool = False)` 实际位于 serve/models/qwen4.py:121 与 serve/output_parser.py:774（serve/frontend.py 内该签名 grep 零命中——2026-12-16 修单 OPS-1216-U080EVAL-FIX 按 QA-1216-U080EVAL 判词 Y2 勘正指针，作者席现跑 git grep @bb70ebec 复核坐实行号，判定不受影响）。⇒ 升 0.8.0 后该两枚本地补丁自然退役，不再维护。
3. **PREFILLFIX（146995ccf）官方未收**：is-ancestor NO @bb70ebec。且上游 prompt-read 面大迁移——loan_cpu_misses 现位于 src/models/qwen4exp/serve/{batch,prompt_read,solo}.cpp。**重移植工作量大，列独立工程腿（E2）**。
4. **生产配置兼容**（现读 D:\Strata-toolkit\basalt\basalt_config.json models[0]）：kv="int8"（不沾被移除的 q4_0 旗标）、repetition-penalty=1.08 / penalty-last-n=1024 走配置键注入路线，均不在被移除旗标族内。被移除键清单（无 shim 拒启）：`--kv q4_0`（Qwen4 上）、`--kv-pool off/--no-kv-pool`、`--pool-affinity pcores`、basalt-probe/PROBE；config 侧 no-grammar/no-kv-pool 亦废。⇒ 本机配置面预判零违例。
5. **权重包格式**：单文件 ≤480GB 保持 v2 逐字节不变、旧引擎可读——本机 Qwen4-35B-A3B-NVFP4.basalt 不受 pack-in-parts（format v3）影响，无需转包。
6. **门槛清单**：Windows MSVC ≥ 19.44（configure 硬门·真源＝上游 e55eb3f2:cmake/requirements.cmake:106-124）、CUDA runtime R580+（data/min-driver.txt=580）、Linux GCC≥13、Python≥3.12、依赖改 uv.lock（requirements*.txt 已删）。驱动本机现读：RTX 5090 · driver 610.88＝已过线。
7. **changelog 要点**（全文＝git show bb70ebec:docs/changelog/0.8.0.md ·约 32KB）：Qwen4-35B-A3B 专节（解码宽窗核提速 2~5%、kv nvfp4 prefill split-D、#2395 Windows VMM 钉页封顶修 cudaMemGetInfo OOM、默认 VRAM reserve 544MiB、--kv q4_0 移除）；Server 节（OpenAPI 自述/doctor/config check/多模型常驻）；Upgrading 节（exit 78 语义、KV floor token 化等 changed behaviour）。

### ①-B 补充现读（本席架构席 2026-12-16 新开证据·非蒸馏）

**(a) 本机工具链实读**（vswhere＋目录直读＋cl.exe 直跑，勿凭合流期旧账）：

| 项 | 读数 | 判定 |
|---|---|---|
| VS 安装面 | 三套：Program Files (x86)/…/2022/BuildTools · Program Files/…/2022/Community · (x86)/…/VS/18/BuildTools | — |
| BuildTools 2022 工具集 | 14.43.34808 ＋ **14.44.35207** | 14.44 在场 |
| cl.exe 直读 | 14.44.35207/bin/Hostx64/x64/cl.exe →「Microsoft (R) C/C++ 优化编译器 **19.44.35215** 版」 | **≥19.44 硬门已过（坐实）** |
| Community 2022 工具集 | 最高 14.43.34808（=19.43） | 即合流期遗留读数来源 |
| VS 18 BuildTools 工具集 | 14.51.36231（备用高版本） | 备而不常用 |
| CMake | 3.29.3 | 在场 |
| CUDA 驱动 | 610.88 ≥ 580 | 已过线（沿采信读数 6） |

⚠️ 施工注意：合流期曾登记「MSVC 19.43 不达标」，实为读到了 Community 旧工具集；本次确认 BuildTools 14.44 可用。后续构建必须显式指到该工具集（vswhere -products 选 BuildTools 或 CMAKE_GENERATOR_TOOLSET 指定），防止 configure 再拾 14.43 误判不达标。

**(b) tag→tip 28 笔筛查**（e55eb3f2..983aae9f7 全列后按 Qwen4/NVFP4/Windows 过滤）：

| 类别 | 提交 | 与本机相关性 |
|---|---|---|
| qwen4exp/core 双卡 peer-card 面 | 2594a9f0c #2753（between-chunks prefill w/ peer card）· c959fb70f #2466（peer-exclusive prompt-lend 候选）· d0a8417ce #2482（peer grouped experts） | 均为多卡 peer 场景特性，本机单卡 RTX 5090 无关，非阻塞 |
| CPU/转换内核性能增量 | e1210f92b #2507（nvfp4_avx512 TokBlk 预打包）· a5c88110b/c973bfe0e/fb764b39f（convert 侧 FP8/MXFP8/q8_0 加速） | 性能/工具链增量，无正确性修复指向本机 |
| serve 面两枚可观察项 | 620e8269e #2532（StopMatcher/CodeTracker/ToolMarkupHold 二次流开销消除——正压在 LOOPFIX markup 持起族路径上）· 7de417841 #2764（stream failure 时 flush SSE error/terminal frame） | 有跟进价值但非升级门槛；如换件后相关路径有收益诉求，按 D4 另议 backport |
| Windows 专项修正 | 零新增（#2395 VMM 钉页封顶已在 v0.8.0 tag 内） | — |
| 其余 | community 文档 2 笔 / deepseek41·grammar·tokenizer·ngram 等他模态他引擎面 | 与本机 Qwen4 路线无关 |

**锚点判定意见（本席供采）**：以 **tag e55eb3f2（v0.8.0）为升级锚点**，不追 main-tip 983aae9f7。理由：① tag＝官方发布面，可复现且与 changelog/Upgrading 节一一对应，评估结论有据可对表；② tag 后 28 笔经筛无 Qwen4/NVFP4/Windows 阻塞级修正，全是性能与外围增量，追 tip 不换来安全性；③ fork 纪律 D4 下「另立票」粒度天然适配按 tag 走 upgrade/* 补丁线先例；④ 若换件后 620e8269e / 7de417841 两枚观察项显现收益，届时按 D4 单独立 backport 小票，不动锚点。

## ② 施工规格（第一阶段＝评估腿·产出结论与排期建议·零换件动作）

三腿工程划分如下。**本票第一阶段只做 E1/E2/E3 的评估与设计产出；任何换件动作被明确排除在外。换件如经评估放行，另立 D 字头票，走 OPS-1216-D1SERVE-1 双备份四段先例。**

### 腿 E1 · 工具链升级腿

- 内容：把 ①-A6＋①-B(a) 的工具链面固化为《工具链读数表》正式验收记录：MSVC 19.44.35215 硬门（含工具集指认注意事项）、CUDA 610.88、CMake 3.29.3、Python≥3.12 与 uv.lock 依赖面 provisioning 方案（requirements*.txt 已删，Windows 运行需按上游 uv 流程建环境）。
- 验收判据：每项给出「命令＋原始输出＋判定」三联；uv 环境方案给出一条可复制的执行序列；结论行明确「门槛全过／有缺口」。
- 回退面：纯读数与方案，无系统改动，无需回退；若需装包一律先申报再动。

### 腿 E2 · PREFILLFIX 重移植评估腿（只评工作量，不含施工）

- 内容：评估 146995ccf（E1 DONE 行口径＋E2 loan 归还门细化）映射到上游 prompt-read 大迁移面（loan_cpu_misses → src/models/qwen4exp/serve/{batch,prompt_read,solo}.cpp）的工作量与冲突面：新旧代码形制对照、原两刀语义在新区位是否仍必要（部分收益可能已被上游吸收——需逐 hunk 比对后声明）、预估改动行数与测试面重建成本。
- 验收判据：产出《工作量评估书》——逐 hunk 对照表（旧落点→新落点→仍需/可弃及理由）＋风险清单＋粗估工期档位；如需实读上游代码，只读 e55eb3f2 锚点树，禁拉未锚定分支。
- 回退面：只读评估零写盘（证据件除外），无需回退。
- 边界：若评估结论＝E1/E2 语义已被上游等价吸收，则本腿终态建议「补丁退役」而非移植，写入结论。

### 腿 E3 · 换件验证腿排期设计（纸面设计，不施工）

- 内容：沿 D1SERVE 双备份四段先例出排期案：换前核验（哈希对表）→换件窗（杀引擎→看门狗 ≤10s 重拉→备份规则沿 cd0efb7a 双 bak 先例）→烟测（8787 /health＋短答探针＋GPU 点名组＋死循环场景观察）→postswap 读数件。并列 changed-behaviour 观察清单（exit 78 语义、KV floor token 化、默认 VRAM reserve 544MiB、--kv q4_0 移除对本机 kv="int8" 的确认）。
- 验收判据：排期案含四段各自的进入条件/退出条件/失败中止条件；回退面完整条款（见 ④）。
- 回退面：纸面设计零改动，无需回退。

### 总产出物

《Basalt 0.8.0 升级评估报告》落 .collab/architect/U080EVAL-eval-report-20261216.md：三腿各自结论＋总判定（放行评估二阶段／挂起待某前提／放弃跟进）＋排期建议。回流件沿例 .collab/returns/。

## ③ 验收要点（归后续 QA 席 fresh eyes·本票先列）

- 采信读数与对象指针对得上（tag/commit hash 现算可复核）；
- 补充现读 (a)(b) 的命令与输出留痕在案，cl.exe 版本可复跑；
- 三腿判据齐备且互相咬合（E1 结论是 E3 排期的进入条件之一）;
- 纪律面：本票第一阶段 git 面只允许新增文档类 commit；零触 src/**、运行树、8787 进程、config 面、D:\Strata-toolkit\**。

## ④ 风险登记

| # | 风险 | 缓解 |
|---|---|---|
| R1 | 工具集拾错（configure 拾到 Community 14.43 → 误报硬门不过） | E1 判据强制记录所用 cl.exe 绝对路径＋直读版本号；构建前置 vswhere 指认 BuildTools |
| R2 | PREFILLFIX 在新 prompt-read 面语义漂移或重复造轮 | E2 逐 hunk 比对后声明「仍需/可弃」，禁凭印象移植 |
| R3 | 被移除旗标族实际使用面漏检 | E3 换前核验含 config/启动参数全文扫描对照被移除键清单 |
| R4 | tag 后 28 笔中观察项（620e8269e/7de417841）日后显收益 | 已在 ①-B(b) 在册，届时按 D4 另立 backport 小票，不动升级锚点 |
| R5 | 区间体量巨大（598 commit）导致评估失真于抽样 | 判级依据限定为本机路线相关面（Qwen4/NVFP4/Windows/生产配置），抽样口径在报告中声明 |

**回退面（全程适用）**：现跑 0.7.3+补丁基线完整保留——upgrade/v0.7.3 分支、main 现行血统、fork remote 侧 main/archive 锚点均不动；任何换件动作前旧件双 bak（cd0efb7a 先例）；评估阶段零系统改动故无需回退。

## ⑤ 写域闭集

- .collab/tickets/OPS-1216-U080EVAL.md（本票）
- .collab/architect/U080EVAL-*（评估报告与证据件）
- .collab/returns/*/RET-OPS-1216-U080EVAL-*（回流件）
- .scratch/OPS-1216-U080EVAL/（临时工作物如需要）

禁动：src/**、include/**、serve/**（评估只读）、运行树整树、config 面、8787 进程面、D:\Strata-toolkit\**（只读引用）。不杀引擎不重启任何进程。评估腿如需上游代码实读，限 e55eb3f2 锚点树 `git show`/worktree  detached checkout 于 .scratch/ 内，评毕即撤。