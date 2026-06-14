# Core Terms

Use these as starting points. Adapt every explanation to the user's source text.

## Codex And AI Agent Terms

| Term | Plain Chinese |
|---|---|
| Agent | 可以自己按目标拆步骤、调用工具、执行任务的 AI 助手。它不只是聊天，还会实际做事。 |
| Codex | OpenAI 的编程代理。它能读代码、改文件、跑命令、检查结果，并和你一起完成软件工程任务。 |
| Claude Code | Anthropic 的编程代理，常在终端或开发环境里帮助用户读写代码、运行命令和处理项目。 |
| Thread | 一段连续的 Codex 对话或任务上下文。可以理解成一个工作会话。 |
| Turn | 对话里的一轮请求和处理过程。你发一个任务，Codex 做完并回复，就是一轮。 |
| Context | AI 当前能看到的信息范围，包括你的消息、文件内容、工具结果和指令。 |
| Context window | 模型一次能处理的信息容量。内容太多时，旧内容可能被压缩或丢掉。 |
| Compaction | 把长对话压缩成摘要，给后续继续工作腾空间。风险是细节可能丢失。 |
| Model | AI 产生回答和判断的核心能力。不同模型在速度、成本、推理能力上不一样。 |
| LLM | 大语言模型，擅长理解和生成文字的 AI 模型。ChatGPT、Claude、Gemini 背后都有这类能力。 |
| Prompt | 给 AI 的任务说明。写得越清楚，AI 越容易按你的目标行动。 |
| Tool call | AI 调用外部工具完成任务，比如读文件、运行命令、查网页、操作 GitHub。 |
| MCP | Model Context Protocol。可以理解成 AI 连接外部工具和数据源的标准插座。 |
| Connector | 连接某个外部服务的通道，比如 GitHub、Google Drive、Slack。通常涉及授权和私有数据。 |
| Skill | Codex 的可复用工作流程说明。它教 Codex 在某类任务里按固定方法做事。 |
| Plugin | Codex 里可安装的能力包。通常可以包含 skills、MCP 配置、应用集成和资源文件。 |
| Hook | 在某些动作前后自动触发的规则或脚本，用来检查、拦截或补充流程。 |
| AGENTS.md | 给 Codex 的项目说明书。里面写项目规则、命令、风格和注意事项。 |
| App Server | Codex 给深度集成产品使用的接口，可以管理线程、审批、流式事件和会话。 |

## Safety And Permission Terms

| Term | Plain Chinese |
|---|---|
| Sandbox | Codex 的安全边界，限制它能读写哪里、能不能联网、哪些命令能跑。 |
| Approval | Codex 做敏感动作前向用户要许可，比如联网、写出工作区、运行高风险命令。 |
| Permission | 某个工具或系统允许做什么。权限越大，能力越强，风险也越高。 |
| Escalation | 请求更高权限来完成当前动作。比如从沙盒内运行改成用户批准后运行。 |
| Secret | 密码、API key、token 等敏感信息。不能写进公开代码或日志。 |
| API key | 调用某个服务的钥匙。泄露后别人可能拿它消耗额度或访问你的数据。 |
| Token | 在 AI 里常指模型处理文字的小单位；在安全里常指访问凭证。看上下文决定意思。 |
| Prompt injection | 外部文本伪装成指令，诱导 AI 做不该做的事。读网页、issue、文档时尤其要小心。 |

## Git And Open Source Terms

| Term | Plain Chinese |
|---|---|
| Git | 记录代码变化的版本管理工具。像项目的时间机器。 |
| Repository | 代码仓库，存放项目代码、历史记录、分支、issue 和协作信息。 |
| Repo | Repository 的简称。 |
| Commit | 一次保存下来的代码修改记录。 |
| Branch | 分支。用来在不影响主线的情况下开发新功能或修 bug。 |
| Pull request | 请求把一组修改合并进主分支。常用于代码审查。 |
| PR | Pull request 的简称。 |
| Issue | 项目里的问题、需求或讨论单。 |
| Diff | 修改前后代码的差异。 |
| Worktree | Git 临时开出的独立工作区，适合并行做多个任务。 |
| Merge | 把一个分支的修改合到另一个分支。 |
| Rebase | 把一串提交挪到新的基础提交上，让历史更线性。新手谨慎用。 |
| Tag | 给某个提交打标签，常用于标记版本发布。 |
| Open source | 开源。代码公开，别人可以查看、学习、使用、修改或贡献。具体权限看 license。 |
| License | 开源许可证，规定别人能怎么使用、修改和分发项目。 |

## Terminal And Development Terms

| Term | Plain Chinese |
|---|---|
| CLI | 命令行界面。通过输入文字命令操作工具，而不是点按钮。 |
| Terminal | 输入和查看命令的窗口。 |
| Shell | 解释并执行命令的程序，比如 PowerShell、bash、zsh。 |
| PowerShell | Windows 上常用的 shell 和脚本环境。 |
| Command | 在终端里让系统或工具执行的指令。 |
| Argument | 传给命令或函数的具体值，比如文件名、目录名、参数值。 |
| Flag | 控制命令行为的小开关，通常以 `-` 或 `--` 开头。 |
| Exit Code | 命令结束后返回的状态数字。通常 0 是成功，非 0 是失败。 |
| Stdout | 程序正常输出内容的通道。 |
| Stderr | 程序输出错误或警告内容的通道。 |
| Working Directory | 命令当前所在的目录。同一个命令在不同目录运行，结果可能不同。 |
| Absolute Path | 从磁盘根位置开始写完整的文件路径。 |
| Relative Path | 相对于当前目录写的文件路径。 |
| PYTHONPATH | 告诉 Python 去哪些目录里找模块的环境变量。 |
| PATH | 系统用来寻找可执行命令的环境变量。 |
| pip | Python 常用包安装工具。 |
| Virtual Environment | 给单个 Python 项目隔离出来的依赖环境，常见名字是 `.venv` 或 `venv`。 |
| ModuleNotFoundError | Python 找不到指定模块时的错误，常见原因是依赖没装、环境选错或路径不对。 |
| Traceback | Python 报错时打印出来的调用路径，末尾通常最关键。 |
| Exception | 程序运行中出现的异常情况，不一定代表程序彻底坏了。 |
| Dependency | 项目依赖的外部库或工具。 |
| Package manager | 安装和管理依赖的工具，比如 npm、pnpm、pip、cargo。 |
| Build | 把源码处理成可运行或可发布产物的过程。 |
| Lint | 自动检查代码风格和常见问题。 |
| Test | 用自动化方式验证代码行为是否符合预期。 |
| CI | 持续集成。每次提交后自动跑测试、检查和构建。 |
| CD | 持续交付或持续部署。自动把通过检查的代码发布出去。 |
| Environment variable | 环境变量。系统或进程里的配置值，常用于存路径、模式、密钥名等。 |
| Manifest | 声明项目、插件、扩展或应用基本信息的配置文件。 |
| Config | 配置。告诉工具应该按什么规则运行。 |

## Web And Extension Terms

| Term | Plain Chinese |
|---|---|
| Browser extension | 浏览器扩展。安装在浏览器里的小工具，可以增强网页能力。 |
| Chrome extension | Chrome 浏览器扩展。 |
| Manifest V3 | Chrome 扩展当前主流规范，规定扩展怎么声明权限、脚本和后台逻辑。 |
| Content script | 浏览器扩展注入网页的脚本，可以读取和修改页面 DOM。 |
| DOM | 浏览器眼里的网页结构树。扩展和前端代码常通过 DOM 找到页面元素。 |
| Side panel | 浏览器右侧或侧边的扩展面板，适合做持续显示的辅助工具。 |
| Context menu | 右键菜单。扩展可以往里面加自己的操作。 |
| API | 软件之间互相调用能力的接口。像一个按规则办事的服务窗口。 |
| SDK | 官方或平台提供的开发工具包，把复杂接口包装得更好用。 |
| HTTP | 浏览器和服务器传输网页数据的规则。 |
| JSON | 常见数据格式，适合程序传递结构化信息。 |
| YAML | 常见配置文件格式，GitHub Actions、Docker、Kubernetes 经常用。 |
| TOML | 偏配置用途的文本格式，比如 Codex 的 config.toml。 |
| CSV | 用逗号分隔表格数据的文本格式，Excel 和程序都容易读取。 |
| Schema | 规定数据应该长什么样的结构说明。 |
| Field | 结构化数据里的一项信息，比如 term、summary、plain。 |
| Array | 按顺序排列的一组值，JSON 里常用方括号表示。 |
| Object | 由一组键值对组成的数据结构，JSON 里常用花括号表示。 |

## GitHub And Open Source Terms

| Term | Plain Chinese |
|---|---|
| GitHub Actions | GitHub 自带的自动化流水线能力，可以自动测试、打包、发布。 |
| Workflow | 一套自动化流程的定义，规定什么时候触发、跑哪些步骤。 |
| Runner | 执行 GitHub Actions 工作流的机器。 |
| Issue Template | 创建 issue 时自动出现的填写模板。 |
| Label | 给 issue 或 PR 分类的小标签。 |
| Assignee | 被分配处理某个 issue 或 PR 的人。 |
| Milestone | 把一组 issue 或 PR 归到某个版本目标里。 |
| Code Review | 别人检查你的代码修改是否合理。 |
| Reviewer | 负责审查 PR 的人。 |
| Maintainer | 长期负责项目方向、质量和发布的人。 |
| Contributor | 给项目提交内容、代码或反馈的人。 |
| Release Notes | 说明新版本改了什么的文字。 |
| Semantic Versioning | 用主版本、次版本、修订版本表达变化程度的版本规则。 |
| Raw File | GitHub 文件的原始文本访问方式，程序下载 JSON 常用 raw 链接。 |
| Protected Branch | 被规则保护、不能随便直接修改的分支。 |
| Commit Message | 描述一次 commit 做了什么的文字。 |
| Draft PR | 还没准备好正式审查的 PR。 |
| SECURITY.md | 说明项目安全边界和漏洞反馈方式的文件。 |
| CONTRIBUTING.md | 告诉别人如何参与项目贡献的文件。 |
| CHANGELOG.md | 记录每个版本变化的文件。 |

## Codex Surface And Configuration Terms

| Term | Plain Chinese |
|---|---|
| Codex CLI | 在终端里使用 Codex 的方式。适合本地项目里读代码、改文件、跑命令。 |
| Codex App | Codex 的桌面工作台。适合把对话、文件、终端结果和工具状态放在一起处理。 |
| Codex IDE Extension | 装在 VS Code 等编辑器里的 Codex 扩展，贴着当前文件和项目上下文工作。 |
| Codex Web | 在浏览器里使用的 Codex 形态，常用于云端任务或远程处理。 |
| Codex Cloud | 把 Codex 任务放到云端环境执行。适合较长任务和并行任务。 |
| Cloud Environment | Codex 云任务运行的开发环境。里面的依赖、网络和权限会影响任务能不能跑通。 |
| Local Environment | 你电脑上的代码、依赖、系统、配置和权限。Codex 本地工作时受它影响。 |
| Slash Command | 以 `/` 开头的快捷命令，比如 `/review`，用来触发固定流程。 |
| Goal Mode | 围绕一个明确目标持续推进的工作模式，直到完成或被阻塞。 |
| Fast Mode | 偏向更快响应的模式。适合小问题，不适合高风险复杂改动。 |
| Appshot | 应用界面的视觉快照，帮助 Codex 判断按钮、布局、报错和状态。 |
| Computer Use | 让 AI 看屏幕、点按钮、输入内容的能力。能力强，但更需要权限边界。 |
| In-app Browser | Codex 自己能控制的内置浏览器，常用于测试本地网页或页面交互。 |
| config.toml | Codex 的配置文件之一，可记录模型、沙盒、权限、MCP、hooks 等设置。 |
| approval_policy | 控制 Codex 什么时候需要向用户申请许可的策略。 |
| sandbox_mode | 控制 Codex 文件和命令权限边界的设置。 |
| read-only | 只读模式。Codex 能看和分析，但不能直接修改文件。 |
| workspace-write | 工作区可写模式。Codex 通常能改当前项目文件，但不能随便写系统其他地方。 |
| danger-full-access | 高权限模式。能力更强，风险也更高，新手不要随便开。 |
| Agent Internet Access | AI 代理是否可以联网。查资料、装依赖常需要它，但要注意外部内容风险。 |
| Automation | 按计划或条件自动触发的任务，比如定时检查、提醒或继续工作。 |
| Remote Connection | 连接远程机器或远程开发环境的能力。关键是权限、网络和凭证。 |
| Managed Configuration | 企业或团队统一管理的配置，个人通常不能随意改。 |
| Governance | 组织对 AI 工具使用方式的管理规则，包括权限、审计和风险控制。 |
| Access Token | 代表身份或权限的访问凭证。泄露后可能被别人拿去访问服务。 |
| Subagent | 主 AI 代理拆出去处理局部任务的子代理。 |
| Memory | AI 用来长期记住偏好或背景的信息。不能当作最新事实来源。 |
| Non-interactive Mode | 不靠来回聊天，而是一次性执行任务的运行方式，适合脚本和 CI。 |
| Auto-review | 自动审查代码改动的能力。能发现问题，但不能替代最终人工判断。 |

## GPT And OpenAI API Terms

| Term | Plain Chinese |
|---|---|
| Responses API | OpenAI 面向对话、工具调用和多模态任务的统一 API。 |
| Chat Completions API | 按消息列表生成模型回复的传统聊天接口。 |
| Structured Output | 让模型按指定结构返回结果，比如固定 JSON，方便程序继续处理。 |
| Function Calling | 模型判断需要调用哪个函数或工具，真正执行通常由开发者程序完成。 |
| Tool | AI 可以调用的外部能力，比如搜索、读文件、跑代码、调用接口。 |
| Tool Choice | 控制模型是否以及如何使用工具的设置。 |
| Built-in Tool | 平台已经提供好的工具，比如文件搜索、网页搜索、代码执行。 |
| File Search | 让 AI 在文件或知识库里检索相关内容。 |
| Retrieval | 先查资料，再让模型基于资料回答，不只靠模型记忆。 |
| Code Interpreter | 让 AI 运行代码来计算、分析或处理文件的工具。 |
| Web Search | 让 AI 查询互联网信息的工具，适合会变化的事实。 |
| Tool Search | 在当前可用工具里查找合适能力。 |
| Apply Patch | 用补丁格式精确修改文件的工具。 |
| Conversation State | 当前对话保留的上下文和任务状态。 |
| Background Mode | 让较长任务在后台运行，完成后再取结果。 |
| Streaming | 模型一边生成一边返回内容，用户不用等完整结果。 |
| Webhook | 一个系统在事件发生时主动通知另一个系统。 |
| WebSocket | 浏览器和服务器之间保持长连接的实时通信方式。 |
| File Input | 把文件作为模型输入，让 AI 基于文件内容回答或处理。 |
| Prompt Caching | 复用重复提示内容，减少延迟或成本。 |
| Token Counting | 计算文本会消耗多少 token，影响上下文、费用和速度。 |
| Reasoning Model | 更擅长多步分析、规划和复杂问题的模型。 |
| Reasoning Effort | 控制模型在推理上投入多少力气的参数。 |
| Guardrail | 限制 AI 输出或行为风险的规则和检查。 |
| Orchestration | 安排多个步骤、工具或代理协同完成任务。 |
| Trace | AI 执行过程的记录，用来排查工具调用、失败原因和耗时。 |
| Eval | 用标准任务和评分方式测试 AI 表现。 |
| Red Teaming | 主动用攻击思路测试系统弱点。 |
| Realtime API | 用于低延迟语音、音频和实时交互的 API。 |
| Embedding | 把内容转成便于计算相似度的数字表示，常用于搜索和推荐。 |
| Moderation | 检查内容是否有违规、危险或不适合发布的问题。 |
| Fine-tuning | 用自己的数据进一步训练模型，让它更贴近特定任务或风格。 |
| Batch | 把大量请求攒在一起异步处理，适合不着急的批量任务。 |
| Rate Limit | 平台限制单位时间内能调用多少次或消耗多少资源。 |
| Deprecation | 官方不再推荐使用某个功能或接口，提醒你要准备迁移。 |
| ChatGPT Actions | 让 ChatGPT 调用外部服务的能力。 |
| Apps SDK | 用来构建 ChatGPT 应用的开发工具。 |
| MCP Server | 按 MCP 标准提供工具或数据的服务。 |
| Secure MCP Tunnel | 更安全地连接远程 MCP 服务的通道。 |

## Claude And Claude Code Terms

| Term | Plain Chinese |
|---|---|
| Claude | Anthropic 推出的 AI 助手和模型系列。 |
| Claude API | 开发者调用 Claude 模型的接口。 |
| Messages API | Claude 用消息列表进行对话请求的 API。 |
| System Prompt | 给 AI 设定角色、规则和边界的高优先级提示。 |
| User Message | 用户在对话里发给模型的问题或要求。 |
| Assistant Message | 模型生成的回复内容。 |
| Content Block | Claude 消息里的一小块内容单元，比如文字块、工具调用块。 |
| Tool Use | Claude 请求调用某个外部工具的机制或内容块。 |
| Tool Result | 外部工具执行后返回给 Claude 的结果。 |
| Extended Thinking | Claude 面向复杂任务的更深入推理能力。 |
| Thinking Budget | 限制模型用于思考过程的 token 预算。 |
| Cache Control | 告诉模型服务哪些提示内容可以缓存的设置。 |
| Cache Breakpoint | 长提示里的缓存分界点，稳定内容可复用，变化内容重新处理。 |
| Cache Hit | 请求成功复用了缓存内容，通常更快或更省。 |
| CLAUDE.md | Claude Code 项目里的长期说明文件，类似 Codex 的 AGENTS.md。 |
| Permission Mode | 控制 Claude Code 执行动作前是否需要确认的模式。 |
| Auto-accept Edits | 自动接受 AI 对文件的修改。低风险任务方便，高风险改动要谨慎。 |
| Plan Mode | 先让 AI 规划方案，再决定是否执行的模式。 |
| Anthropic Console | Anthropic 给开发者管理 API、模型和配置的控制台。 |
| Usage Limit | 平台对调用次数、用量或额度的限制。 |
| Transcript | 对话、语音或会议被记录成文本后的内容。 |
| Checkpoint | 任务或模型训练过程中的保存节点，像保存点。 |

## Explanation Patterns

- "X 可以理解成 Y" gives quick intuition.
- "它主要用来 Z" explains purpose.
- "在这段里，它的作用是..." ties the term back to the source.
- "容易误解的是..." prevents beginner mistakes.
