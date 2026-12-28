# Mouse2Agent · Let your AI agent work on all your computers

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-askie-mouse2agent-agents-3bd1f082/badge.svg)](https://www.tensorblock.co/mcp/servers/github-askie-mouse2agent-agents-3bd1f082)

**“Send the report from my Mac to the PC, open it there and tell me if the layout is broken.”**

[Mouse2Agent](https://mouse2agent.com/) is a free app that joins your Mac, Windows and Linux computers. You use one mouse and keyboard for all of them. Through its built-in MCP server, an AI agent can use them too: see a screen, click, type, use the clipboard and move files between computers. You can keep working on one computer while the agent works on another.

This repository holds the agent skill, plugin settings and MCP details. The app itself is a separate download and is not open source.

## Set up

1. Install [Mouse2Agent](https://mouse2agent.com/#download) on each computer and pair them with a six-digit code.
2. On every computer the agent may use, open Settings, AI and turn on **Allow AI control**. It is off by default.
3. Connect your AI tool on one computer. That is enough to reach all computers you allowed.

| Tool | How to connect |
|---|---|
| Any MCP client | Copy the ready-made settings from Settings, AI in the app |
| Claude Code | `/plugin marketplace add askie/mouse2agent-agents`, then `/plugin install mouse2agent@mouse2agent-agents` |
| Gemini CLI | `gemini extensions install https://github.com/askie/mouse2agent-agents` |
| Skill only | `npx skills add askie/mouse2agent-agents --skill mouse2agent` |

The plugins start the server through `scripts/launch.mjs`, which finds the installed app and needs Node.js 18 or later. Without Node.js, use the settings from the app.

[Mouse2Agent setup guide](https://mouse2agent.com/guides/agent-mcp/) · [Browse other agent tools on ToolIndex](https://toolindex.org/)

## What you can ask for

- **Check something on another system.** “Open our site in Edge on the PC and send me a screenshot of the checkout page.”
- **Move work between computers.** “Copy the build from the Linux box to the PC, install it and tell me which version it shows.”
- **Finish a task in an app without an API.** “Fill in this form in the accounting program on the PC. Stop before you submit it.”

## Tools

| Tool | What it does |
|---|---|
| `list_computers` | Names, systems, online state and screen sizes |
| `screenshot` | A full screen or a sharper crop |
| `click`, `move_mouse`, `drag`, `scroll` | Mouse actions |
| `type_text`, `press_keys` | Text and shortcuts |
| `read_clipboard`, `write_clipboard` | The clipboard of one computer |
| `send_files`, `list_transfers` | Files between computers |

## Safety

- AI control is off until you turn it on for a computer.
- When you use the mouse or keyboard of a computer, the agent lets go at once and waits until you have been idle for five seconds.
- **Ctrl + Alt + Shift + Q** stops the agent on every computer.
- A notice stays on the screen while the agent works.
- On Mac and Windows the agent can also use the lock screen and administrator prompts. Allow only computers you would let it use fully.
- Computers connect directly over your local network or your own Tailscale network, encrypted. The AI tool you connect receives the screenshots and clipboard content it asks for and handles them under its own privacy terms.

On Linux, control needs X11. On GNOME with Wayland the agent can look but not click.

## Inspect the server

```sh
docker build -t mouse2agent-mcp .
python3 tests/check.py docker run --rm -i --network none mouse2agent-mcp
```

The container only lists the tools and reports that the app is not running. Controlling computers needs the installed app.

## 中文

[Mouse2Agent](https://mouse2agent.com/zh/) 是一款免费软件，用一套键鼠操作多台 Mac、Windows 和 Linux 电脑。它自带 MCP 服务，AI 可以看屏幕、点击、打字、读写剪贴板，在电脑之间传文件。你用一台电脑工作时，AI 可以在另一台上干活。

1. 在每台电脑上[安装软件](https://mouse2agent.com/zh/#download)，用 6 位数字配对。
2. 在允许 AI 操作的电脑上，打开“设置 → AI → 允许 AI 操作这台电脑”。默认关闭。
3. 在其中一台电脑上接入 AI 工具，配置可以直接从“AI”页复制。

你一动鼠标或键盘，AI 就会让出；按 Ctrl + Alt + Shift + Q 可以随时停止。本仓库只包含技能、插件配置和 MCP 说明，软件本身不开源。

Linux 操作需要 X11。GNOME Wayland 下 AI 只能看，不能点击。Mac 和 Windows 上，授权后 AI 也能操作锁屏和管理员确认窗口。

## License and contact

The files in this repository are under the MIT License. The Mouse2Agent app is free to use under its own [terms](https://mouse2agent.com/terms/). [Privacy](https://mouse2agent.com/privacy/) · [Support](https://mouse2agent.com/support/) · agents@mouse2agent.com
