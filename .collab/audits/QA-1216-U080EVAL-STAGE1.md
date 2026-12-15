# QA-1216-U080EVAL-STAGE1 — OPS-1216-U080EVAL 第一阶段（三腿执行报告）fresh eyes 独立终验判词

- 判词条：QA-1216-U080EVAL-STAGE1 · QA 席 qa-u080stage1 · 2026-12-16
- 被验对象：`.collab/architect/U080EVAL-eval-report-20261216.md`（commit 8bc5177da，seat=arch-u080exec，149 行）＋其声明的读数与指针全链
- 参照件（只读未动）：票面 `.collab/tickets/OPS-1216-U080EVAL.md`、前轮判词 `.collab/audits/QA-1216-U080EVAL.md`
- 核验基线：本席开跑现读 local HEAD＝fork/main＝8bc5177da（fetch fork 后核对）；前链 31cda16ea(修单)←83839f1c2(QA判词)←15a13fc18(补登) 在册有序；`git status --porcelain` 空输出现读
- 方法：**独立复跑·零采信自述**——下述每条读数均为本席本会话亲自现跑/现算（工具链五连、锚点树 git show/grep/cat-file、changelog 逐字、生产配置直读），命令随行在册可重演
- 签核范围声明：本判词签「第一阶段三腿产出物之真实性＋总判定『放行二阶段』之一致性」。**换件动作不在射程**（另立 D 字头票时另签）
- 独立性申明：本席为新开 QA 实例、与被验方零共享上下文；对报告正文只补不替禁代笔（正文零改动现读可证）；发现问题经主理人中转运回作者席，未与任何席位直连

---

## ① 总判定三支撑复核（最高优先）

| 支撑 | 报告主张 | 本席独立复核 | 判定 |
|---|---|---|---|
| E1 | 「门槛全过无缺口」（九项） | 九项全部现复跑吻合（见②表），无一项虚设；provisioning 序列与上游声明形制核对一致（见②末节） | **成立** |
| E2 | 「冲突面搬位级可控·S 档工期」「H1-H7 全数仍需移植·退役路径不成立」 | 七 hunk 双向断言全数抽查（超出 ≥4 要求，见③表）：无一 hunk 实为可弃；硬门/计时族/谓词依赖面全部在场坐实；函数体 0.7.3→0.8.0 零漂移实测支持「搬位级」定性与 S 档粗估 | **成立**（附两枚低级黄，不动结论） |
| E3 | 「四段排期与观察清单设计完备」 | 四段×三段条件逐段实读非占位（见④）；B1-B6 逐条对 changelog 锚点引文坐实；本机配置实态直读复核无误 | **成立** |

三支撑均独立成立 ⇒ 总判定「放行评估二阶段（换件另立 D 字头票）」**本席认可**。§4 无阻塞前提陈述与各腿结论一致，未见拔高。

## ② E1 抽验——九项全量现复跑（三联逐项对照）

| # | 报告值 | 本席现跑值 | 判定 |
|---|---|---|---|
| T1 | vswhere 三实例 BuildTools(17.14.13)/Community(17.13.6)/VS18 BuildTools | vswhere 3.1.7 默认表格全列恰三实例，三路径逐一吻合；installationVersion 现读 17.14.36414.22／17.13.35931.197／18.7.11925.98（产品版本口径映射见 N-D） | 绿 |
| T2 | BuildTools 工具集 14.43.34808＋14.44.35207 | ls 直读恰此二项 | 绿 |
| T3 | cl.exe 绝对路径直跑「…优化编译器 19.44.35215 版」 | 同一路径亲跑，输出逐字吻合（含中文刊头） | 绿 |
| T4 | Community 最高 14.43.34808；VS18＝14.51.36231 | 分目录直读：Community＝14.29.30133/14.42.34433/14.43.34808（最高吻合）；VS18＝14.51.36231（吻合） | 绿 |
| T5 | RTX 5090, 610.88；min-driver.txt=580 | nvidia-smi 现跑逐字吻合；`data/min-driver.txt`@bb70ebec cat-file 现读＝580 | 绿 |
| T6 | cmake 3.29.3 | 现跑 `cmake version 3.29.3` | 绿 |
| T7 | Python 3.13.14；launcher 另有 3.14/3.12.13/3.11.15 | `python --version`＝3.13.14✓；`py -0` 四项逐一吻合 | 绿 |
| T8 | uv 0.11.28 (ebf0f43d7 2026-07-07 x86_64-pc-windows-msvc) | 现跑逐字吻合（含 hash 与日期） | 绿 |
| T9 | 仅 pyproject.toml＋uv.lock；requirements*.txt 全树零命中 | `git ls-tree e55eb3f2 -r` grep requirements*.txt rc=1 零命中✓；pyproject.toml 与 uv.lock 均 cat-file 实证在场 | 绿 |

**E1 结论行「门槛全过，无缺口」复核＝真。** 随附两条施工注意（R1 工具集指认、T3 路径留痕）与实测盘面一致——Community 确无 14.44，误拾风险真实存在，缓解条款必要且已被 R1/T3 兑现。

**provisioning 序列一致性专核**（票施②特别项）：报告 §1.2 序列三条与上游 bb70ebec:pyproject.toml 实际声明逐项对表——头部注释引文逐字吻合（"Not a package: `uv sync` installs these into .venv…"）；changelog Upgrading 节引文逐字吻合（line 68 "`uv sync --locked` installs `uv.lock`, and `requirements.txt` and `requirements-test.txt` are gone"）；test 组三元组 safetensors==0.8.0/pytest==9.1.1/pytest-xdist==3.9.0 与 `[dependency-groups]` 现读逐字吻合；`--locked --group test` 组合为 uv 标准旗标合成、语义兼容。**判定＝一致，非错配**。「本票未实跑·归施工期首跑核证」申报闸表述与 §1.2 正文互证如实（[tool.uv] package=false 语境见 N-A）。

## ③ E2 抽验——七 hunk 双向断言全数核验＋附属指针

旧侧一律取 146995ccf 自身 diff 现读；新侧一律 e55eb3f2 锚点对象直读。

| Hunk | 旧侧坐实 | 新侧坐实 | 判定 |
|---|---|---|---|
| H1 | qfn_read.cpp hunk @@ -138,10：`o.batch > 1` 硬门→具名谓词 `batch_return_safe = o.batch <= 1 \|\| ver.loan_cpu_misses(ver.max_t())`＋论证注释块，逐字吻合 | `qfn_read.cpp` 于 e55eb3f2 树 ls-tree 零命中（不存在✓）；定义迁至 prompt_read.cpp:141（类名 Engine✓）、声明 engine.hpp:232✓、调用 prompt_read.cpp:672✓；原注释「Only the single-slot doorbell path…」逐字在 :142✓；guard 链 `o.batch > 1 \|\|` 硬门逐字在场（:145 区）✓；`batch_return_safe` 全树 grep rc=1 零命中✓；verify.hpp:219 `loan_cpu_misses(int segmented_rows = 0)` 签名不变✓、:209 `max_t()` 在场✓、dm_rows() :216 在场（P-3 依赖面）✓ | **仍需移植＝真**。Y-ST1 一枚低级黄见下 |
| H2 | request.hpp hunk @@ -154,6 +154,10：`Clock::time_point t_read{}`＋4 行 doc 注 | request.hpp 域内 t_read grep rc=1 零命中✓；`kWindowReadMax` 恰居 :162✓；`r0` 声明恰居 :80✓ | 仍需移植＝真 |
| H3 | request_prefill.cpp hunk @@ -95,7：read_prompt() 内 `- r0`→`- t_read` | 同表达式现居 :104 逐字 `- r0`✓ | 仍需移植＝真 |
| H4 | request_restore.cpp hunk @@ -500,6：RESUME 打印后插 `t_read = Clock::now();` | r0 赋值确已前移至 restore() 入口 :69✓；RESUME printf 三联 `"%lld %lld %lld"`(resume/n/eff_cap) 恰居 :510✓；pp_* 族实测 pp_total:498/pp_from:499/pp_reached:500/**pp_t0 = r0**:501（表称区间 497-501 含之，见 N-C）✓；state.hpp:354 `Clock::time_point pp_t0{}`✓——**P-1 联动待定项属实且挂号恰当** | 仍需移植＝真 |
| H5 | session_engine.cpp hunk @@ -1699,7（改动行恰落 :1702） | progress_line 实现迁至 session_request.cpp:294，`- r0` 逐字在场✓ | 仍需移植＝真 |
| H6/H7 | session_engine.cpp hunk @@ -2115/-2163（改动行恰落 :2118/:2166），pr.live lambda 两处同型 | 分别迁至 session_request_read.cpp:221/:269，两枚 pr.live lambda 内 `- r0` 逐字在场✓ | 仍需移植＝真 |

**§2.2 附属断言抽验**：探针 tests/probes/prefillfix_accuracy.py 于 146995ccf 树在场✓，消费 BADM/BDONE/T/BT 协议行源码实证（collect() 分派 BT/BADM/BDONE）✓；**BDONE 漂移读数逐位吻合**——旧侧 fc721dec2 batch_round.cpp:484 尾 6 枚计数（drafts_accepted/drafts_offered/windows/hits/lookups/offloaded）vs 新侧 e55eb3f2 slot_window.cpp:459-461 尾 7 枚（增 lc.files）✓；DONE 主行 request_finish.cpp:116 格式串实数 16 值✓。**r0 计时四处断言选点复核**（H3/H5/H6/H7 四落点）全部命中。
**⇒「补丁退役不成立·H1-H7 全数仍需移植」结论经双向核验无一翻案，无实质性红。** 「搬位级」定性另有独立支撑：fc721dec2 与 e55eb3f2 两树的 begin_loan_return 函数体本席直接对读逐字同形（0.7.3→0.8.0 上游对该函数零漂移）。

**黄项两枚（均低级措辞类，不动任何结论）**：

- **Y-ST1（黄·低）**：§2.1 H1 格「调用面 batch.cpp:295／solo.cpp:130／prompt_read.cpp:672」归类失准——begin_loan_return 全树 grep 恰三命中（engine.hpp:232 声明/prompt_read.cpp:141 定义/prompt_read.cpp:672 唯一调用点）；batch.cpp:295 与 solo.cpp:130 实载 **finish_loan_return** 伴随门（分别为 `!ver.loan_cpu_misses(R)` 与 `!ver.loan_cpu_misses()` 携参）。行号精确、语义要害（正是谓词依赖的现场证据），但以「调用面」统称会引施工者赴该两处误寻 begin 调用。修＝改述为「唯一调用点 prompt_read.cpp:672；伴随 loan-return 门（finish_loan_return＋loan_cpu_misses 谓词）batch.cpp:295/solo.cpp:130」。
- **Y-ST2（黄·低）**：§2 首句「旧侧＝146995ccf 对 fc721dec2（v0.7.3）血统的 diff」基线陈述不实——146995ccf 亲父现算＝d485c509e（qfn_*/QfnEngine 布局之退役旧合流线），qfn_read.cpp 在 fc721dec2 树不存在（cat-file fatal 现读实证）；循此句按 fc721dec2 核旧落点即遭 fatal 空跑。另 branch --contains 现读：146995ccf 不含于任何现役分支（历史对象存留性质）。hunk 表内部旧落点指针全部以 146995ccf 自身 diff 为准则皆真，故仅基线归属句需勘。修＝首句改述（diff 实际基＝d485c509e 旧合流线 qfn_* 布局；v0.7.3/e55eb3f2 为对照参考面）。

## ④ E3 核验——条件齐备性＋事实核＋分流自洽

- **四段×三段条件实读**：段一（进入含 QA 验收过＋D 票开立＋哈希登记；退出＝哈希表齐＋扫描零命中；中止＝回评估席不带病入窗）、段二（进入含拍板人在场＋进程快照；退出＝拉起成功且非 exit 78；中止＝看门狗超 10s 或 78 →双 bak 还原）、段三（四项烟测明列含 LOOP2 死循环行为探针；任一不过→双 bak 回退）、段四（基线 sha256＋口径注明；异常不回滚但立观察项票）——各段皆实质内容非占位空话，且段间咬合（E1 报告验收＝段一进入条件之一）兑现票面③互锁要求。✓
- **B1-B6 事实核**（锚点引文逐字对 changelog@bb70ebec）：B1 exit 78「exits 78 and is not retried」line 67 Changed behaviour✓；B2 kv-pool floor in tokens「not a switch (on stays the default)」line 67✓；B3 544 MiB reserve line 25（居 Qwen4-35B-A3B 专节，节首 :21 在册）＋line 67 重申✓；B4 `--kv q4_0` Removed 节 line 27/66「asked for nvfp4」「no shims」✓；B5 键名旗标表化「config keys are the flag table's names…config check FILE names each」line 66✓；B6 raw completions「answers an error with a room end, not length」line 67✓。**六条无一虚设。**
- **本机生产配置实态直读**（只读，Strata-toolkit 引用合规）：basalt_config.json 现读 kv="int8"、repetition-penalty=1.08、penalty-last-n=1024；被移除键族（q4_0/no-kv-pool/pool-affinity/probe）全文 grep 零在场 ⇒ B4「本机确认不受影响」前提**为真**，B2/B5 对本机含义表述无误。✓
- **exit 78 判败分流自洽性**：changelog 明言 78 不重试 ⇒ 看门狗无法救 settings 拒启，故段二将 78 归「立即双 bak 还原」而非等看门狗超时，与崩溃路径（超 10s 未拉起）分立——逻辑闭环，无非自洽处。✓
- §3 cd0efb7a 附名词性防裸名注记＝前轮 N1 观察项的正确闭合方式，认可。

## ⑤ 纪律面复核

- **纯文档 commit**：`git diff-tree -r 8bc5177da` 现读＝恰 A `.collab/architect/U080EVAL-eval-report-20261216.md`（+149，单文件）；src/**、include/**、运行树、config 面零触碰✓。
- **写域闭集**：commit 触面全落在票面⑤允许域内；`.scratch/OPS-1216-U080EVAL/evidence/` 两底稿件（E1-toolchain-raw/E2-hunk-anchor-raw）实存且不入 git（porcelain 空证 ignored 生效）✓；未杀引擎未动 8787（本席亦未触碰）。
- **开放项登记如实性**：§4 四项逐条对验——①uv provisioning 未实跑申报闸表述与正文互证一致✓；②P-1 挂号与 §2.3 风险表对得上✓；③探针适配行数未清点如实（形制证据已给指针可核）✓；④tag 名缺位申明经本席 show-ref 现读坐实（v0.8.0 本地 refs/tags 零命中）✓。无虚报、无漏登（本席未发现应登未登之项）。
- **规模陈述抽验**：「8 文件 +338/−6」与 146995ccf stat 现读逐位吻合；「src 五件为移植本体」恰五✓。

## ⑥ 锚定口径复核

全文 v0.8.0 字样出现处仅三：line 7（tag→commit 映射说明）、§3.2 标题（changelog 文件名内的版本号）、line 138（明示「以 hash e55eb3f2/bb70ebec 为锚」纪律本身）——**全部为版本叙述或锚定申明，无一处裸 tag 作操作引用**；全部读数指针均带 e55eb3f2/bb70ebec hash。口径纯净，与 §4-4 申明及前轮 N2 警示一致。✓

---

## 红黄计数与签核

- **红：0　黄：2（Y-ST1 H1 调用面归类失准·Y-ST2 §2 基线归属句不实）**——两枚均为措辞/归属精度瑕疵，行号级指针经验证全部精确，各有兜底证据，实质结论零动摇；按签核闭集判 **PASS-with-notes**。
- 观察项（不计红黄、不阻收口）：
  - N-A：[tool.uv] package=false 语境下 `uv run basalt serve` 的解释器解析走上游自述路径——报告已诚实申报未实跑，施工期首跑核证条款覆盖，此处仅留提醒。
  - N-B：146995ccf 补丁成品含旧合流线上下文（QfnEngine 命名、pipe_on guard 项——pipe_on 于 e55eb3f2 qwen4exp 域 grep 零在场），不可机械 apply 于任何树；移植须按表语义重构——P-4 已覆盖此义，建议修单窗口顺带补一句显式声明。
  - N-C：pp_* 族实测 :498-501，表称区间 :497-501 下限早一行（实质包含成立）。
  - N-D：T1 Community 版本标注 17.13.6 系产品版本口径（installationVersion 现读 17.13.35931.197，与 BuildTools 17.14.13↔36414.22 同映射规律），非矛盾，录此存照。

### 遗留进修单清单（经主理人中转运回作者席 arch-u080exec·只补不替）

1. [Y-ST1] §2.1 H1 格「调用面」措辞改述（区分唯一调用点与 finish_loan_return 伴随门，见上修案）。
2. [Y-ST2] §2 首句基线归属勘正（diff 实际基 d485c509e／对照参考面另述），并可顺带吸收 N-B 显式声明句。

## 结论

**PASS-with-notes** —— E1 九项门槛读数全量现复跑无一虚设（含 cl.exe/uv/nvidia-smi 逐字级吻合）；E2 七 hunk 双向断言全数核验，「全数仍需移植·退役不成立·搬位级 S 档」经得起逐行对表，且函数体跨树零漂移为定性提供了独立佐证；E3 四段条件实备、B1-B6 逐条锚点坐实、exit 78 分流自洽、生产配置前提直读为真；总判定「放行评估二阶段」三支撑独立复核均成立，本席认可。两枚低级黄皆措辞类，进修单闭合即可随换件 D 票起草窗带走，不阻第二阶段启动。

— qa-u080stage1 · 判词落盘 .collab/audits/QA-1216-U080EVAL-STAGE1.md · git 链随行