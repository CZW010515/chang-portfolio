# 安全策略

## 勿提交的内容

- `server/.env`（数据库口令、`SECRET_KEY` 等）
- 任何含真实密钥、生产数据库地址的文件

## 报告问题

通过 GitHub Issues 说明安全问题，勿在公开 Issue 中粘贴密钥或 `.env` 内容。

## 本地 `.env` 说明

仓库若曾误提交过 `.env`，请在轮换 `SECRET_KEY` 与数据库密码后再公开推送。
