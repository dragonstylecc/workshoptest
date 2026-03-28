# OpenClaw 搭建指南

> OpenClaw 是一个开源 AI 操作系统/助手，支持自托管部署，能真正执行任务（清理邮件、整理文件、修复代码等）。
> GitHub: https://github.com/openclaw/openclaw  |  文档: https://docs.openclaw.ai

---

## 目录

1. [系统要求](#1-系统要求)
2. [方式一：NPM 快速安装（推荐新手）](#2-方式一npm-快速安装推荐新手)
3. [方式二：Docker Compose 部署（推荐生产环境）](#3-方式二docker-compose-部署推荐生产环境)
4. [方式三：Ansible 自动化部署（生产级加固）](#4-方式三ansible-自动化部署生产级加固)
5. [配置说明](#5-配置说明)
6. [常用命令](#6-常用命令)
7. [频道接入（Telegram / Discord / 微信等）](#7-频道接入)
8. [常见问题](#8-常见问题)
9. [参考链接](#9-参考链接)

---

## 1. 系统要求

| 项目 | 最低配置 | 推荐配置 |
|------|---------|---------|
| CPU | 2 vCPU | 4+ vCPU |
| 内存 | 4 GB | 8-16 GB |
| 磁盘 | 10 GB | 250 GB SSD |
| 系统 | Linux / macOS / Windows(WSL2) | Ubuntu 22.04+ |
| Node.js | 22.16+ | 24+ |
| Docker | 24+ (Docker方式) | 27+ |
| 网络 | 出站 HTTPS（访问 AI API） | 稳定网络 |

**必需：** 至少一个 AI 模型 API Key（Anthropic / OpenAI / Google / OpenRouter）

---

## 2. 方式一：NPM 快速安装（推荐新手）

### 2.1 安装 Node.js

```bash
# Windows (winget)
winget install OpenJS.NodeJS.LTS

# macOS (Homebrew)
brew install node@24

# Linux (Ubuntu/Debian)
curl -fsSL https://deb.nodesource.com/setup_24.x | sudo -E bash -
sudo apt install -y nodejs
```

### 2.2 安装 OpenClaw

**macOS / Linux 一键安装：**
```bash
curl -fsSL https://openclaw.ai/install.sh | bash
```

**Windows PowerShell 一键安装：**
```powershell
iwr -useb https://openclaw.ai/install.ps1 | iex
```

**手动安装：**
```bash
npm install -g openclaw@latest
```

### 2.3 初始化配置

```bash
openclaw onboard --install-daemon
```

向导会引导你：
1. 输入 AI 模型 API Key
2. 选择默认模型
3. 配置 Gateway 守护进程
4. 生成安全令牌

### 2.4 验证安装

```bash
openclaw gateway status    # 检查网关状态
openclaw doctor            # 诊断配置问题
openclaw dashboard         # 打开管理面板 (http://127.0.0.1:18789)
```

---

## 3. 方式二：Docker Compose 部署（推荐生产环境）

### 3.1 安装 Docker

```bash
# Ubuntu/Debian
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER

# Windows：安装 Docker Desktop + 启用 WSL2
# macOS：安装 Docker Desktop
```

### 3.2 克隆项目

```bash
git clone https://github.com/openclaw/openclaw.git
cd openclaw
```

### 3.3 配置环境变量

创建 `.env` 文件：
```bash
# AI 模型 API Keys（至少配置一个）
ANTHROPIC_API_KEY=sk-ant-xxxxx
OPENAI_API_KEY=sk-xxxxx

# 可选：OpenRouter（聚合多个模型）
# OPENROUTER_API_KEY=sk-or-xxxxx

# 时区
TZ=Asia/Shanghai
```

### 3.4 Docker Compose 配置

创建或使用项目自带的 `docker-compose.yml`：

```yaml
version: "3.8"

services:
  openclaw-gateway:
    image: ghcr.io/openclaw/openclaw:latest
    container_name: openclaw
    restart: unless-stopped
    ports:
      - "18789:18789"       # Gateway 端口
    volumes:
      - openclaw-config:/root/.openclaw      # 配置和凭据
      - openclaw-workspace:/root/workspace   # 工作空间
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - TZ=${TZ:-Asia/Shanghai}
    mem_limit: 2g
    healthcheck:
      test: ["CMD", "openclaw", "gateway", "status"]
      interval: 30s
      timeout: 10s
      retries: 3

volumes:
  openclaw-config:
  openclaw-workspace:
```

### 3.5 启动服务

```bash
# 快速启动（使用项目自带脚本）
./docker-setup.sh

# 或者手动启动
docker compose up -d

# 查看日志
docker logs -f openclaw
```

### 3.6 生产环境加固（可选）

使用 Nginx 反向代理 + SSL：

```nginx
server {
    listen 443 ssl;
    server_name openclaw.yourdomain.com;

    ssl_certificate     /etc/letsencrypt/live/openclaw.yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/openclaw.yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:18789;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

---

## 4. 方式三：Ansible 自动化部署（生产级加固）

```bash
curl -fsSL https://raw.githubusercontent.com/openclaw/openclaw-ansible/main/install.sh | bash
```

自动配置：UFW 防火墙、Fail2ban、Tailscale VPN、Docker 隔离。

---

## 5. 配置说明

### 5.1 配置文件位置

```
~/.openclaw/openclaw.json    # 主配置文件（JSON5 格式，支持注释）
```

### 5.2 核心配置结构

```json5
{
  // 认证
  "auth": {
    "token": "your-256-bit-hex-token"  // openssl rand -hex 32 生成
  },

  // 网关
  "gateway": {
    "bind": "127.0.0.1",     // 绑定地址
    "port": 18789,            // 端口
    "controlUI": false,       // 生产环境关闭 UI
    "enableMdns": false       // 关闭 mDNS 发现
  },

  // 模型配置
  "models": {
    "default": "claude-sonnet-4-20250514",
    "providers": {
      "anthropic": { "apiKey": "sk-ant-xxx" },
      "openai": { "apiKey": "sk-xxx" }
    }
  },

  // 代理/沙箱
  "agents": {
    "sandbox": true,          // 沙箱模式
    "promptInjectionDefense": true
  },

  // 身份
  "identity": {
    "name": "MyClaw",
    "theme": "dark"
  },

  // 频道
  "channels": {
    // Telegram / Discord / 微信等配置
  },

  // 定时任务
  "cron": {
    // 自动化任务调度
  }
}
```

### 5.3 配置管理命令

```bash
openclaw config get gateway.port      # 查看配置
openclaw config set gateway.port 8080 # 修改配置
openclaw config unset auth.token      # 删除配置
openclaw configure                    # 交互式配置向导
```

配置文件修改后自动热重载，无需重启服务。

---

## 6. 常用命令

| 命令 | 说明 |
|------|------|
| `openclaw onboard` | 初始化引导向导 |
| `openclaw gateway status` | 检查网关状态 |
| `openclaw gateway restart` | 重启网关 |
| `openclaw doctor` | 诊断配置问题 |
| `openclaw dashboard` | 打开 Web 管理面板 |
| `openclaw configure` | 交互式配置 |
| `openclaw skills list` | 列出已安装技能 |
| `openclaw skills install <name>` | 安装技能 |
| `openclaw logs` | 查看日志 |

**Docker 环境命令：**

| 命令 | 说明 |
|------|------|
| `docker compose up -d` | 启动服务 |
| `docker compose stop` | 停止服务 |
| `docker compose restart` | 重启服务 |
| `docker compose pull` | 更新到最新版 |
| `docker logs -f openclaw` | 查看日志 |
| `docker exec -it openclaw bash` | 进入容器 |

---

## 7. 频道接入

OpenClaw 支持多种即时通讯平台接入：

- **Telegram** — 通过 Bot API 接入
- **Discord** — 通过 Bot Token 接入
- **WhatsApp** — 通过 Web 协议接入
- **微信** — 通过第三方桥接接入
- **Slack** — 通过 App 接入

配置示例（Telegram）：
```json5
"channels": {
  "telegram": {
    "enabled": true,
    "botToken": "your-telegram-bot-token"
  }
}
```

---

## 8. 常见问题

### Q: 端口 18789 被占用？
```bash
openclaw config set gateway.port 19000
```

### Q: 如何备份数据？
```bash
tar -czf openclaw-backup.tgz ~/.openclaw
```

### Q: 如何更新版本？
```bash
# NPM 方式
npm update -g openclaw

# Docker 方式
docker compose pull && docker compose up -d
```

### Q: API Key 安全吗？
API Key 存储在本地 `~/.openclaw/openclaw.json` 中，不会上传到任何第三方服务器。建议使用 `openssl rand -hex 32` 生成 Gateway 认证令牌。

---

## 9. 参考链接

| 资源 | 链接 |
|------|------|
| GitHub 仓库 | https://github.com/openclaw/openclaw |
| 官方文档 | https://docs.openclaw.ai |
| 配置参考 | https://docs.openclaw.ai/gateway/configuration-reference |
| Docker 部署指南 | https://docs.openclaw.ai/setup |
| Ansible 加固部署 | https://github.com/openclaw/openclaw-ansible |
| 技能市场 | https://docs.openclaw.ai/skills |
| 社区论坛 | https://github.com/openclaw/openclaw/discussions |
