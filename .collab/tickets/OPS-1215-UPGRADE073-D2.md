# OPS-1215-UPGRADE073-D2 — 0.7.3 第二刀换件前构建面核验＋换后读数（工程席腿）

## 票头（登记区）

- 票 ID：OPS-1215-UPGRADE073-D2
- 票型：施工（换件前构建核验＋换后读数·升版票 D-2 实投段的工程席腿）
- 主票＝OPS-1215-UPGRADE073-1（QA 验收 23:2x 已过·GPU 面与精度对照候 yield window）；顺序硬门＝OPS-1214-DEPLOY-1 收口（已达成：段一/段二绿·段三读数由本票换后窗共窗兑现）
- 决策者口令（2026-12-15 13:29）＝采认「0.7.3 第二刀换件」＝本票立票依据
- 换件动作（运行树 D:\Strata-toolkit）＝host 代执（口令豁免惯例沿 C-1/C-2/K1/DEPLOY-1 段二先例）＝席位零写运行树；停/启 8787＝看门狗自动重拉通道（用户既定口径：杀引擎→看门狗探测端口关闭重拉＝丝滑）
- 席位＝工程席（software-team-engineer·fresh eyes·engineer-d2）

## 票体四字段

### ① 目标

在 host 换件窗内完成：(A) 换件前 0.7.3 构建件复验；(B) 换件后引擎烟测＋E1/E2 锚点实测；(C) 与 OPS-1214-DEPLOY-1 段三读数共窗兑现（DONE 行新口径对表＋并发窗 prefill 抽查）；(D) 升版票候补 GPU 面读数尽力面（引擎在岗后若 GPU 空闲允许则跑点名组，否则如实登记候下一窗）。

### ② 规格（写死时序）

1. 构建件复验（换件前·host 未动运行树时现读）：
   - `.scratch/OPS-1215-UPGRADE073-1/upgrade/bin/basalt.exe`（209,797,632 B·sha256 f88bdba18bcebebb07fe271ccdd805ab08ae6b913259d30875ca379872aa12a1·branch upgrade/v0.7.3 HEAD 265703eb5）存在性与哈希对等；
   - 构建配置与升级证据件（.collab/evidence/20261215-upgrade073-cherrypick.md）登记一致；worktree git status 干净。
2. 换件窗协调（host 腿·工程席只报读数不代写运行树）：
   - host 备份在岗件 → 覆盖 0.7.3 件 → 杀引擎进程 → 看门狗自动重拉 → 工程席等 8787 可服务后开始读数；
   - 回退面：引擎起不来＝host 从备份回退＝工程席如实报红不自行处置。
3. 换后读数（全部 python 只读通道＋HTTP 探针）：
   - 烟测：8787 可服务＋短答正确性（现发探针请求）＋GPU 占用现读；
   - E1 锚：DONE 行 tok/s 分母不含 park/restore/mount 读前工序＝与母票（OPS-1214-PREFILLFIX-1）票面①节 Gherkin 例子对表；慢样本族消失与否＝具名结论行；
   - E2 锚：并发窗（batch>1 激活态）prompt 末尾不再出现同步回填量级耗时＝≥1 枚抽查；
   - DEPLOY-1 段三读数件落位：`.collab/evidence/20261214-prefillfix-postswap-*.md`（命名前缀白名单沿票面）。
4. GPU 点名组尽力面：引擎读数完成后，若 nvidia-smi 显示 GPU 空闲且无在飞请求，跑 `ctest -L gpu -R "conversation_restore_test|reply_checkpoint_test|sleep_wake_test"`（sleep_wake_test Windows SKIP＝沿 DEPLOY-1 段一在册口径）；不空闲则登记候下一 yield window，不强跑。
5. 回流件：`.collab/returns/engineer/RET-OPS-1215-UPGRADE073-D2-P1.md`（读数全录·哈希链·纪律面申报）。

### ③ 验收标准（机械可判）

- 构建件哈希与票头登记值对等（python hashlib 现算退出 0）
- 换后引擎 8787 可服务（HTTP 探针退出 0）＋短答正确
- E1 DONE 行样本≥1 枚在册＋对表结论行具名
- E2 并发窗抽查≥1 枚在册
- DEPLOY-1 段三 postswap 读数件在册（③-4 消账旁证）
- GPU 点名组：跑则全绿在册；不跑则候窗登记具名（两态均合规·如实为准）
- 越界零触：src/** 零改动复算＝空；运行树写动作仅 host 腿（回执面具名）
- 明文 key 零落盘核身

### ④ 边界约束

- 写域：`.scratch/OPS-1215-UPGRADE073-D2/**`＋`.collab/returns/engineer/RET-OPS-1215-UPGRADE073-D2-*`＋`.collab/evidence/20261214-prefillfix-postswap-*.md`
- 禁动：src/**、tests/**、运行树整树（host 腿外）、main 分支史账、他票票面、8787 配置面（config 不动＝仅换 exe）
- 未 push；不消费未落盘件；跨席交互经主理人
- 完工后主理排 QA（本票 QA 面另立）

## 依据链

- 升版证据件 `.collab/evidence/20261215-upgrade073-cherrypick.md`（构建完工读数·锚点行号在册）
- DEPLOY-1 票面 `.collab/tickets/OPS-1214-DEPLOY-1.md`（段三形制②-0/①节·postswap 命名前缀）
- UPGRADE073-1 票面（D-2 实投另次装配动作＋候本票收口顺序约束·现读已满足）
- 运行树现读（2026-12-15 13:29）：在岗 engine-0.7.2/bin/basalt.exe＝sha256 cd0efb7a…（＝仓根 bin/basalt.exe 对等·0.7.2-patched 态）；备份件 bak-20261214-prefillfix＝71fb1cac…（官方 0.7.2）

（模板尾·append-only）