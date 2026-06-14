---
name: ai-glossary
description: Extract and explain AI, Codex, Claude Code, developer-tooling, terminal, Git, browser-extension, and open-source terminology in plain Chinese. Use when the user asks to understand professional terms in Codex/Claude/ChatGPT answers, terminal output, logs, code review comments, AI coding workflows, or when they ask for a glossary, "大白话解释", "术语解释", "给学员讲", or "看不懂这些词".
---

# AI 黑话翻译器 Skill

## Purpose

Turn dense AI and software-engineering language into short, accurate, plain Chinese explanations. Prioritize helping a non-expert keep reading without losing the thread.

## Default Workflow

1. Identify the source text:
   - Use the user's pasted text when provided.
   - If the user says "上面这段", "刚才的回答", or similar, use the visible recent conversation context.
   - If no source text is available, ask the user to paste the Codex/Claude output.
2. Extract terms that would likely block a beginner:
   - Prefer AI-agent, Codex, Claude Code, Git, terminal, browser-extension, web, API, and open-source terms.
   - Ignore ordinary words, filenames, commands, and paths unless they represent a concept the user needs.
   - Merge aliases, for example `repo` -> `repository`, `PR` -> `pull request`.
3. Explain only the useful terms:
   - Default to 5-12 terms.
   - If there are many terms, group by importance and say what was omitted.
   - If a term is ambiguous, explain the meaning that fits the current context first.
4. Use plain Chinese:
   - Start with the conclusion.
   - Explain what it is and what it is used for.
   - Avoid encyclopedia style, long histories, and unnecessary English definitions.
   - Mention risk or boundary when misunderstanding the term could cause mistakes.

Read `references/core-terms.md` when you need ready-made plain-language definitions or when explaining common Codex/AI workflow terms.

## Output Formats

### Compact

Use this by default:

```text
术语大白话

MCP：可以理解成 AI 连接外部工具的标准插座。它让 Codex/Claude 更容易调用文件、数据库、浏览器、GitHub 这类外部能力。
Sandbox：Codex 的安全边界。它限制 Codex 能读写哪些文件、能不能联网、哪些命令需要你批准。
Worktree：Git 临时开出的独立工作区。适合让 Codex 同时做多个任务，互不影响。
```

### Table

Use a table when the user asks for teaching material, comparison, or a handout:

```markdown
| 术语 | 大白话 | 在这段里为什么出现 |
|---|---|---|
| MCP | AI 连接外部工具的标准插座 | 这里是在说 Codex 如何调用外部能力 |
```

### Teaching Mode

Use this when the user says "给学员讲", "明天分析", "做成课程", or similar:

1. Give a one-sentence framing.
2. List the terms in learning order, not appearance order.
3. Add a "容易误解" note for terms beginners often mix up.
4. End with one simple analogy or demo idea.

Keep the teaching version short enough to speak aloud in 3-5 minutes unless the user asks for a longer lesson plan.

## Style Rules

- Prefer "可以理解成..." and "它主要用来..." over formal definitions.
- Do not say a term is simple if it is not.
- Do not over-claim when the source text does not establish a detail.
- If the term is a product or API that may have changed recently, either state uncertainty or verify from official docs when accuracy matters.
- For safety-related terms such as sandbox, permissions, approval, token, and secret, include the practical consequence.

## Common Ambiguities

- `Token` in AI usually means a text unit used for model processing or billing; in security it can mean an access credential. Use context.
- `Model` can mean an AI model, a data model, or a domain model. Explain the active meaning.
- `Plugin`, `skill`, `MCP`, and `connector` are not interchangeable. Explain the user's current surface.
- `CLI`, `terminal`, and `shell` are related but not the same. Explain only as much as the source requires.
