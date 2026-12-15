# Basalt 0.8.0 升级评估报告（U080EVAL 第一段·三腿执行产出）

- 票号：OPS-1216-U080EVAL · 执行席：arch-u080exec · 2026-12-16
- 执行基线：fork/main tip 31cda16ea（最终版票面＋QA 修单闭合笔在场，worktree 干净开跑，porcelain 空输出现读）
- 总判定：**放行评估二阶段**（换件另立 D 字头票；详见 §4）
- 采样口径申明（沿票面 R5）：判级依据限定为本机路线相关面（Qwen4/NVFP4/Windows/生产配置）；598-commit 区间不做全量精读，tag 后 28 笔筛表结论沿用票面①-B(b) 在册读数。
- 上游读取方式申明：全程仅 `git show`/`git grep` 直读 **e55eb3f2 锚点树对象**（tag v0.8.0→commit bb70ebec），未拉分支、未 fetch、未建 detached worktree——「只读锚点树」纪律以对象直读满足，故 `.scratch/upstream-anchor` 无需撤除动作。原始输出底稿随落 `.scratch/OPS-1216-U080EVAL/evidence/`（不入 git），重要读数已逐条誊入本文正文留痕。

---

## §1 腿 E1 · 工具链读数表（每项＝命令＋原始输出＋判定 三联）

### 1.1 VS 安装面与 MSVC 硬门

| # | 项 | 命令 | 原始输出（摘录） | 判定 |
|---|---|---|---|---|
| T1 | vswhere 安装面 | `"C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe" -all -products '*'` | 三实例：`…\2022\BuildTools`(17.14.13)、`…\2022\Community`(17.13.6)、`…\VS\18\BuildTools`（实路径 `C:\Program Files (x86)\Microsoft Visual Studio\18\BuildTools`）。附注：本机 vswhere 3.1.7 不支持 `-properties`（Error 0x57），改用默认表格式＝本机特性登记非缺口 | 过 |
| T2 | BuildTools 工具集目录 | ls `…\2022\BuildTools\VC\Tools\MSVC\` | `14.43.34808　14.44.35207` | **14.44 在场** |
| T3 | cl.exe 绝对路径直跑（R1 缓解条款） | `"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64\cl.exe"` | 「用于 x64 的 Microsoft (R) C/C++ 优化编译器 **19.44.35215** 版」 | **≥19.44 硬门过**（真源＝e55eb3f2:cmake/requirements.cmake `basalt_check_host_compiler` MSVC 分支 `VERSION_LESS 19.44` 即拒，现读坐实） |
| T4 | Community/VS18 工具集对照 | 同目录直读 | Community 最高 14.43.34808（=19.43，不达标源）；VS18 BuildTools 14.51.36231（备用） | 佐证 R1 |
| T5 | CUDA 驱动 | `nvidia-smi --query-gpu=name,driver_version --format=csv,noheader` | `NVIDIA GeForce RTX 5090, 610.88`；`data/min-driver.txt`@e55eb3f2 现读＝`580` | 610.88 ≥ 580 过 |
| T6 | CMake | `cmake --version` | `cmake version 3.29.3` | 在场 过 |
| T7 | Python | `python --version`；`py -0` | `Python 3.13.14`；launcher 另有 3.14/3.12.13/3.11.15 | ≥3.12（pyproject `requires-python = ">=3.12"` 现读）过 |
| T8 | uv | `uv --version` | `uv 0.11.28 (ebf0f43d7 2026-07-07 x86_64-pc-windows-msvc)` | **在场**（无缺口） |
| T9 | 依赖清单形制 | `git ls-tree e55eb3f2 -r --name-only` 过滤 | 仅 `pyproject.toml`＋`uv.lock`；`requirements*.txt` 全树零命中＝已删坐实 | 过 |

### 1.2 uv.lock provisioning 方案（Windows 可复制执行序列）

依据＝上游自述文档现读（pyproject.toml 头部注释："`uv sync` installs these into .venv at the top of the tree, where `basalt serve` finds its interpreter, and uv.lock pins every version"；changelog Upgrading 节逐字："`uv sync --locked` installs `uv.lock`, and `requirements.txt` and `requirements-test.txt` are gone"）。**本票未实跑**（实跑建 .venv＝装包写盘，触「装包一律先申报再动」闸，归换件票施工期首跑核证）：

```bat
cd /d D:\Projects\<basalt-worktree>
uv sync --locked                          :: 按 uv.lock 于树根建 .venv（requires-python>=3.12；本机 py 3.13.14/3.12.13 均可承接）
uv run basalt serve ...                   :: 服务从 .venv 取解释器（上游自述路径）
uv sync --locked --group test             :: 测试面另加 test 组（safetensors/pytest/pytest-xdist，pyproject 现读在册）
```

### 1.3 E1 结论行

**门槛全过，无缺口。** 九项读数全部现跑取得。随附两条施工注意：
- ⚠️ **工具集指认（R1）**：构建必须显式指向 BuildTools 14.44.35207（vswhere 选 BuildTools 产品或 CMAKE_GENERATOR_TOOLSET 指定），防 configure 拾 Community 14.43 误判硬门不过——合流期旧账即此因。
- cl.exe 所用绝对路径已在 T3 落盘留痕（R1 缓解条款兑现）。

---

## §2 腿 E2 · PREFILLFIX（146995ccf）重移植评估书 · 逐 hunk 对照表

对照基准：旧侧＝146995ccf **自身 diff**（亲父现算＝d485c509e，即退役旧合流线的 qfn_*/QfnEngine 布局；qfn_read.cpp 在 fc721dec2/v0.7.3 树不存在，勿循 v0.7.3 基核验旧落点），8 文件 +338/−6，其中 src 五件为移植本体；fc721dec2（v0.7.3）与 e55eb3f2 为跨版本对照参考面而非本表 diff 基。另注（N-B 吸收）：补丁成品含旧合流线上下文（QfnEngine 命名、pipe_on guard 项——pipe_on 于 e55eb3f2 qwen4exp 域 grep 零在场），**不可机械 apply 于任何树**，移植须按表语义重构。新侧＝e55eb3f2 锚点树 `git show`/`git grep` 现读。三态口径：**仍需移植／可弃（上游等价吸收，附证据）／存疑待施工期定**。

### 2.1 逐 hunk 对照表

| Hunk | 旧落点（146995ccf） | 语义 | 新落点 @e55eb3f2（现读指针） | 三态 | 理由/证据 |
|---|---|---|---|---|---|
| H1 | `src/models/qwen4exp/serve/qfn_read.cpp:138-148`·begin_loan_return：E2 loan 归还门细化——`o.batch > 1` 硬门 → 具名谓词 `batch_return_safe = o.batch <= 1 \|\| ver.loan_cpu_misses(ver.max_t())` ＋论证注释块重写 | batch>1 时窗口持 CPU 副本仍须放行异步归还启动，否则批窗等发布、同步 refill 顶替 | qfn_read.cpp **于 0.8.0 树内不存在**；函数整迁至 `src/models/qwen4exp/serve/prompt_read.cpp:141`（类名 QfnEngine→Engine，声明在 engine.hpp:232）；唯一调用点 prompt_read.cpp:672；伴随 loan-return 门（`finish_loan_return`＋`loan_cpu_misses` 携参现场）batch.cpp:295（`!ver.loan_cpu_misses(R)`）／solo.cpp:130（`!ver.loan_cpu_misses()`） | **仍需移植** | 上游未吸收：prompt_read.cpp:142 原注释「Only the single-slot doorbell path…」逐字仍在，guard 链 `o.batch > 1 \|\|` 硬门逐字仍在；谓词依赖面完好——verify.hpp:219 `loan_cpu_misses(int segmented_rows = 0)` 签名不变、:209 `max_t()` 在场；属**纯搬位**冲突面（函数体与 v0.7.3 pre-patch 形态一致） |
| H2 | `src/program/serve/request.hpp:+154` 区：新增成员 `Clock::time_point t_read{}`（+doc 注 4 行） | 读段净窗起点成员 | request.hpp 无 t_read（grep 零命中）；插入锚 `kWindowReadMax`:162 原文在场，r0 声明 :80 | **仍需移植** | 上游未吸收；锚文本未漂移，零冲突 |
| H3 | `src/program/serve/request_prefill.cpp:98`：`prompt_ms` 分母 `r0`→`t_read` | prompt tok/s 剔除 park/restore 开销 | 同表达式现居 :104（逐字 `- r0`） | **仍需移植** | 上游未吸收；仅行移，低冲突 |
| H4 | `src/program/serve/request_restore.cpp:503`：RESUME 打印后插 `t_read = Clock::now();` | 净窗起点落位 | 锚点形变：r0 赋值已前移至 restore() 入口（:69）；RESUME printf 改三联 `"%lld %lld %lld"`（resume/n/eff_cap）@:510；同区新增 pp_* 计时族（pp_total/pp_from/pp_reached/**pp_t0 = r0**）@:497-501，state.hpp:354 | **仍需移植（附一个联动待定项）** | 上游未吸收；但施工期须裁：`pp_t0` 是否一并改基 t_read（PP 进度面若用 pp_t0 计速则与本补丁语义重叠）。此项**不阻评估结论**，登记为换件票施工期判定项 P-1 |
| H5 | `src/program/serve/session_engine.cpp:1702`·progress_line：`r0`→`t_read` | PL/BADM 进度行速率净窗化 | progress_line 实现迁至 `session_request.cpp:294`（表达式逐字 `- r0` 在场） | **仍需移植** | 上游未吸收；搬位＋单点替换，中低冲突 |
| H6 | `session_engine.cpp:2118`·pr.live lambda：`r0`→`t_read` | 同上（分支一） | 迁至 `session_request_read.cpp:221` | **仍需移植** | 同上（分支二）；同型 |
| H7 | `session_engine.cpp:2166`·pr.live lambda：`r0`→`t_read` | 同上（分支二） | 迁至 `session_request_read.cpp:269` | **仍需移植** | 同上 |

### 2.2 「可弃」核查结论

- 上游对 LOOPFIX 两刀（54a12eadb/39b6b0540）确已等价吸收（merge-base YES，沿票面①-A2 经修单勘正后的指针），**但 PREFILLFIX 全部 7 个源码 hunk 无一被吸收**：H1 硬门逐字在场、`batch_return_safe` grep 零命中、t_read/r0 计时面四处在册。⇒ **「补丁退役」建议不成立**，H1-H7 全数仍需移植。
- 测试面重建成本（现读核定）：探针 `tests/probes/prefillfix_accuracy.py` 消费 BADM/BDONE/T/BT 协议行。BADM/T/BT 形制两树一致；**BDONE 尾字段有漂移**——v0.7.3（batch_round.cpp:484）尾部 6 枚计数 vs e55eb3f2（slot_window.cpp:459-461）扩为 7 枚（新增 lookups 侧 files 域）⇒ 探针对 BDONE 的解析需按新形制适配。DONE 主行亦形变（request_finish.cpp:116，16 值形制；v0.7.3 侧 F1 口径 17 字段为旧账）——凡按字段序取数的比对逻辑随施工期核。
- docs/evidence 两件与 RET 件系旧票留痕资产，不随移植走，不入本评估行数口径。

### 2.3 风险清单与工期粗估

| # | 风险 | 缓解 |
|---|---|---|
| P-1 | PP 速率语义与上游 pp_t0 族联动（H4）未定 | 换件票施工期首步裁决：t_read/pp_t0 双起点或合一，判定书随施工回执 |
| P-2 | 探针对 BDONE/DONE 字段序依赖 | 移植时以 §2.2 现读指针为准逐字段对表，禁凭 v0.7.3 印象 |
| P-3 | batch 图桶化（kBatchGraphStep/batch_graph_bucket，verify.hpp:126-147 在册）使 max_t 谓词宽度语义需再核 | H1 施工时对照 dm_rows()/max_t() 现义复核一次；评估面已确认二者均在册 |
| P-4 | 大迁移面凭印象移植致语义漂移 | 本表即锚定件：每 hunk 带新落点行号与证据引文，施工照表行施工 |

**工期档位＝S 档（约半日至一日，含探针适配与构建回归复跑）**。改动量预估：src 六文件约 +30/−8 行（旧本体 +25/−6 因代码搬位扩一面 session_request* 合并件）＋探针适配数十行级。

---

## §3 腿 E3 · 换件验证排期设计（纸面·零施工）

沿 OPS-1215-UPGRADE073-D1SERVE-1 双备份四段先例（注：cd0efb7a 系当时 basalt.exe sha256 前缀而非 git 对象——出处 OPS-1215-UPGRADE073-D2.md:57／LOOPFIX-1.md:45，引用附名词性防裸名误读）。回退面指针申明（N3）：**完整 0.7.3+补丁历史实居 upgrade/v0.7.3 分支**；main 现行血统为 76ddc1b7b 起的浅链，勿按 main 找 0.7.3 历史。

### 3.1 四段排期案（每段：进入／退出／失败中止）

**段一 · 换前核验（哈希对表＋键面扫描）**
- 进入：本报告 QA 验收过 ＋ 换件 D 字头票开立（HOOK 预判已在票面〇节在册：装载语义变化必命中 ≥标准档）＋ 候选构建 sha256 登记完成。
- 动作：①新旧构建件哈希对表登记；②生产配置面全文扫描对照被移除键清单——注意 0.8.0 起 config 键名改为旗标表命名（no-grammar/no-kv-pool 不再是 config 键），须按**新命名方案**重扫而非沿用旧键名清单（R3 强化）。本机现状预判零违例（kv="int8"、penalty 两行走键注入，QA 复核行 e 在册）。
- 退出：哈希表齐＋扫描零命中。
- 失败中止：任一不符 → 停，回评估席补判，不带病入窗。

**段二 · 换件窗（杀引擎→看门狗重拉→双 bak）**
- 进入：段一全绿＋拍板人在场＋现役进程状态快照（只读登记）。
- 动作：杀引擎 → 看门狗 ≤10s 自动重拉（D1SERVE 先例规则）；旧件双 bak 沿 cd0efb7a 双 bak 先例命名规则。
- 退出：新引擎拉起成功且**非 exit 78**（0.8.0 起 settings 拒启即 exit 78 且不重试——窗口判败必须区分「settings 被拒」与崩溃两类失败）。
- 失败中止：看门狗超 10s 未拉起、或 exit 78 → 立即以双 bak 还原旧件重启恢复服务，证据留存后进回流件。

**段三 · 烟测**
- 进入：段二退出条件达成。
- 观察条目（四项全跑）：① `http://…:8787/health` 在案；② 短答探针（一问一答内容 sane）；③ GPU 点名组（点名卡在场可见，沿 DEPLOY-1 段三口径）；④ **死循环场景观察条目**：Qwen4「同一段反复刷」形态（QA-1216-LOOP2 族）投喂观察一轮，记录是否复现/缓解——此项为 0.8.0 上游解码宽窗与采样面变更的行为探针，非门槛但必读。
- 退出：四项通过。
- 失败中止：任一不过 → 双 bak 回退换旧件，判词随回流件呈主理。

**段四 · postswap 读数件**
- 进入：段三退出条件达成。
- 动作：登记新基线 sha256；prompt tok/s 口径读数（若 remap 同窗落地则净窗分母生效，前后对照须注明口径差异）；§3.2 观察清单逐项读数落件。
- 退出：读数件落 `.collab/` 写域并 commit；回流件收口。
- 失败中止：读数异常 → 不回滚（服务已验），但立观察项票或报主理裁量。

### 3.2 changed-behaviour 观察清单（锚点引文＝bb70ebec:docs/changelog/0.8.0.md Upgrading 节）

| # | 行为变化 | 对本机含义 | 观察落点 |
|---|---|---|---|
| B1 | start refused for settings **exits 78 and is not retried**（Upgrading Changed behaviour 条） | 换件窗与看门狗的失败判定新增一个专属码；78≠崩溃 | 段二退出条件内建 |
| B2 | `--kv-pool` 变 **floor in tokens** 非开关（on 仍默认） | 本机未显式配 kv-pool，走默认 on＝token floor 化后池行为语义变化需读数确认 | 段四 KV 相关读数 |
| B3 | Qwen4-35B-A3B 默认 **VRAM reserve 544 MiB**（仅整卡分配失败处持有，Qwen4 专节） | 8787 常驻占用数值预期与 0.7.3 有差，勿误判泄漏 | 段四显存读数 |
| B4 | `--kv q4_0` 移除（Qwen4 上被要求 nvfp4；无 shim 拒启） | 本机 `kv="int8"` **确认不受影响**（basalt_config.json models[0] 现读＋QA 复核行 e 双证） | 段一键面扫描复核一次收尾 |
| B5 | config 键改名旗标表命名；含废键的 config 启动即停，`basalt config check FILE` 逐个点名 | 段一扫描按新键名方案；换后可用 doctor/config check 作机检辅助 | 段一动作②＋段二辅助 |
| B6 | KV room 满时 raw `/v1/completions` 答 `room` end 非 `length` | 客户端若有按 length 判满的逻辑需知会 | 段三短答探针旁挂记录 |

### 3.3 排期顺序建议

1. 本报告 QA fresh eyes 验收（后续 QA 席）。
2. 另立换件 D 字头票（≥标准档预判在册），起草输入＝本报告 §2 hunk 表＋§3 排期案；PREFILLFIX remap（S 档）列为**可选打包项而非前置条件**——依皮总裁定 [2026-12-16 07:00]「监视统计错位问题不属于阻塞类……随时在不影响生产的时段处理就好了吧」：预填计时 + loan 归还门修正属遥测精度增强项，非 correctness 或可用性红线；若日后出现由该精度缺失导致的数据误读案例再升级为必选包。换件票按 §3.1 四段执行；分支策略沿 D4 upgrade/* 补丁线先例。
3. PREFILLFIX remap 执行窗建议 = **维护窗口内弹性排程**（非硬门槛参数），工期 S 档半日至一日作为参考值保留供预算。

---

## §4 总判定与缺口登记

**总判定＝放行评估二阶段。** 依据：E1 九项门槛全过无缺口；E2 七 hunk 全数仍需移植且冲突面核定为搬位级、工期 S 档可控（「补丁退役」路径经核查不成立）；E3 四段排期与观察清单设计完备。无阻塞前提，不存在「挂起待前提」情形。

如实登记的缺口／开放项：
1. uv provisioning 序列**未实跑**（零系统改动纪律，装包闸前置申报）——序列系上游文档推导，施工期首跑核证；本机 uv 在场（0.11.28），无工具缺口。
2. P-1（t_read/pp_t0 联动）留换件票施工期裁决，已在 §2.3 风险表挂号。
3. BDONE/DONE 字段漂移的探针适配行数未逐行清点（形制证据已给指针），归施工腿。
4. tag 名 `v0.8.0` 不在本地 refs/tags（QA N2 在册）——本评估一切操作以 hash e55eb3f2/bb70ebec 为锚，后续票沿用此口径。

## §5 回流件索引占位

- `[占位] .collab/returns/engineer/RET-OPS-1216-U080EVAL-P1.md` —— 完工回执（收口时补登哈希与判词指针）。
- 证据底稿（本地不入链）：`.scratch/OPS-1216-U080EVAL/evidence/E1-toolchain-raw-20261216.md`、`…/E2-hunk-anchor-raw-20261216.md`；重要读数已全部誊入本文正文。

## 纪律自检（执行席自声明）

- git 面：本笔及证据均为新增文档类 commit，零触 src/**、include/**、运行树、config 面、8787 进程、D:\Strata-toolkit\**（只读引用为零——本文所有配置读数引 QA 复核在册值，未重开 Strata-toolkit 文件）。
- 未杀引擎未重启任何进程；未 fetch、未拉分支；上游读取全部经锚点对象直读。
- 临时工作物落 `.scratch/OPS-1216-U080EVAL/`（票面写域闭集内）；detached checkout 方案因对象直读满足纪律而未启用。