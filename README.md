# Bid Automation MVP

一个用于“招标信息发现 -> 初筛 -> 打分 -> 跟进”的最小可用后端项目。

## 快速开始

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

打开 `http://127.0.0.1:8000/docs` 查看接口文档。

## 已实现模块

- `POST /projects`：录入招标项目。
- `GET /projects`：查看项目列表。
- `POST /projects/{id}/score`：对项目执行 MVP 打分。
- `GET /health`：健康检查。

## 下一步建议

- 接入定时采集（Celery + Redis）。
- 将打分规则改为可配置（YAML/DB）。
- 增加流程状态机与任务分配。
