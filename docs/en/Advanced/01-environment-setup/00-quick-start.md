---
title: "1.0 Quick Start"
description: "Set up your environment and start AI coding in 5 minutes"
chapter: "Chapter 1"
---

# 1.0 Quick Start

> **After reading this section, you will be able to:**
>
> - Install Git, Node.js, and Claude Code
> - Configure the pnpm package manager and a China mirror to speed up downloads
> - Set up AICodeWith models and start AI coding

This section provides the simplest and most straightforward setup process so you can start AI coding quickly.

> **Windows user?** Start reading below.
> **Mac/Linux user?** [Click here to jump to the installation guide](#mac-linux-users)

---

## Windows Users {#windows-users}

### 1. Install [Git](https://git-scm.com/install/windows)

**Download**:<https://registry.npmmirror.com/-/binary/git-for-windows/v2.52.0.windows.1/Git-2.52.0-64-bit.exe>

![image-20260203180304836](/images/Advanced/image-20260203180304836.png)

After downloading, double-click to install, and **just keep clicking "Next"** (skip if already installed).

### 2. Install [Node.js](https://nodejs.org/zh-cn/download)![image-20260203180429883](/images/Advanced/image-20260203180429883.png)

**Download**:<https://npmmirror.com/mirrors/node/v24.13.0/node-v24.13.0-x64.msi>

After downloading, double-click to install, and **just keep clicking "Next"** (skip if already installed).

### 3. Verify the Installation

Press `Win + X`, then choose **Terminal (Admin)** or **Windows PowerShell**, and run:

```powershell
git --version
node -v
```

If version numbers are displayed, the installation was successful.

![image-20260203180527608](/images/Advanced/image-20260203180527608.png)

If you see a "command not recognized" message, close the terminal and open it again. If that still doesn't work, restart your computer.

### 4. Configure a China Mirror and Install pnpm

Run the following in PowerShell:

```powershell
npm config set registry https://registry.npmmirror.com/; npm install -g pnpm; pnpm setup; pnpm config set registry https://registry.npmmirror.com/
```

![image-20260203180609407](/images/Advanced/image-20260203180609407.png)

::: warning PowerShell execution policy error?

If you get the error "cannot load script because running scripts is disabled on this system" when running commands in PowerShell, start PowerShell as an administrator, then run:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then rerun the command above.

![image-20260203180635579](/images/Advanced/image-20260203180635579.png)

:::

### 5. Install Claude Code

Run the following in PowerShell:

```powershell
npm install -g @anthropic-ai/claude-code
```

After the installation finishes, run:

```powershell
claude
```

If you see the Claude Code welcome screen, the installation was successful!

![image-20260203180714506](/images/Advanced/image-20260203180714506.png)

::: warning If you see "No suitable shell found"

This means Git was not installed correctly. Please set the environment variable:

1. Press `Win + S` and search for "environment variables"

   ![image-20260203180856348](/images/Advanced/image-20260203180856348.png)

2. Click "Edit the system environment variables"

3. Click "Environment Variables"

   ![image-20260203180925214](/images/Advanced/image-20260203180925214.png)

4. Under "System variables", click "New"

5. Variable name: `CLAUDE_CODE_GIT_BASH_PATH`

6. Variable value: `C:\Program Files\Git\bin\bash.exe`

   ![image-20260203181030343](/images/Advanced/image-20260203181030343.png)

7. Click OK to save, then **restart PowerShell** and try again

If it still doesn't work, uninstall Git and reinstall it.

:::

---

## Mac/Linux Users {#mac-linux-users}

### 1. Install Git

**macOS**:

- The first time you type `git` in Terminal, you'll be prompted to install the Xcode Command Line Tools. Just click Install.
- Or run it manually: `xcode-select --install`
- If you want the latest version, use Homebrew: `brew install git`

**Linux**:

```bash
# Ubuntu/Debian
sudo apt update && sudo apt install git -y

# CentOS/RHEL
sudo yum install git -y
```

### 2. Open Terminal

- **Mac**: Press `Cmd + Space`, then type "Terminal"
- **Linux**: Press `Ctrl + Alt + T`

### 3. Run the Environment Initialization Script

This script will automatically install Node.js, pnpm, and configure a China mirror:

**macOS:**

```bash
curl -fsSL https://cnb.cool/vibevibe/scripts/-/git/raw/main/init-node-mac.sh | sed 's/\r$//' | sh && npm install -g pnpm && pnpm config set registry https://registry.npmmirror.com/ && pnpm setup
```

**Linux:**

```bash
curl -fsSL https://cnb.cool/vibevibe/scripts/-/git/raw/main/init-node-linux.sh | sed 's/\r$//' | sh
```

After the script finishes, **please reopen the terminal window** (or run `source ~/.bashrc` / `source ~/.zshrc`) to apply the configuration.

This script automatically sets up the following: **nvm** (Node Version Manager, used to switch between Node.js versions), **Node.js** (the JavaScript runtime used to execute TypeScript code), **pnpm** (a package manager that is faster and more space-efficient than npm), and **a China mirror** (configures the Taobao mirror to speed up dependency downloads).

### 3. Verify the Installation

```bash
git --version
node -v
```

If version numbers are displayed, the installation was successful.

### 4. Install Claude Code

```bash
npm install -g @anthropic-ai/claude-code
```

After the installation finishes, run:

```bash
claude
```

If you see the Claude Code welcome screen, the installation was successful!

---

## Configure AICodeWith Models {#config-glm}

After installing Claude Code, connect it to AICodeWith.

### Step 1: Create an API key

Sign in to [AICodeWith](https://aicodewith.ai/en/dashboard/api-keys), create an API key in the dashboard and copy it privately. Use your own key; never paste it into public code, screenshots or a repository.

![Create an API key in the AICodeWith dashboard](/images/AICodeWith/step3-create-key.webp)

### Step 2: Connect Claude Code

If you use CC Switch, select the Claude Code tab, add a provider, search for AICodeWith, paste your own key and enable the provider. Otherwise, follow the [Claude Code setup guide](https://docs.aicodewith.ai/en/docs/claude-code-cli); back up existing settings before overwriting them.

![Find AICodeWith in CC Switch](/images/AICodeWith/step2-search-aicodewith.webp)

![Set the API key for Claude Code](/images/AICodeWith/step4-paste-key.webp)

### Step 3: Verify the connection

Open a new terminal, run `claude`, send a short test message and verify the corresponding request in your AICodeWith usage history. Claude Code uses `https://api.aicodewith.ai` (without an added /v1). See the [complete CC Switch guide](https://docs.aicodewith.ai/en/docs/cc-switch).

**Model recommendations:** Claude Sonnet 5.5 for everyday coding and debugging; GPT-6.2 Sol in Codex for multi-step development. Recommendations are for reference only; check the [current model list and prices](https://aicodewith.ai/en/models) or [ask AICodeWith support](https://aicodewith.ai/en/contact) if you need help.

---

## About nvm (Optional) {#about-nvm}

The initialization script for Mac/Linux users automatically installs nvm (Node Version Manager). If Windows users want to manage multiple Node.js versions, you can install nvm:

![image-20260203181915052](/images/Advanced/image-20260203181915052.png)

**Download** link:<https://ghfast.top/https://github.com/coreybutler/nvm-windows/releases/download/1.2.2/nvm-setup.zip>

Or:<https://nvm.uihtm.com/nvm-1.2.2-setup.zip>

**Set the mirror after installation**:

```powershell
nvm node_mirror https://npmmirror.com/mirrors/node/
nvm npm_mirror https://npmmirror.com/mirrors/npm/
```

**Common commands**:

```bash
nvm install 24.13.0  # Install a specific version
nvm use 24.13.0      # Use a specific version
nvm list             # View installed versions
```

::: details 🔄 Click to try it: Node Version Manager
Try switching between different Node.js versions:

<NodeVersionManager />

> 💡 **Practice**: Click different versions to switch and observe how the current version changes.
>
> 🎯 **Core concept**: nvm lets you manage multiple Node.js versions on the same computer.
:::

---

## FAQ {#faq}

### Q: Ran into an error during installation?

Copy the error message and give it to an AI assistant. It will help you solve it.

### Q: Do I have to use a fixed model?

No. Select a model appropriate for your tool, task and budget from the [model list](https://aicodewith.ai/en/models).

### Q: I already installed Node.js separately. Can I still install nvm?

Yes. nvm manages its own separate Node.js versions and won't affect the version you previously installed. After installing nvm, you can use `nvm use` to switch versions or `nvm install` to install new ones.

---

## Next Steps {#next-steps}

After finishing the environment setup, continue reading:

- [1.1 The Evolution of Code Formats](./01-code-formats.md)
- [1.2 Understanding the Tech Stack](./02-tech-stack.md)
- [1.5 Package Management and Project Configuration](./05-package-manager-and-config.md)
- [1.7 Create Your First Project](./07-creating-project.md)