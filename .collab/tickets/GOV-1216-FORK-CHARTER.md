# GOV-1216-FORK-CHARTER — fork 仓重新定位：修补作业仓（非上游镜像）＋main 血统重建（P1）

- 票号：GOV-1216-FORK-CHARTER
- 开票：主理人（team-lead）· 2026-12-16
- 裁决来源：皮总现场拍板——「用不着合流，现在每次我都是直接拉主干，只有有必要的时候才更新 fork，用处是对我当前本地实际运行的主干要做修补动作的时候的仓」「fork 重建成 0.7.3 版本，并把我们现在的最新版本推上去就好了啊……基于之前主干版本的整体退役就行了」
- 仓库：D:/Projects/basalt-fork · fork remote = https://github.com/petercham/basalt.git

## ① 事由

前日三腿操作（归档旧线＋合流官方九天＋force-with-lease 重推至 b3a524b6d）隐含前提是「fork 主仓须跟齐官方主干」。皮总明确该前提不成立：日常工作流是直接拉官方主干运行；fork 的唯一用途＝对本机实际运行的 Strata-toolkit 主干做修补动作时的作业仓。故不做同步线维护、不再追赶官方后续提交（官方 tip 今日已再前进至 983aae9f7，按新纪律无需跟进）。

## ② 处置记录（已完成）

1. **main 血统重建**：以 upgrade/v0.7.3（tip 0158d349e＝官方 fc721dec2〔0.7.3〕＋六笔本地补丁：PREFILLFIX E1/E2、LOOPFIX 两刀、UPGRADE073 开发腿读数与冲突解算登记）为基，`checkout --orphan` 新建血统，追加 charter 空提交 c7ef4502f。
   - 新 main tip = c7ef4502f16f1f7fb61d2dabedb175eb89608de6
   - 已 `push fork main --force-with-lease=main:b3a524b6d` 覆盖远程，推送回执 `+ b3a524b6d...c7ef4502f main -> main (forced update)`
2. **旧血脉退役保全**：合流线终点 b3a524b6d 及全部历史对象仍完整在册于本地库（reflog main@{1} 可溯）；归档分支 archive/fork-main-strata-line-20261216 保留于远程侧作退役锚点（本次未动）。远端 ls-remote 复核遭遇镜像通道瞬时 502，推送本身已由回执坐实成功。
3. **未跟踪交接件保全**：五份唯一未跟踪 collab 件（QA-1216-LOOP2/LOOP3-decision-pack、SEM-EVAL-PROBES-20261215、RET-OPS-1215-LOOPFIX-1-P1、RET-OPS-1215-UPGRADE073-1-P1）切分支前已备份至 .scratch/pre-rebuild-collab-backup-20261216/，切支后原样归还工作树。

## ③ 常设纪律（自本票起生效）

| 条 | 纪律 |
|---|---|
| D1 | fork main ＝ 本机在跑 Strata-toolkit 主干的修补作业基线；不设为官方镜像，不设定期合流机制 |
| D2 | 日常取干直接拉官方上游；仅当需要对本机运行主干下补丁时才使用 fork |
| D3 | 新修补一律 commit 到 fork main 现行血统（0.7.3+补丁链）上滚动累积 |
| D4 | 官方主干演进不自动触发 fork 侧任何动作；升级另立票走 upgrade/* 补丁线先例 |

## ④ 账目注记

- 前日 MERGE-OFFICIAL-MAIN-P1 三腿账（commit bf4e18b35 / closeout b3a524b6d）所记「fork 主仓对齐官方」目标，依皮总本令降级为一次性血统修正史实，其产物由本票 D1-D4 接续接管；merge 成果中 deploy-baseline 三面分治四件已在旧 main 血统内，若后续补丁线需要该套基线文件，经 cherry-pick 从 b3a524b6d 移植即可（对象在册）。