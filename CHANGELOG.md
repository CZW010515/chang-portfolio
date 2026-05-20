# Changelog

## [Unreleased]

### Added

- Monorepo 脚手架：`site`（React + Vite）、`admin`（React + Vite）、`server`（FastAPI）
- 根目录开源文档与 `.gitignore`
- `GET /api/health` 健康检查接口

### Changed

- 替换误拷的 OSS 项目 `main.py`，改为本仓库可用的 FastAPI 入口

### Security

- `server/.env` 纳入 gitignore；提供 `server/.env.example`
