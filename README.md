# 🛡️ Agent Code Sentinel

> Multi-Agent AI-Powered Code Review & Security Analysis System

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-green.svg)](https://python.org)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Agent Code Sentinel 是一个基于**多 Agent 协作**的智能代码审查系统，通过专业化的 AI Agent 团队自动完成代码质量分析、安全漏洞检测、性能优化建议和文档生成。

## 🎯 核心痛点

传统代码审查面临三大问题：
- **效率低下**：人工审查耗时长，成为 CI/CD 瓶颈
- **覆盖面有限**：难以同时兼顾安全、性能、可维护性
- **标准不一**：不同审查者关注点不同，质量参差不齐

Agent Code Sentinel 用多 Agent 协作解决这些问题——每个 Agent 专注一个维度，并行分析后由协调者综合输出报告。

## 🏗️ 架构

```
                    ┌─────────────────┐
                    │   Coordinator   │
                    │   (协调 Agent)   │
                    └────────┬────────┘
                             │
            ┌────────────────┼────────────────┐
            │                │                │
   ┌────────▼────────┐ ┌────▼────────┐ ┌─────▼───────┐
   │  Security Agent │ │Quality Agent│ │Performance  │
   │  (安全分析)      │ │(质量分析)    │ │Agent(性能)   │
   └─────────────────┘ └─────────────┘ └─────────────┘
            │                │                │
            └────────────────┼────────────────┘
                             │
                    ┌────────▼────────┐
                    │  Doc Generator  │
                    │  (文档生成)      │
                    └─────────────────┘
```

### Agent 职责

| Agent | 职责 | 分析维度 |
|-------|------|----------|
| **Security Agent** | 安全漏洞检测 | SQL注入、XSS、硬编码密钥、依赖漏洞 |
| **Quality Agent** | 代码质量评估 | 复杂度、重复代码、命名规范、设计模式 |
| **Performance Agent** | 性能分析 | 算法复杂度、内存泄漏、N+1 查询、缓存策略 |
| **Doc Generator** | 文档生成 | API 文档、变更日志、README 更新建议 |
| **Coordinator** | 协调与综合 | 冲突解决、优先级排序、最终报告 |

## 🚀 快速开始

```bash
# 克隆项目
git clone https://github.com/yourusername/agent-code-sentinel.git
cd agent-code-sentinel

# 安装依赖
pip install -r requirements.txt

# 配置 API Key
cp .env.example .env
# 编辑 .env 填入你的 API Key

# 分析一个项目
python -m sentinel analyze /path/to/your/project

# 分析单个文件
python -m sentinel analyze --file main.py

# 分析 GitHub PR
python -m sentinel pr https://github.com/owner/repo/pull/123
```

## 📊 输出示例

```
🛡️ Agent Code Sentinel Report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📁 Project: my-web-app
📅 Analyzed: 2026-04-30 08:30 UTC+8
⏱️ Duration: 12.3s

🔴 CRITICAL (2)
  ├── [SEC-001] SQL Injection in user_query.py:42
  │   Raw string interpolation in SQL query. Use parameterized queries.
  └── [SEC-002] Hardcoded API Key in config.py:15
      Move to environment variables or secrets manager.

🟡 WARNING (5)
  ├── [PERF-001] N+1 query detected in fetch_users():88
  │   Consider using eager loading or batch query.
  ├── [QUAL-001] Function process_data() complexity: 23 (max: 10)
  │   Break into smaller functions.
  └── ... (3 more)

ℹ️ INFO (8)
  ├── [DOC-001] Missing docstring for class UserService
  ├── [QUAL-002] Duplicate code block in utils.py:120-145 ≈ helpers.py:30-55
  └── ... (6 more)

📈 Summary
  Security Score:   65/100  🔴
  Quality Score:    78/100  🟡
  Performance Score: 85/100  🟢
  Documentation:    45/100  🔴
  Overall:          68/100  🟡
```

## 🛠️ 技术栈

- **Python 3.10+** — 核心语言
- **AST 分析** — Python/JavaScript 语法树解析
- **正则模式匹配** — 安全漏洞特征检测
- **异步并发** — 多 Agent 并行执行
- **Jinja2** — 报告模板渲染
- **Rich** — 终端美化输出

## 📁 项目结构

```
agent-code-sentinel/
├── sentinel/
│   ├── __init__.py
│   ├── __main__.py          # CLI 入口
│   ├── coordinator.py       # 协调 Agent
│   ├── agents/
│   │   ├── base.py          # Agent 基类
│   │   ├── security.py      # 安全分析 Agent
│   │   ├── quality.py       # 代码质量 Agent
│   │   ├── performance.py   # 性能分析 Agent
│   │   └── docgen.py        # 文档生成 Agent
│   ├── analyzers/
│   │   ├── python_ast.py    # Python AST 分析
│   │   ├── js_parser.py     # JavaScript 分析
│   │   └── pattern_db.py    # 漏洞模式库
│   ├── report/
│   │   ├── generator.py     # 报告生成
│   │   ├── templates/       # 报告模板
│   │   └── formatters.py    # 输出格式化
│   └── config.py            # 配置管理
├── tests/
├── examples/
├── requirements.txt
├── setup.py
└── README.md
```

## 🤝 Contributing

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## 📄 License

MIT License — 详见 [LICENSE](LICENSE)
