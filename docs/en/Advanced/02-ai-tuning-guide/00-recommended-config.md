---
title: "2.0 Recommended Configuration"
description: "Reference for efficient Claude Code configuration"
chapter: "Chapter 2"
---

# 2.0 Recommended Configuration

This will help you quickly set up an efficient AI coding environment. Please make sure you have already installed Claude Code.

## 1. Install Plugins

> Advanced\02-ai-tuning-guide\03-mcp-and-skills.md This section provides a detailed introduction to plugin components.

Open Claude and enter `/plugin` to open the plugin store.

![image-20260203183832193](/images/Advanced/image-20260203183832193.png)

Use the up and down arrow keys on your keyboard to switch between plugins for installation, press Space to select, and press `i` to install. Some plugins will open a browser page during installation for sign-in; just follow the prompts.

![image-20260203184020360](/images/Advanced/image-20260203184020360.png)

### Recommended Plugins

We recommend installing the following official plugins. You can also choose the plugins you need based on their descriptions:

| Plugin Name | Description |
|---------|---------|
| code-review | Code review |
| code-simplifier | Code simplification |
| commit-commands | Commit commands |
| context7 | Library documentation lookup |
| feature-dev | Feature development wizard |
| frontend-design | Frontend UI design |
| github | GitHub operations |
| playwright | Browser automation |
| pr-review-toolkit | PR review toolkit |
| pyright-lsp | Python language server |
| supabase | Supabase database |
| TypeScript-lsp | TypeScript language server |

## 2. Install CC-SWITCH

Install [CC-SWITCH](https://github.com/farion1231/cc-switch) to manage multiple AI model providers, MCP, and Skills.

### For Windows Users

Download the latest version from the official [Releases](https://github.com/farion1231/cc-switch/releases) page, or quickly download the installer through the link below:

<https://ghfast.top/https://github.com/farion1231/cc-switch/releases/download/v3.10.3/CC-Switch-v3.10.3-Windows.msi>

### For macOS Users

Open Terminal and install it with Homebrew:

```bash
brew tap farion1231/ccswitch
brew install --cask cc-switch
```

### For Linux Users

Please refer to [cc-switch/README_ZH.md](https://github.com/farion1231/cc-switch/blob/main/README_ZH.md) for installation.

## 3. Basic Configuration

Manage Claude Code and Codex as separate providers in CC Switch.

Sign in to [AICodeWith](https://aicodewith.ai/en/dashboard/api-keys), create an API key in the dashboard and copy it privately. Use your own key; never paste it into public code, screenshots or a repository.

![Create an API key in the AICodeWith dashboard](/images/AICodeWith/step3-create-key.webp)

### Add AICodeWith as a provider

Select Claude Code, add a provider, search for AICodeWith, paste your own key, add and enable the provider. Retain the original provider so you can switch back later.

![Add a provider](/images/AICodeWith/step1-add-provider.webp)

![Search for AICodeWith](/images/AICodeWith/step2-search-aicodewith.webp)

![Fill in the API key for Claude Code](/images/AICodeWith/step4-paste-key.webp)

For Codex, switch to its own tab and choose its AICodeWith preset. Do not copy Claude Code's base URL into Codex. See the [Codex setup guide](https://docs.aicodewith.ai/en/docs/codex-cli) and [CC Switch guide](https://docs.aicodewith.ai/en/docs/cc-switch).

![Configure Codex separately](/images/AICodeWith/codex-fill-key.webp)

### Switch Providers

Select the provider and enable it; verify which client tab is active.

![Enable the AICodeWith provider](/images/AICodeWith/step6-switch-config.webp)

### Restart the Application

Open a new terminal, run `claude` or `codex`, send a short test and verify the actual request in AICodeWith usage history.

**Model recommendations:** Claude Sonnet 5.5 for everyday coding and debugging; GPT-6.2 Sol in Codex for multi-step development. Recommendations are for reference only; check the [current model list and prices](https://aicodewith.ai/en/models) or [ask AICodeWith support](https://aicodewith.ai/en/contact) if you need help.

## 4. MCP Management

Click the "MCP" button in the upper-right corner to enter the MCP management interface. You can click the Import Existing button to import and view the MCPs installed through plugins:

![image-20260203185306838](/images/Advanced/image-20260203185306838.png)

If you have not installed the context7 plugin, you can click the upper-right corner here to add the context7 MCP server.

> After installation, enter usecontext7 during a conversation, and the AI will call the context7 plugin to look up official documentation, improving the accuracy of the code it writes.

![image-20260203184852968](/images/Advanced/image-20260203184852968.png)



## 5. Skills Management

Click the "Skills" button in the upper-right corner to enter the skills management interface:

- **Discover Skills**: Automatically scan preconfigured GitHub repositories (Anthropic official, ComposioHQ, community, etc.)
- **Custom Repositories**: Supports adding custom repositories (including subdirectory scanning)
- **Install Skills**: Click "Install" to install with one click to `~/.claude/skills/`
- **Uninstall Skills**: Click "Uninstall" to safely remove and clean up state
- **Manage Repositories**: Add/remove custom GitHub repositories

For this tutorial, we recommend the following skills. Readers can use them as needed.