---
title: "5 分钟搭建云端开发环境"
description: "CNB 云原生开发入门指南"
order: 1
---

# 开局一个浏览器，代码环境全搞定

你是否厌倦了：

- 配置开发环境要花好几天？
- 电脑配置不够，Docker 跑不动？
- GitHub 下载慢，clone 一个仓库要半小时？

别折腾了！**打开浏览器就能写代码**，环境自动配置好，所有依赖装好就能用。

> 理论上任何能安装浏览器的设备都能 VibeCoding，甚至是冰箱、电话手表。

## 预装开发环境

本项目基于 [Eyre@VibeVibe.cn](https://www.hangkangfu.cn) 构建并发布的镜像，开箱即用：

- **AI 编程**: Claude Code、OpenAI Codex、Gemini Code Assist
- **运行时**: Node.js 24.x、Python 3.11+、Docker
- **开发工具**: Git、GitHub CLI、VS Code (53 个扩展)
- **运维面板**: 1Panel (端口 34246，用户名 `cnb`，密码 `IloveCNB.`)

详细配置参考 [default-dev-env](https://cnb.cool/nfeyre/default-dev-env)。

## 基础概念

| 概念 | 说明 |
|-----|------|
| **仓库 (Repository)** | 存放代码的地方，相当于一个项目的文件夹 |
| **组织 (Organization)** | 用来管理多个仓库和团队成员的命名空间 |
| **Fork** | 复制别人的仓库到自己账户下，可以自由修改而不影响原仓库 |
| **Clone** | 将远程仓库下载到本地进行开发 |
| **分支 (Branch)** | 代码的独立版本线，用于并行开发不同功能 |

## 1. 注册与登录

打开腾讯云 [cnb.cool](https://cnb.cool)，右上角使用微信扫码登陆注册。

![扫码登录](../public/images/Advanced/image-20260203194524705.jpg)

![注册页面](../public/images/Advanced/image-20260203194703145.png)

### 实名认证（必须）

注册后需要完成实名认证才能使用 CNB 服务。

![实名认证](../public/images/Advanced/image-20260203194825714.png)

完成认证后进入 [认证页面](https://cnb.cool/profile/auth)：

![认证页面](../public/images/Advanced/image-20260203194851637.png)

![填写信息](../public/images/Advanced/image-20260203194948051.png)

## 2. 创建组织

CNB 的仓库必须在组织下管理。点击右上角的 `＋`，选择`创建组织`，填写组织名称及相关描述后，单击`创建`即可完成组织创建。

- [创建组织页面](https://cnb.cool/new/groups)

![创建组织](../public/images/Advanced/image-20260203195108016.png)

![填入组织名](../public/images/Advanced/image-20260203195234651.png)

组织是团队管理成员和资源的命名空间。在创建仓库资源前，需创建组织以管理成员及仓库等资源。

## 3. 创建开发环境

### Fork 仓库

点击打开 [vibestudio-default-dev](https://cnb.cool/vibevibe/vibestudio-default-dev) 仓库，点击 Fork：

![Fork 仓库](../public/images/Advanced/image-20260203195620152.png)

### 启动云原生开发

Fork 到自己的仓库之后，点击"云原生开发"按钮，稍等片刻，等待开发环境创建：

![启动开发环境](../public/images/Advanced/image-20260203195641644.png)

### 连接开发环境

工作空间创建成功后，可以：

- 直接打开 WebIDE 在线编辑
- 通过 SSH 登陆命令，使用安装了 Remote SSH 的 IDE 进行连接

![连接方式](../public/images/Advanced/image-20260203200027101.png)

::: danger
**重要提醒：**

在云端 IDE 修改的代码**必须提交 Git 并推送！**

云原生开发环境会在闲置后自动回收，如果代码没有推送到远程仓库，环境回收后代码将会丢失。
:::

## 4. 配置 Claude Code

云环境已经安装了必要的开发工具，接下来配置模型即可。

访问 [AICodeWith 控制台](https://aicodewith.ai/zh/dashboard/api-keys)，注册或登录后创建 API Key，复制保存自己的密钥。不要将密钥发给他人或提交到 Git。

![在 AICodeWith 控制台创建 API Key](/images/AICodeWith/step3-create-key.webp)

在云开发环境内打开终端。若预装的 GLM 引导允许跳过，先跳过；不要把 AICodeWith Key 填进 GLM 专属配置表单。然后在 Linux 终端运行：

```bash
read -rsp "AICodeWith API Key: " ANTHROPIC_AUTH_TOKEN
echo
export ANTHROPIC_AUTH_TOKEN
unset ANTHROPIC_API_KEY
export ANTHROPIC_BASE_URL=https://api.aicodewith.ai
claude
```

这只在当前终端设置密钥；重开终端需重新配置。若云环境有预置的供应商配置，先备份并确认不会覆盖；需要长期使用时参考 [Claude Code 接入 AICodeWith](https://docs.aicodewith.ai/zh/docs/claude-code-cli) 的 Linux 配置说明。在共享环境中不要把 Key 写到仓库或镜像，项目结束后清理密钥。CNB 的账号、仓库权限及原有 MCP 仍按其自身说明配置，不需要 GLM 编码套餐专属 MCP。

发一句测试消息，通过 AICodeWith 后台核对使用记录。


**模型推荐：** Claude Sonnet 5.5（常规开发、排错），Codex 中的 GPT-6.2 Sol（多步骤编码）。仅供参考，实际可用模型与价格见 [AICodeWith 模型列表](https://aicodewith.ai/zh/models)，配置不清楚可咨询 AICodeWith 客服。

## 5. 本地连接 CNB 仓库

### 获取访问令牌

登录后进入 [访问令牌](https://cnb.cool/profile/token) 页面，创建令牌。

### Clone 仓库

```bash
git clone https://cnb.cool/你的组织名/仓库名.git
# 用户名: cnb
# 密码: 你创建的访问令牌
```

更多用法参考 [CNB 官方文档 - 访问令牌](https://docs.cnb.cool/zh/develops/token)。

## 附录

### 1. 设置中文界面

点击侧边栏插件按钮，安装中文插件：

![插件按钮](../public/images/Advanced/image-20260203202605236.png)

按下 `Ctrl+Shift+P` 组合键显示"命令面板"，然后键入 `display` 筛选并显示"Configure Display Language"命令，按 `Enter`：

![命令面板](../public/images/Advanced/image-20260203202810201.png)

选择"语言"以切换 UI 语言：

![选择语言](../public/images/Advanced/image-20260203202830872.png)

选择中文并确认，自动重启后界面变为中文：

![中文界面](../public/images/Advanced/image-20260203202918342.png)

### 2. 迁移本地已有项目

如果你本地已有项目，可以一键迁移到 CNB：

```bash
cnb-init-from https://你的仓库地址.git
```

### 3. 访问令牌是什么？

访问令牌相当于你的"数字钥匙"，用于：

- 从远程仓库 Clone 代码
- Push 代码到仓库
- 访问制品库

获取方式：登录后进入 [访问令牌](https://cnb.cool/profile/token) 页面创建。

---

更多内容参考：[CNB 官方文档](https://docs.cnb.cool/zh/)
