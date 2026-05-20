"""Chang Portfolio API — FastAPI 入口（当前为脚手架，后续扩展 CMS 接口）。"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Chang Portfolio API",
    description="Personal portfolio CMS backend (React site + admin)",
    version="0.1.0",
)

# 开发阶段允许本地 Vite 端口；生产请在环境变量中收紧来源
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "chang-portfolio-api"}


@app.get("/api")
def api_root():
    return {
        "message": "Chang Portfolio API",
        "docs": "/docs",
        "health": "/api/health",
    }
