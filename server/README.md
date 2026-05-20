# server

**FastAPI** 后端。当前提供 `/api/health`；CMS 接口开发中。

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

环境变量：复制 `.env.example` 为 `.env`。详见根目录 [README.md](../README.md)。
