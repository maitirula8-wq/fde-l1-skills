# FDE L1 实操三件套（3 个 Skill + 4 行模拟练习）

这是一套用于 **飞书生态 FDE L1 评测数据集** 实操的工具包，包含从手头资料找题、倒推写题面、对着实际产物逐条验收的 **3 个独立 Skill**，以及一份纯模拟的 **4 行设备借用交接练习**，拿走就能直接跑通一遍全流程。

- 仓库地址：`https://github.com/maitirula8-wq/fde-l1-skills`
- 一键下载压缩包：`https://github.com/maitirula8-wq/fde-l1-skills/archive/refs/heads/main.zip`

## 目录结构

```text
fde-l1-skills/
├── l1-find-scenarios/          # Skill 1：从本地指定目录盘点材料、找候选题
│   ├── SKILL.md
│   └── scripts/inventory.py    # 仅使用 Python 3 标准库，只读指定目录文件元数据
├── l1-build-scenario/          # Skill 2：把选定场景写成题面、最小脱敏附件和本地验收基线
│   └── SKILL.md
├── l1-scenario-review/         # Skill 3：回读实际产物与原件，复算数字并逐条出验收表
│   └── SKILL.md
└── 练习场景/                    # 纯模拟教学数据（不含任何真实业务或隐私信息）
    ├── 任务起点.md
    ├── 借用交接规则.md
    └── 归还观察.csv
```

## 最快安装方式（3 种任选）

### 方式一：直接给你的 AI Agent 发一句话（最省事，推荐）

打开 Codex、Claude Code、Cursor、Antigravity 或任意支持本地工具的 AI Agent，直接发送下面这句话：

```text
帮我从 https://github.com/maitirula8-wq/fde-l1-skills 安装里面的 3 个 Skill（l1-find-scenarios、l1-build-scenario、l1-scenario-review），并把里面的「练习场景」文件夹也下载到本地，装好后用练习场景带我走一遍。
```

### 方式二：终端一行命令安装（自动识别全部 3 个 Skill）

```bash
npx skills add maitirula8-wq/fde-l1-skills
```

装好后按顺序调用：

1. **找题**：输入 `$l1-find-scenarios`，让它先盘点「练习场景」目录，按真实决策、可用原件、异常样本、是否可验收给出推荐。
2. **出题**：输入 `$l1-build-scenario`，用练习资料生成正式题面和本地验收基线（题面与基线分开保存，不要把答案喂进试跑对话）。
3. **验收**：输入 `$l1-scenario-review`，按 `练习场景/借用交接规则.md` 回读实际生成的产物，独立复算后逐项出验收表。

### 方式三：浏览器直接下载 ZIP（手动使用）

点击下载压缩包：`https://github.com/maitirula8-wq/fde-l1-skills/archive/refs/heads/main.zip`

解压后，支持本地 Skill 的工具可将三个技能文件夹复制到项目的 `.agents/skills/` 目录；其他本地 AI 助手直接把对应文件夹里的 `SKILL.md` 和你合规准备好的脱敏资料一起喂给它即可。

## 使用自己工作资料时的注意事项

1. 仅在明确获准使用的本地子目录内运行，真实业务数据务必先做好脱敏，不要外传公司机密或客户隐私。
2. 参加具体官方活动时，实跑门槛、命名格式、打包结构和截止时间请以当期官方群公告和表格要求为准。
3. 本仓库内的 `练习场景/` 全部为教学模拟数据，不涉及真实账号、外网传输或平台提交。
