# DevOps Delivery Engineering

本仓库用两个连贯案例学习持续交付和 SRE。Volume 1 的 `demo-api` 演示 CI、Helm、GitOps、渐进交付与可观测性。Volume 2 的 `storefront` 演示多服务、消息和数据库依赖、租户边界、平台部署与运维。

## 学习入口

- [Volume 1 DevOps Delivery & Observability（241 页）](manual/dist/DevOps-Delivery-Observability-Handbook.pdf)。
- [Volume 2 Enterprise Platform & SRE Illustrated Edition（114 页）](v2/manual/dist/Enterprise-Platform-SRE-Handbook-Vol2-Illustrated-Edition.pdf)与[平台入口](v2/README.md)。
- [历史出版、实验结果与恢复说明](docs/HISTORICAL_ARCHIVE.md)。

| 目录 | 阅读顺序 |
|---|---|
| [`app/`](app/) | 服务、请求日志、测试与容器镜像 |
| [`delivery/`](delivery/) | Kind、Helm、GitLab/GitHub 门禁、Argo CD/Rollouts 与签名策略 |
| [`observability/`](observability/) | OpenTelemetry、Prometheus 规则、Grafana/LGTM |
| [`v2/apps/`](v2/apps/)、[`v2/gitops/`](v2/gitops/)、[`v2/iac/`](v2/iac/) | 商店服务、平台 GitOps 和 IaC |

## 构建与验证

使用 Python 3.13。在 `app/` 安装 `requirements-dev.txt` 后，执行 `ruff check .`、`ruff format --check .` 和 `pytest --cov`。仓库 CI 建立并扫描两套应用镜像，检查 Kubernetes 配置、冻结 PDF 和历史归档连通性。发布工作流的合成门禁在隔离 Kind 集群运行。

## 范围与许可

历史 Volume 1 的 Datadog 学习为 `PARTIAL`，Datadog Synthetic 变体为 `NOT_RUN`。Volume 2 的历史实验口径见归档。仓库以 [Apache 2.0](LICENSE) 发布。上游素材及依赖的声明见原路径或[完整归档](https://github.com/miku-wwl/devops-delivery/tree/30daf6635b02ff69341ae40181fcb9a4eabffd8b)。
