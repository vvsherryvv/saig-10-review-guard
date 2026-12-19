# 10 · 统一预警复核与值班日报

按事件查看示例截图，记录确认、误报和处置过程，生成可下载的当日日报。

[源码导读](#源码导读) · [系统架构](docs/ARCHITECTURE.md) · [接口与复测](docs/verification.md) · [样例数据](sample_data/) · [交付材料](deliverables/) · [模型清单](models/README.md)

![统一预警复核与值班日报演示](deliverables/10/10-1.png)

## 源码导读

| 环节 | 实现 |
| --- | --- |
| 复核状态与日报生成 | [`frontend/src/services/review.js`](frontend/src/services/review.js) |
| 复核记录接口 | [`backend/app/api/journals.py`](backend/app/api/journals.py) |
| SQLite归档 | [`backend/app/repositories/reviews.py`](backend/app/repositories/reviews.py) |
| 证据打包 | [`backend/app/services/evidence.py`](backend/app/services/evidence.py) |
| 本地预览 | [`backend/app/dashboard.py`](backend/app/dashboard.py) |
| 前端交互 | [`frontend/src/views/review.js`](frontend/src/views/review.js) |
| 回归测试 | [`tests/test_review_store.py`](tests/test_review_store.py) |

[后端入口](backend/app/main.py) 负责组装 FastAPI 服务。浏览器从 [前端入口](frontend/src/main.js) 加载交互逻辑，沿用 `/static` 资源地址，无需额外启动前端服务器。

默认使用浏览器本地记录，示例事件用于演示。不同浏览器与端口的记录相互隔离。可选归档面向单机环境。

## 本地运行

建议使用 Python 3.12 和 Node.js 22。请在仓库根目录运行命令。模型权重未随 Git 源码分发，放在 `models/` 下。复核页可直接运行，无需视觉模型。切换到视觉检索或观察功能时才需要 `ViT-B-16.pt`。

```bash
make install
make dev
```

打开 [本地页面](http://127.0.0.1:8070/)。环境已就绪时可直接 `bash start.sh`。端口可通过 `PORT` 修改。

## 验证

- `make lint` 检查 Python 与 JavaScript 语法。
- `make test` 执行测试。[GitHub Actions](.github/workflows/ci.yml) 只运行无需模型的检查。
- `make benchmark` 复测本题。无需启动服务。检查归档重开、日期与浏览器隔离、冲突写入、请求校验和 ZIP 导出。

详见 [接口、评测条件与部署](docs/verification.md) 和 [开源许可](LICENSE)。

## 演示与兼容性

[五分钟演示](deliverables/10/demo.md) · [一页说明](deliverables/10/summary.pdf)

本仓库默认打开 #10，可单独启动。原导航 `/?7` 至 `/?10` 保留。其他页面按需从 [前端兼容目录](frontend/src/compat/) 加载，对应接口见 [后端兼容目录](backend/app/compat/)。外部帧库可选，独立试运行使用 `sample_data/` 下的静态样图。

[历史联测记录](evaluation/reports/) 包含多题数据。本题的复测口径见上文。样例结果不代表真实街区的准确率。

## 复核记录

- 使用 `python3 backend/app/dashboard.py` 可在 [8100 端口](http://127.0.0.1:8100/?10) 运行纯静态复核演示，其他题的推理接口需要完整服务。
- 可选 SQLite 归档需要使用 `SAIG_REVIEW_BACKUP=1 bash start.sh` 并访问 [归档模式](http://127.0.0.1:8070/?backup=1)。提交复核后，按浏览器标识与日期保存到 `runtime_data/reviews.sqlite3`，已有冲突记录不会被覆盖。请保留浏览器标识并保护本地数据库。
