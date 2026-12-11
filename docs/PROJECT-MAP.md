# 涉农信贷项目与部署名称

| 名称 | 身份 |
| --- | --- |
| `race2-fore-end` / `race2-back-end` | 当前维护的 GitHub 前后端仓库 |
| 本地 `race3` | 项目工作区名称，不是另一个 GitHub 仓库 |
| `race-fore-end` / `race-back-end` GitHub 仓库 | 历史竞赛版本 |
| `race-fore-end` Cloudflare Worker | 沿用旧名称的当前入口资源，与同名 GitHub 仓库不是同一对象 |
| `assess.feichuan.ltd` | 当前评估系统域名 |
| `assess-api.feichuan.ltd` | 受隧道承接的后端源站 |

2026-12-12 基础设施盘点映射：入口 → `race-fore-end` Worker → `assess-api.feichuan.ltd` → `race-backend-tunnel` → 后端服务。线上活动 Worker 未标注源码 SHA；配置映射不证明当前 main 已上线。

旧 `intellicoretech.cn` 系列域名在盘点中解析异常，不应作为默认可用入口。历史 README 中的旧域名与端口需要结合对应版本阅读。

改仓库名、Worker 名或归档之前，核对 Git remotes、Actions、Cloudflare 部署目标、源站和外部调用。普通文档与质量维护不应顺带迁移生产资源。
