# Volume 2 企业平台与 SRE

[114 页 Illustrated Edition](manual/dist/Enterprise-Platform-SRE-Handbook-Vol2-Illustrated-Edition.pdf)串联订单服务、GitOps、多租户和可观察性。

1. 从 [`apps/storefront`](apps/storefront/) 的 gateway、库存、支付和订单源代码开始。
2. 读 [`gitops`](gitops/) 中的 Helm 模板、租户角色、平台服务、扩缩容和发布策略。
3. 对照 [`platform`](platform/) 的本地部署入口和 [`iac/gitlab`](iac/gitlab/) 的声明式 GitLab 配置。

平台角色管理 Service 等网络对象，租户部署身份管理工作负载。两者之间的 Service 名称和选择器保持一致。历史集群、凭据与实验材料见[历史工程归档](../docs/HISTORICAL_ARCHIVE.md)。
