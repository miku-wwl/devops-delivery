# 历史工程归档

精简前的 1,677 个跟踪文件已在 GitHub 按原始 Blob 逐一恢复并校验。

- [带注释标签 `archive/pre-learning-slim-2026-12-05`](https://github.com/miku-wwl/devops-delivery/tree/archive/pre-learning-slim-2026-12-05)
- [固定源码 `30daf6635b02ff69341ae40181fcb9a4eabffd8b`](https://github.com/miku-wwl/devops-delivery/tree/30daf6635b02ff69341ae40181fcb9a4eabffd8b)
- [归档 Release 与逐文件 SHA-256 清单](https://github.com/miku-wwl/devops-delivery/releases/tag/archive/pre-learning-slim-2026-12-05)

## 现行教材与学习入口

- [Volume 1](../manual/dist/DevOps-Delivery-Observability-Handbook.pdf)。
- [Volume 2 Illustrated Edition](../v2/manual/dist/Enterprise-Platform-SRE-Handbook-Vol2-Illustrated-Edition.pdf)。

## 历史材料

- [Volume 1 Evidence](https://github.com/miku-wwl/devops-delivery/tree/30daf6635b02ff69341ae40181fcb9a4eabffd8b/evidence)、[Volume 2 Evidence](https://github.com/miku-wwl/devops-delivery/tree/30daf6635b02ff69341ae40181fcb9a4eabffd8b/v2/evidence)与[历史阶段验收](https://github.com/miku-wwl/devops-delivery/tree/30daf6635b02ff69341ae40181fcb9a4eabffd8b/v2/docs)。
- [Volume 2 Publication Edition（217 页）](https://github.com/miku-wwl/devops-delivery/blob/30daf6635b02ff69341ae40181fcb9a4eabffd8b/v2/manual/dist/Enterprise-Platform-SRE-Handbook-Vol2-Publication-Edition.pdf)及[技术验收版（172 页）](https://github.com/miku-wwl/devops-delivery/blob/v2.0.0/v2/manual/dist/Enterprise-Platform-SRE-Simulation-Vol2.pdf)。
- [历史教材源稿与工具](https://github.com/miku-wwl/devops-delivery/tree/30daf6635b02ff69341ae40181fcb9a4eabffd8b/v2/manual)和[实验运行器](https://github.com/miku-wwl/devops-delivery/tree/30daf6635b02ff69341ae40181fcb9a4eabffd8b/v2/experiments)。
- P8 学习状态为 `PARTIAL`，Datadog Synthetic 为 `NOT_RUN`。归档保留原状及原始安全发现。

在现有仓库中建立单独的历史检出后，可以按原版文档读取源码及实验材料。需要核对原始 Git 字节时，可用文件清单中的 Blob ID 执行 `git cat-file blob <id>`。

```sh
git fetch origin tag archive/pre-learning-slim-2026-12-05
git worktree add --detach ../devops-delivery-history 30daf6635b02ff69341ae40181fcb9a4eabffd8b
```

## 历史离线检查

在单独历史检出执行原 `manual/tools/verify_evidence.py` 及 `manual/tools/verify_evidence.py --root v2`。旧版版面、图稿、出版结构和验收工具一并保存。

本轮状态为 `HISTORICAL_EVIDENCE_PRESERVED` 和 `HISTORICAL_EXPERIMENTS_NOT_RERUN`。已归档的历史安全发现以原报告为准。
