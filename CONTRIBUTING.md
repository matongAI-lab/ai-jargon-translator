# Contributing

感谢你愿意给「AI 黑话翻译器」增加内容或改进体验。

当前项目主线是 **Windows 桌面 EXE 工具**。Codex Skill 和浏览器扩展是原型资产，贡献时要优先服务这个主线：让用户选中 AI / 编程术语后，可以快速看到中文大白话解释。

V2 的范围已经收住：词库暂时内置在项目里，不做在线更新、词库入口和用户账号。词库更新、用户自定义词库、从 GitHub 下载词库，放到 V3 讨论和实现。

## Main Contribution Targets

### 1. Add Or Improve Terms

现有术语主要分散在两个地方：

```text
.agents/skills/ai-glossary/references/core-terms.md
data/terms.json
```

优先增加这些场景里的词：

- Codex / Claude Code / ChatGPT
- AI Agent / MCP / Plugin / Skill / Connector
- Git / GitHub / PR / issue / worktree
- terminal / shell / sandbox / approval / permission
- 开源项目、构建、测试、CI/CD

写法标准：

- 用中文大白话解释
- 先说“它是什么”
- 再说“它用来干什么”
- 必要时补一句“新手容易误解什么”

示例：

```markdown
| Sandbox | Codex 的安全边界，限制它能读写哪里、能不能联网、哪些命令能跑。 |
```

### 2. Improve The Desktop Product

桌面端主线要优先保持轻量：

- 用户双击 `.exe` 能启动
- 通过双击 `Ctrl` 触发
- 只在用户主动触发时读取选中文字
- 弹窗解释要短、准、像人话
- 不要默认上传用户内容
- 不要在 V2 里引入登录、会员、云同步、在线词库更新

后续添加桌面端代码后，贡献应优先围绕这些目标。

### 3. Improve The Codex Skill Prototype

Skill 行为规则放在：

```text
.agents/skills/ai-glossary/SKILL.md
```

可以改进：

- 什么时候触发 skill
- 单词解释的快速模式
- 默认输出格式
- 教学模式
- 容易混淆术语的处理方式

改 `SKILL.md` 时要保持简洁，不要把大词库塞进去；详细术语继续放到 `references/core-terms.md`。

### 4. Browser Extension Experiment

浏览器扩展相关代码在：

```text
manifest.json
popup/
src/
data/terms.json
```

它现在是旁支实验。只有当你想改网页悬停解释效果时，才优先改这里。

## Writing Rules

- 解释要准、短、像人话。
- 不写百科腔。
- 不确定的内容不要硬写。
- 产品名、API、模型能力如果可能变化，要避免写死。
- 对 `token`、`secret`、`permission`、`sandbox` 这类安全词，要说明实际风险。

## Local Check

提交前建议运行：

```bash
$env:PYTHONUTF8='1'; python C:\Users\Administrator\.codex\skills\.system\skill-creator\scripts\quick_validate.py E:\tishi\.agents\skills\ai-glossary
node --check src/content.js
node --check popup/popup.js
node -e "JSON.parse(require('fs').readFileSync('data/terms.json','utf8'))"
```

如果只改了 skill，可以只跑 skill 校验。
