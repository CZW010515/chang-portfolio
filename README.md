# Chang Portfolio Platform

**个人作品集平台（Monorepo）** — React 对外站点 + React 管理后台 + FastAPI API

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?logo=vite&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136-009688?logo=fastapi&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-6-3178C6?logo=typescript&logoColor=white)

面向 **个人作品集与内容管理** 的全栈脚手架：访客在 `site/` 浏览项目与介绍；作者在 `admin/` 维护展示内容（规划中）；`server/` 提供统一 API 与数据持久化（开发中）。

> **当前状态**：`site` / `admin` 为 Vite + React 初始模板；`server` 已提供健康检查，CMS 业务接口与数据库模型待实现。

---

## 目录

- [亮点](#亮点)
- [系统架构](#系统架构)
- [仓库结构](#仓库结构)
- [技术栈](#技术栈)
- [前置要求](#前置要求)
- [快速开始](#快速开始)
- [开发路线图](#开发路线图)
- [生产检查清单](#生产检查清单)
- [文档与贡献](#文档与贡献)
- [作者](#作者)

---

## 亮点

- **Monorepo 三端分离**：展示站、CMS 后台、API 同仓，职责清晰，便于作品集叙事（React + FastAPI）。
- **技术栈与业务项目互补**：业务实训多为 Vue / Express / Django / Spring；本仓刻意采用 **React + FastAPI** 展示另一套全栈能力。
- **可演进 CMS**：规划支持项目卡片、站点配置、可选博客；后台改内容即可更新对外站，无需改代码发版。
- **开源规范**：MIT、`SECURITY.md`、环境变量模板、根与子目录 `.gitignore`，适合长期维护与公开展示。

---

## 系统架构

```mermaid
flowchart LR
  subgraph clients [前端]
    SITE[site 个人站]
    ADM[admin CMS]
  end
  API[server FastAPI]
  DB[(MySQL 规划中)]
  SITE --> API
  ADM --> API
  API --> DB
```

---

## 仓库结构

```text
chang-portfolio/
├── site/                 # React + Vite + TS（对外个人站）
├── admin/                # React + Vite + TS（管理后台）
├── server/               # FastAPI + SQLAlchemy（规划中）
│   ├── app/main.py
│   ├── requirements.txt
│   └── .env.example
├── docs/
├── scripts/setup-config.ps1
└── README.md
```

---

## 技术栈

| 目录 | 技术 |
|------|------|
| `site/` | React 19、Vite 8、TypeScript、ESLint |
| `admin/` | React 19、Vite 8、TypeScript、ESLint |
| `server/` | FastAPI、Uvicorn、SQLAlchemy、PyMySQL、python-jose（依赖已列，业务待接） |

---

## 前置要求

- Node.js 18+
- pnpm（推荐）或 npm
- Python 3.10+
- MySQL 8（接入数据库阶段需要）

---

## 快速开始

### 1. 后端环境

```powershell
cd server
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

复制配置（仓库根目录）：

```powershell
powershell -ExecutionPolicy Bypass -File ..\scripts\setup-config.ps1
```

启动 API：

```powershell
uvicorn app.main:app --reload --port 8000
```

验证：浏览器打开 `http://127.0.0.1:8000/api/health` 与 `http://127.0.0.1:8000/docs`。

### 2. 对外个人站

```powershell
cd site
pnpm install
pnpm dev
```

默认 `http://localhost:5173`。

### 3. 管理后台

```powershell
cd admin
pnpm install
pnpm dev
```

默认 `http://localhost:5174`（若端口冲突，Vite 会自动递增）。

---

## 开发路线图

| 阶段 | 内容 |
|------|------|
| ✅ 当前 | 三端脚手架、健康检查、开源文档与 gitignore |
| 🔜 下一步 | `projects` 表 + 公开列表 API + admin 登录与 CRUD |
| 🔜 | site 首页项目卡片对接 API |
| 🔜 | 上传封面、站点配置、部署文档 |

---

## 生产检查清单

- [ ] 勿将 `server/.env` 提交到 Git
- [ ] 生产环境更换 `SECRET_KEY` 与数据库强口令
- [ ] `site` / `admin` 执行 `pnpm build` 后由 Nginx 托管静态资源
- [ ] API 使用 HTTPS，CORS 仅允许实际前端域名

---

## 文档与贡献

| 文件 | 说明 |
|------|------|
| [docs/README.md](docs/README.md) | 文档索引（随功能扩充） |
| [SECURITY.md](SECURITY.md) | 安全与密钥 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 贡献约定 |
| [CHANGELOG.md](CHANGELOG.md) | 变更记录 |

---

## 作者

**Chang Zhiwei** · [MIT](LICENSE) · © 2026

```text
git clone https://github.com/CZW010515/chang-portfolio.git
```
