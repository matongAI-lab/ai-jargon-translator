# AI 黑话翻译器

选中 AI / 编程术语，按一下快捷键，用大白话解释给你看。

这个项目的主线是一个 **Windows 桌面 EXE 工具**，目标不是让用户学会命令行，而是让普通用户在 Claude、Codex、浏览器、VS Code、终端等场景里遇到术语时，可以快速理解。

```text
产品名：AI 黑话翻译器
英文名：AI Jargon Translator
仓库名：ai-jargon-translator
```

## Why

AI 编程工具越来越强，但它们的回答里经常出现大量专业词：

```text
MCP, sandbox, worktree, manifest, plugin, skill, token, PR, CI, dependency
```

很多新手真正卡住的不是“不努力”，而是阅读过程中被术语打断。这个项目要解决的是：

> 让普通用户在使用 Codex、Claude Code、ChatGPT、GitHub 和终端工具时，不因为专业词而理解断线。

## Product Direction

当前主线已经调整为：

```text
Windows EXE 桌面工具 -> 内置术语库 -> GitHub 在线词库 -> 可选 AI 解释
```

Codex Skill 和浏览器扩展仍然保留，但它们现在是原型资产，不是最终产品形态。

## V2.1 Release

V2.1 是今天发布的第一个产品化版本：

- 只保留 `双击 Ctrl` 作为主触发方式
- 使用 318 个内置本地术语，不联网更新
- 解释窗口始终置顶，尽量不打断用户当前工作流
- 默认不上传用户选中的文本
- 暂未收录时，可以点击「提交缺词」打开 GitHub issue 预填页
- 暂不做登录、账户、云同步、词库入口和在线更新

词库入口、从 GitHub 更新词库、用户自定义词库，统一放到 V3。

## Target Experience

理想使用方式：

```text
1. 用户在任意软件里选中一个词
2. 双击 Ctrl
3. 在始终置顶的小悬浮窗口里看到中文大白话解释
```

第一版优先使用本地词库，解释更快，也不需要把用户当前内容上传出去。后续再考虑接入 AI API，用上下文生成更贴合当前场景的解释。

## MVP Scope

第一版桌面 EXE 建议只做这些能力：

- 全局触发：默认双击 `Ctrl`
- 读取选中文字：触发时临时复制选区，读取后尽量恢复剪贴板
- 本地术语解释：优先命中内置术语库
- 置顶悬浮窗展示：不进入长对话，不打断用户工作流
- Windows 打包：最终输出 `.exe`，普通用户双击即可运行

暂时不做：

- 后台自动监听用户输入
- 未触发时读取剪贴板
- 自动分析整段长文本
- 账户体系、云同步、复杂设置页
- 在线更新词库
- 词库管理入口

## Desktop MVP

桌面 MVP 源码在：

```text
desktop/ai_jargon_translator.py
```

开发阶段可以这样运行：

```bash
python desktop/ai_jargon_translator.py
```

启动后会打开一个始终置顶的小悬浮窗口，并注册触发方式：

```text
双击 Ctrl
```

使用方式：

```text
1. 在 Claude / Codex / 浏览器 / VS Code 里选中一个术语
2. 双击 Ctrl
3. 在置顶悬浮窗口里查看中文大白话解释
```

如果目标软件不允许自动复制选中文字，可以先手动 `Ctrl + C`，再点击窗口里的「解释剪贴板」。V2 没有系统托盘，关闭主窗口会退出工具。

## Missing Terms

如果词库暂未收录某个术语，窗口会显示「提交缺词」按钮。

点击后，程序会打开 GitHub issue 预填页：

- 自动填写术语名
- 不自动上传上下文
- 不自动提交 issue
- 用户确认无敏感信息后，再手动点击 GitHub 的提交按钮

默认 issue 地址：

```text
https://github.com/matongAI-lab/ai-jargon-translator/issues/new
```

开发者可以通过环境变量覆盖目标仓库：

```text
AI_JARGON_GITHUB_REPO=owner/repo
```

## Build EXE

安装打包依赖：

```bash
python -m pip install -r requirements-dev.txt
```

打包 Windows EXE：

```powershell
powershell -ExecutionPolicy Bypass -File desktop\build_exe.ps1 -Python python
```

产物位置：

```text
dist/AI-Jargon-Translator.exe
```

## Current State

仓库里目前已有一个桌面 MVP 和两个原型：

1. **Windows 桌面 MVP**

   通过双击 `Ctrl` 解释选中文字，使用 `data/terms.json` 里的内置本地词库。

2. **Codex Skill 原型**

   用来验证“术语提取 + 大白话解释”的规则。

   ```text
   $ai-glossary 解释上面这段里的专业术语
   ```

3. **Chrome 扩展实验版**

   用来验证网页悬停解释体验。它不是当前主线，但可以继续作为网页场景的旁支实验。

EXE 打包依赖 PyInstaller。源码已经可运行，打包环境需要单独安装开发依赖。

## Codex Skill Prototype

Skill 文件在：

```text
.agents/
└── skills/
    └── ai-glossary/
        ├── SKILL.md
        ├── agents/
        │   └── openai.yaml
        └── references/
            └── core-terms.md
```

关键文件：

- `.agents/skills/ai-glossary/SKILL.md`：skill 的触发描述、工作流和输出规则
- `.agents/skills/ai-glossary/references/core-terms.md`：常见 AI / Codex / Git / 终端 / 插件术语的大白话词库
- `.agents/skills/ai-glossary/agents/openai.yaml`：Codex app 里的 skill 展示信息

保留 `$ai-glossary` 这个内部触发名，避免破坏已能运行的原型。

## Browser Extension Experiment

仓库里还保留了一个 Chrome 扩展实验版：

```text
manifest.json
data/terms.json
popup/
src/
```

它能在网页里标记 `Python`、`HTML`、`MCP`、`GitHub`、`API` 等词，鼠标悬停后显示中文解释卡片。

本地安装方法：

1. 打开 Chrome，进入 `chrome://extensions/`
2. 开启 `Developer mode`
3. 点击 `Load unpacked`
4. 选择本项目根目录
5. 打开普通网页测试术语悬停

这个扩展现在只是旁支实验。当前优先级是 Windows 桌面 EXE。

## Project Structure

```text
.
├── .github/
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md
│       ├── config.yml
│       └── term_request.md
├── .agents/
│   └── skills/
│       └── ai-glossary/
│           ├── SKILL.md
│           ├── agents/
│           │   └── openai.yaml
│           └── references/
│               └── core-terms.md
├── data/
│   └── terms.json
├── desktop/
│   ├── ai_jargon_translator.py
│   └── build_exe.ps1
├── popup/
│   ├── popup.css
│   ├── popup.html
│   └── popup.js
├── src/
│   ├── content.css
│   └── content.js
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── SECURITY.md
├── manifest.json
├── requirements-dev.txt
└── README.md
```

## Roadmap

### V2

- 统一产品名为「AI 黑话翻译器」
- 输出 Windows `.exe`
- 支持双击 `Ctrl` 解释选中文字
- 使用内置本地术语库
- 改成更像产品的轻量桌面 UI
- 支持提交缺词到 GitHub issue 预填页
- 补齐开源发布说明

### V3

- 增加词库入口
- 支持从 GitHub 更新官方词库
- 支持用户自定义术语
- 增加词库版本号和更新失败回退
- 可选接入 AI API，生成上下文解释
- 后续再评估 Codex Plugin、浏览器扩展、VS Code 扩展等形态

## Content Plan

后续可以围绕这个项目写 5 篇文章：

1. 为什么我想做一个「AI 黑话翻译器」
2. 为什么浏览器插件不是第一主线
3. 如何用 Python 做一个选中即解释的桌面工具
4. 如何设计一份给新手看的 AI 术语词库
5. 从 MVP 到开源项目：一个工具如何变成内容 IP

## License

MIT
