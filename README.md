# hell_world

Codex workspace starter.

Run `python src/hello.py` from this directory.

## 红蓝桌面计算器

在项目根目录运行

```powershell
python -m src.calculator.calculator_app
```

需要 Python 3.10+ 和 Tkinter。Windows 的标准 Python 安装通常包含 Tkinter。
点击按钮或用键盘输入数字、`+`、`-`、`*`、`/`、`.`。
按 Enter 计算，Backspace 退格，Escape 清除。
连续运算按输入顺序计算，除零后按 Escape 清除错误。

运行测试

```powershell
python -m unittest discover -s tests -v
```

## GitHub Actions

工作流位于 `.github/workflows/ci.yml`，在 Push、Pull Request 或手动触发时运行。

- 使用 Ruff 检查源码和测试代码，配置见 `pyproject.toml`。
- 在 Windows 和 Ubuntu 上分别运行 Python 3.10、3.12、3.14 测试。Linux 使用 Xvfb 运行 Tk 窗口测试。
- 检查和测试通过后，在 Windows 上用 PyInstaller 构建 `RedBlueCalculator.exe`。
- 在对应 Actions 运行页面的 Artifacts 中下载 `RedBlueCalculator-windows`。

本地运行质量检查和打包可使用

```powershell
python -m pip install ruff==0.11.13 pyinstaller==6.16.0
python -m ruff check src tests
python -m PyInstaller --onefile --windowed --name RedBlueCalculator --paths . src/calculator/calculator_app.py
```

打包建议使用 Windows 和 Python 3.12，与工作流保持一致。可执行文件生成在 `dist/`。

## 项目级 Skills

开发技能保存在 [`.agents/skills/`](.agents/skills/)。每个技能目录包含 `SKILL.md`，也可能包含参考资料、脚本等资源。Codex 从项目目录发现这些技能，随项目一起使用。

### 调用方式

在 Codex 桌面端输入 `@`，搜索并选择技能。在 CLI 或 IDE 扩展中输入 `$` 选择技能，CLI 也可用 `/skills` 查看列表。也可以在提示词中直接写出技能名和任务。技能更新后若未出现，可重启 Codex。

例如，选择 `test-driven-development` 后输入“为 `src/hello.py` 添加测试”。选择 `coding-standards` 后输入“检查 `src/hello.py` 的命名和可读性”。

### 技能列表

下表使用 `SKILL.md` 中的名称。Vercel 的部分技能名称带有 `vercel-` 前缀。

| 来源 | 技能 | 用途 |
| --- | --- | --- |
| Superpowers | `brainstorming` | 在开发新功能前澄清需求和设计方案 |
| Superpowers | `writing-plans` | 将多步骤需求整理为实施计划 |
| Superpowers | `executing-plans` | 在当前会话中执行已有计划 |
| Superpowers | `test-driven-development` | 先写失败测试，再实现并验证行为 |
| Superpowers | `requesting-code-review` | 在完成任务或合并前安排代码审查 |
| Superpowers | `verification-before-completion` | 运行检查并根据结果确认任务状态 |
| 项目 | [`create-pr`](.agents/skills/create-pr/SKILL.md) | 整理需求、代码变更、测试结果和审查指南并创建 PR |
| ECC | `coding-standards` | 检查命名、可读性等编码规范 |
| ECC | `frontend-patterns` | 使用 React、Next.js 前端开发模式 |
| Wshobson | `architecture-patterns` | 设计分层、六边形架构和领域边界 |
| Wshobson | `architecture-decision-records` | 编写和维护架构决策记录 |
| Awesome Copilot | `refactor-plan` | 制定多文件重构计划 |
| Awesome Copilot | `review-and-refactor` | 审查代码并按需重构 |
| Vercel | `vercel-react-best-practices` | 优化 React 和 Next.js 性能 |
| Vercel | `vercel-react-native-skills` | 开发和优化 React Native、Expo 应用 |
| Vercel | `vercel-react-view-transitions` | 实现 React 页面和组件过渡动画 |
| Vercel | `web-design-guidelines` | 检查 Web UI 的设计与可访问性 |

### 开发流程与 Skills

```mermaid
flowchart TD
    K["Kick-off · 明确目标与范围<br/>brainstorming"] --> A["分析需求与现有代码<br/>brainstorming / architecture-patterns（按需）"]
    A --> P["制定实施计划<br/>writing-plans"]
    P --> R["编写失败测试（Red）<br/>test-driven-development"]
    R --> I["最小实现（Green）<br/>test-driven-development / executing-plans"]
    I --> F["重构并保持测试通过<br/>test-driven-development"]
    F --> V["运行项目检查<br/>verification-before-completion"]
    V --> C["启动独立审查 Agent<br/>requesting-code-review"]
    C --> D{"审查通过？"}
    D -->|是| E["交付变更"]
    D -->|否，修复问题| R
    S["全周期遵循编码规范<br/>coding-standards"] -.-> K
    S -.-> A
    S -.-> P
    S -.-> R
    S -.-> I
    S -.-> F
    S -.-> V
    S -.-> C
```

- **架构决策**若涉及重要技术选择，可在分析或计划阶段使用 `architecture-decision-records` 记录原因。
- **独立审查**使用新的审查 Agent，提供需求、变更和检查结果。修复审查发现的问题时补充测试，再运行检查。若当前环境无法启动独立 Agent，需明确告知并安排人工或单独会话审查。
- **前端任务**按需使用 `frontend-patterns`、`vercel-react-best-practices`、`vercel-react-native-skills`、`vercel-react-view-transitions` 和 `web-design-guidelines`。
- **已有代码重构**可先使用 `refactor-plan` 制定计划，再用 `review-and-refactor` 辅助审查与重构。

### 维护

要调整技能说明，编辑对应目录的 `SKILL.md`。项目级技能可随项目版本控制共享。Matt Pocock 插件技能和 Codex 系统技能由各自的安装机制管理，未包含在上述项目目录中。
