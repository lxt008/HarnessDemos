# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

HarnessSubAgentDemo — 演示 Claude Code 的 SubAgent 编排能力（Orchestrator + SubAgent 模式）。

核心思想：一个**协调者（Orchestrator/Harness）** 调度多个**专有子 Agent** 协同完成复杂任务，每个子 Agent 分工明确、工具受限。当然也可以并行执行！

## Project Structure

```
.claude/
├── agents/                    # 子智能体定义（Sub-Agents）
│   ├── reviewer.md            # 文档审查专家：检查语法、清晰度、逻辑一致性
│   └── translator.md          # 翻译专家：将英文文档翻译成中文
├── commands/                  # 编排命令（Orchestrator Workflows）
│   └── review-and-translate.md # 协调流程：先审查 → 再翻译 → 汇总输出
└── settings.local.json        # 本地设置
```

## Architecture: Orchestrator + SubAgent 模式

```
用户输入英文文档
      │
      ▼
┌─────────────────────────────┐
│  review-and-translate       │  ← Orchestrator（协调者）
│  (Claude Code)              │
└─────────────────────────────┘
      │
      ├──→ reviewer  (审查文档语法/清晰度)  ← SubAgent 1
      │       └── 仅可用工具: Read
      │
      ├──→ translator (英译中)             ← SubAgent 2
      │       └── 仅可用工具: Read
      │
      └──→ 汇总审查意见 + 翻译结果 输出给用户
```

### 关键约定

- **Agents**（`.claude/agents/*.md`）：每个子 Agent 只做一件事，通过 frontmatter 中的 `tools` 字段限制可用工具
- **Commands**（`.claude/commands/*.md`）：定义编排流程，通过 `@<agent-name>` 语法调用子 Agent（如 `reviewer`、`translator`）
- **Orchestrator** 负责流程控制：串行调度子 Agent、传递上下文、聚合结果
- 每个步骤必须等待上一步完成后再进行（串行编排）

## Usage

```bash
# 在 Claude Code 中执行编排流程
/review-and-translate
```

然后粘贴待处理的英文文档内容，Orchestrator 会自动调度 `reviewer` → `translator` → 汇总输出。

## Development

- 新增子 Agent：在 `.claude/agents/` 下创建 `.md` 文件，定义 `name`、`description`、`tools` frontmatter 和系统提示词
- 新增编排流程：在 `.claude/commands/` 下创建 `.md` 文件，定义流程步骤，通过 `@agent-name` 引用子 Agent
- 子 Agent 建议使用最小工具权限原则（如仅 `Read`），避免越权操作
