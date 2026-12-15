# OPS-1215-LOOPFIX-1 — 死循环修复族 cherry-pick 到 upgrade/v0.7.3＋重建（P1）

- 票号：OPS-1215-LOOPFIX-1
- 开票：主理人（team-lead）· 2026-12-15
- 席位：software-team-engineer（唯一在飞工程席·串行纪律）
- 仓库：D:/Projects/basalt-fork · 施工 worktree＝.scratch/OPS-1215-UPGRADE073-1/upgrade（分支 upgrade/v0.7.3·HEAD 265703eb5·porcelain 干净）

## ① 事由

用户多次观测 Qwen4-35B-A3B 陷入死循环。主理现读归因：上游有两枚「工具调用死循环」修复族，均晚于 v0.7.3 标签、不在 upgrade/v0.7.3 分支：

| 修复 | 日期 | 内容 | 改动面 |
|---|---|---|---|
| 54a12eadb | 2026-12-12 | 回复结尾是无效 `<tool_call>` 标记（假工具名/被截断/未闭合 code fence 内）被解析器当正文发出→agent 循环卡死在标记上。修复＝持起待判＋结尾重写一次（markup 持起族） | serve/markup.py 新增 164 行＋service.py +67/-7＋tests/test_tool_markup_retry.py 新增 137 行 |
| 39b6b0540 | 2026-12-14 | 被 token 上限截断的工具调用不再当答案正文发送 | serve/models/qwen4.py +4/-2＋serve/output_parser.py +9/-2＋service.py +7/-1＋tests +20/-2 |

上游镜像最新标签仍为 v0.7.3（无 0.7.4 标签），等官方包周期不确定；用户拍板「自己先修补一下」＝cherry-pick 两枚到 upgrade/v0.7.3 分支并重建。

## ② 施工规格

1. 在 worktree（upgrade/v0.7.3 分支）上依序 cherry-pick：先 54a12eadb 后 39b6b0540（后者叠在前者之上，与上游同序）。
2. 冲突面预判（主理已现读·你复核后处置）：
   - serve/markup.py 为新增文件，依赖 serve/frontend.py 的 CALL_END/CALL_START/FUNC_END/FUNC_START/Event——0.7.3 分支 frontend.py :849/:858-865 全部在场，预期无冲突；
   - serve/models/qwen4.py 0.7.3 仅 143 行（Qwen4Parser 在 :88/:127），与上游修复点邻近面可能有行位偏移，按语义解决并登记；
   - serve/service.py 0.7.3 有 2778 行，上游修复的挂载点（reply 结尾处理/截断调用丢弃）需按 0.7.3 实际代码形制适配，禁止生搬上游行号；
   - 注意：0.7.3 分支解析器位于 serve/models/qwen4.py（Qwen4Parser），若上游修复引用的 serve/output_parser.py 在本分支不存在或形制不同，按本分支解析面等价落地并在回流件登记形制差异。
3. 构建：沿 UPGRADE073-1 先例（-j8 手动 MSVC 环境），构建产物 basalt.exe 落 worktree bin/。
4. 测试面：
   - pytest serve/tests/test_tool_markup_retry.py 全绿（两枚修复自带测试）；
   - serve 层既有 pytest 面不回退（沿 26a65f72d 先例口径：既有 18-fail 归因面零新增）；
   - cpu ctest 不回退（沿 159/162 先例口径，环境归因面零新增）；
   - 构建绿（退出 0）。
5. commit：分支 upgrade/v0.7.3，署名 engineer-loopfix，票号入 message，未 push。cherry-pick 冲突解决笔可独立成 commit 并在 message 登记解决面。
6. 回流件：.collab/returns/engineer/RET-OPS-1215-LOOPFIX-1-P1.md（冲突解决面登记＋构建读数＋测试读数＋形制差异登记＋纪律面申报）。

## ③ 验收要点（归后续 QA 席·本票先列）

- 两枚修复语义在场：markup.py 持起/重写一次族＋截断调用丢弃族（现读代码面）；
- 新测试全绿＋既有面零回退；
- 构建件哈希登记（供换件窗对表）；
- 纪律面：零触运行树/8787 进程/config；未 push；明文 key 零落盘。

## ④ 换件窗（施工收口后另排·不在本票施工射程）

构建绿＋QA 验收绿后，主理排换件窗：杀引擎→看门狗 ≤10s 重拉新件（WDGRACE-1 修复已在岗）→烟测短答探针＋死循环场景观察。旧件备份沿 cd0efb7a 双 bak 先例。

## ⑤ 写域闭集

- .scratch/OPS-1215-UPGRADE073-1/upgrade/**（cherry-pick＋构建产物）
- .collab/returns/engineer/RET-OPS-1215-LOOPFIX-1-*
- .collab/evidence/20261215-loopfix-*（如需）

禁动：src/**、include/**（除 cherry-pick 自然带入）、运行树整树、config 面、8787 进程面。不杀引擎不重启任何进程。