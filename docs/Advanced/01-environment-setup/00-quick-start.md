---
title: "1.0 快速开始"
description: "5 分钟完成环境安装，开始 AI 编程"
chapter: "第一章"
---

# 1.0 快速开始

> **阅读完本节后，你将会收获：**
>
> - 完成 Git、Node.js 和 Claude Code 的安装
> - 配置 pnpm 包管理器和国内镜像源，加速下载
> - 配置 AICodeWith 模型，开始 AI 编程

本节提供最简单直接的安装方式，让你快速开始 AI 编程。

> **Windows 用户？** 直接从下面开始阅读。
> **Mac/Linux 用户？** [点击跳转到安装指南](#mac-linux-users)

---

## Windows 用户 {#windows-users}

### 1. 安装 [Git](https://git-scm.com/install/windows)

**下载地址**：<https://registry.npmmirror.com/-/binary/git-for-windows/v2.52.0.windows.1/Git-2.52.0-64-bit.exe>

![image-20260203180304836](/images/Advanced/image-20260203180304836.png)

下载后双击安装，**一直点"下一步"即可**（已安装可跳过）。

### 2. 安装 [Node.js](https://nodejs.org/zh-cn/download)![image-20260203180429883](/images/Advanced/image-20260203180429883.png)

**下载地址**：<https://npmmirror.com/mirrors/node/v24.13.0/node-v24.13.0-x64.msi>

下载后双击安装，**一直点"下一步"即可**（已安装可跳过）。

### 3. 验证安装

按 `Win + X`，选择 **终端（管理员）** 或 **Windows PowerShell**，执行：

```powershell
git --version
node -v
```

如果显示版本号，说明安装成功。

![image-20260203180527608](/images/Advanced/image-20260203180527608.png)

如果提示「无法识别命令」，关闭终端重新打开后再试，如果仍不行则重启电脑。

### 4. 配置国内镜像源并安装 pnpm

在 PowerShell 中执行：

```powershell
npm config set registry https://registry.npmmirror.com/; npm install -g pnpm; pnpm setup; pnpm config set registry https://registry.npmmirror.com/
```

![image-20260203180609407](/images/Advanced/image-20260203180609407.png)

::: warning PowerShell 执行策略错误？

如果在 PowerShell 中运行命令时出现"无法加载脚本，因为在此系统上禁止运行脚本"错误，请以管理员身份运行 PowerShell，然后执行：

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

然后重新运行上面的命令即可。

![image-20260203180635579](/images/Advanced/image-20260203180635579.png)

:::

### 5. 安装 Claude Code

在 PowerShell 中执行：

```powershell
npm install -g @anthropic-ai/claude-code
```

安装完成后，执行：

```powershell
claude
```

如果看到 Claude Code 的欢迎界面，说明安装成功！

![image-20260203180714506](/images/Advanced/image-20260203180714506.png)

::: warning 如果提示「No suitable shell found」

这是 Git 没有正确安装。请设置环境变量：

1. 按 `Win + S` 搜索"环境变量"

   ![image-20260203180856348](/images/Advanced/image-20260203180856348.png)

2. 点击"编辑系统环境变量"

3. 点击"环境变量"

   ![image-20260203180925214](/images/Advanced/image-20260203180925214.png)

4. 在"系统变量"中点击"新建"

5. 变量名：`CLAUDE_CODE_GIT_BASH_PATH`

6. 变量值：`C:\Program Files\Git\bin\bash.exe`

   ![image-20260203181030343](/images/Advanced/image-20260203181030343.png)

7. 确定保存，**重启 PowerShell** 后再试

如果仍无效，卸载 Git 重新安装。

:::

---

## Mac/Linux 用户 {#mac-linux-users}

### 1. 安装 Git

**macOS**：

- 首次在终端输入 `git` 会提示安装 Xcode 命令行工具，点击安装即可
- 或主动执行：`xcode-select --install`
- 如需最新版本，可用 Homebrew：`brew install git`

**Linux**：

```bash
# Ubuntu/Debian
sudo apt update && sudo apt install git -y

# CentOS/RHEL
sudo yum install git -y
```

### 2. 打开终端

- **Mac**：按 `Cmd + Space`，输入 "Terminal"
- **Linux**：按 `Ctrl + Alt + T`

### 3. 执行环境初始化脚本

此脚本将自动安装 Node.js、pnpm，并配置国内镜像源：

**macOS：**

```bash
curl -fsSL https://cnb.cool/vibevibe/scripts/-/git/raw/main/init-node-mac.sh | sed 's/\r$//' | sh && npm install -g pnpm && pnpm config set registry https://registry.npmmirror.com/ && pnpm setup
```

**Linux：**

```bash
curl -fsSL https://cnb.cool/vibevibe/scripts/-/git/raw/main/init-node-linux.sh | sed 's/\r$//' | sh
```

脚本执行完成后，**请重新打开终端窗口**（或执行 `source ~/.bashrc` / `source ~/.zshrc`）使配置生效。

这个脚本会自动完成以下配置：**nvm**（Node 版本管理器，用于切换 Node.js 版本）、**Node.js**（JavaScript 运行环境，用于执行 TypeScript 代码）、**pnpm**（包管理器，比 npm 更快更省空间），以及**国内镜像源**（配置淘宝镜像，加速依赖下载）。

### 3. 验证安装

```bash
git --version
node -v
```

如果显示版本号，说明安装成功。

### 4. 安装 Claude Code

```bash
npm install -g @anthropic-ai/claude-code
```

安装完成后，执行：

```bash
claude
```

如果看到 Claude Code 的欢迎界面，说明安装成功！

---

## 配置 AICodeWith 模型 {#config-glm}

Claude Code 安装完成以后，通过 AICodeWith 接入模型即可开始编程。

**步骤 1：创建 API Key**

访问 [AICodeWith 控制台](https://aicodewith.ai/zh/dashboard/api-keys)，注册或登录后创建 API Key，复制保存自己的密钥。不要将密钥发给他人或提交到 Git。

![AICodeWith 控制台：创建 API Key](/images/AICodeWith/step3-create-key.webp)

**步骤 2：配置 Claude Code**

如果已经安装 CC Switch，打开 Claude Code 标签 → 添加供应商 → 搜索 AICodeWith → 填写自己的 Key → 添加并启用。没有安装 CC Switch 的同学可按 [Claude Code 接入 AICodeWith](https://docs.aicodewith.ai/zh/docs/claude-code-cli) 手动配置；覆盖原有配置之前请备份。

![在 CC Switch 搜索 AICodeWith](/images/AICodeWith/step2-search-aicodewith.webp)
![Claude Code：填写 API Key](/images/AICodeWith/step4-paste-key.webp)

**步骤 3：验证配置**

重开终端输入 `claude`，发送一句测试消息；再查看 AICodeWith 控制台的使用记录确认实际调用。Claude Code 的请求地址是 `https://api.aicodewith.ai`，不要额外拼接 `/v1`。

完整图文：[CC Switch 接入 AICodeWith](https://docs.aicodewith.ai/zh/docs/cc-switch)。


**模型推荐：** Claude Sonnet 5.5（常规开发、排错），Codex 中的 GPT-6.2 Sol（多步骤编码）。仅供参考，实际可用模型与价格见 [AICodeWith 模型列表](https://aicodewith.ai/zh/models)，配置不清楚可咨询 AICodeWith 客服。


---

## 关于 nvm（可选） {#about-nvm}

Mac/Linux 用户的初始化脚本已自动安装 nvm（Node 版本管理器）。Windows 用户如果想管理多个 Node.js 版本，可以安装 nvm：

![image-20260203181915052](/images/Advanced/image-20260203181915052.png)

**下载**连接：<https://ghfast.top/https://github.com/coreybutler/nvm-windows/releases/download/1.2.2/nvm-setup.zip>

或者：<https://nvm.uihtm.com/nvm-1.2.2-setup.zip>

**下载安装后设置镜像**：

```powershell
nvm node_mirror https://npmmirror.com/mirrors/node/
nvm npm_mirror https://npmmirror.com/mirrors/npm/
```

**常用命令**：

```bash
nvm install 24.13.0  # 安装指定版本
nvm use 24.13.0      # 使用指定版本
nvm list             # 查看已安装版本
```

::: details 🔄 点击体验：Node 版本管理器
试试切换不同的 Node.js 版本：

<NodeVersionManager />

> 💡 **练习**：点击不同版本进行切换，观察当前版本的变化。
>
> 🎯 **核心概念**：nvm 让你可以在同一台电脑上管理多个 Node.js 版本。
:::

---

## 常见问题 {#faq}

### Q: 安装过程中遇到错误？

把错误信息复制给 AI，它会帮你解决。

### Q: 必须使用某个固定模型吗？

不必。AICodeWith 支持多种模型，按当前工具协议、任务和预算从 [模型列表](https://aicodewith.ai/zh/models) 中选择。

### Q: 单独安装过 Node.js，还可以安装 nvm 吗？

可以。nvm 会管理独立的 Node.js 版本，不影响你之前安装的版本。安装 nvm 后，你可以用 `nvm use` 切换不同版本，或者用 `nvm install` 安装新版本。

---

## 下一步 {#next-steps}

环境安装完成后，继续阅读：

- [1.1 代码格式演变](./01-code-formats.md)
- [1.2 认识技术栈](./02-tech-stack.md)
- [1.5 包管理与项目配置](./05-package-manager-and-config.md)
- [1.7 创建你的第一个项目](./07-creating-project.md)
