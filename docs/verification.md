# 统一预警复核与值班日报 · 运行与复测

## HTTP 入口

| 方法 | 路径 | 代码 |
| --- | --- | --- |
| POST | `/api/journals/read` | [journals](../backend/app/api/journals.py) |
| POST | `/api/journals/save` | [journals](../backend/app/api/journals.py) |
| POST | `/api/bundle` | [routes](../backend/app/api/routes.py) |
| POST | `/search` | [routes](../backend/app/api/routes.py) |
| POST | `/observe` | [routes](../backend/app/api/routes.py) |
| GET | `/static/index.html` | [main](../backend/app/main.py) |
| GET | `/` | [main](../backend/app/main.py) |

[请求与断言示例](../tests/test_review_store.py) · [全部测试](../tests/)

## 评测条件

无需启动服务。检查归档重开、日期与浏览器隔离、冲突写入、请求校验和 ZIP 导出。

默认使用浏览器本地记录，示例事件用于演示。不同浏览器与端口的记录相互隔离。可选归档面向单机环境。

## 部署

本地端口为 `8070`。先按 [启动指南](../README.md) 准备模型。镜像从仓库根目录构建，`docker compose -f deploy/compose.yaml up --build` 仅将端口映射到本机。镜像包含构建时放入的本地模型，请按许可管理。

在已配置模型和依赖的环境中运行 `make check`。只有轻量测试通过时，不能据此认定完整推理可用。
