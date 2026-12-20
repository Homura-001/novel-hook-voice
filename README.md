# 翻页｜小说开局与去 AI 味

一个面向中文小说作者的开源 Agent Skill。手头只有一个点子，可以先写出一场让人愿意跟下去的戏；已经有稿子，可以只找读者会卡住的地方，也可以直接精修。

> 值夜班的第三年，林岚第一次退回了一张寻人启事。
>
> “照片不够清楚？”
>
> “照片挺好。您怎么知道他明天穿什么？”

喜欢这样的切口，或者只想写一顿安静的早饭，都可以。见 [五种开局和一个三章案例](references/opening.md) 与 [精修前后对照](references/voice.md)。

## 安装

解压后找到直接包含 `SKILL.md` 的 `novel-hook-voice` 文件夹。整个文件夹复制到下列任意一处，别只复制入口文件：

| 环境 | 安装后应能看到 |
| --- | --- |
| Codex，当前项目 | `.agents/skills/novel-hook-voice/SKILL.md` |
| Codex，当前用户 | `$HOME/.agents/skills/novel-hook-voice/SKILL.md` |
| Claude Code，当前项目 | `.claude/skills/novel-hook-voice/SKILL.md` |

重新打开会话，在 Codex 输入 `$novel-hook-voice`，在 Claude Code 输入 `/novel-hook-voice`。如果使用其他支持 Agent Skills 的客户端，按其说明导入。普通聊天也可以提供 [入口](SKILL.md) 和所需的 `references/` 文件作为上下文。

## 复制一句试试

```text
$novel-hook-voice 写一个县城喜剧的第一场。女儿瞒着父亲辞职，第一天跑网约车，乘客是同样没去上班的父亲。第一人称，800 字左右，只给正文。
```

```text
$novel-hook-voice 按所附梗概设计黄金三章。开局给两个实质不同的选择，选一个往下写分章方案，说明每章兑现了什么。不要改结局。
```

```text
$novel-hook-voice 只读这两章，指出第一次让我失去耐心的地方，引用原句，给最小改法。不要改文件。
```

```text
$novel-hook-voice 给附件去 AI 味。保留叙述者爱挖苦人的劲儿、最后一句和全部线索，重点改旁白替对白做解释的地方。另存新稿。
```

```text
$novel-hook-voice 对照这份朱雀报告和送检原稿，只改标记段。按工具分别记录复检状态；没有新版报告就标待复检。
```

## 工具和边界

创作与编辑不依赖 Python、外部接口或其他技能。两个可选脚本使用 Python 3.9+ 标准库，读取本地 UTF-8 纯文本，不改稿、不联网。Windows 可将 `python` 换成 `py -3`，macOS / Linux 可换成 `python3`。

```sh
python scripts/readback.py "第一章.md" "第二章.md"
python scripts/snapshot.py "定稿.txt" --compare "送检稿.txt"
```

`readback.py` 按每行一个自然段查整段重复、连续相同起句和局部密集套语，结果用于人工判断。`snapshot.py` 比较两份文件：相同返回 0，有差异返回 1，输入有误返回 2。两者都不判断作者身份。

本技能不内置朱雀或其他平台的检测模型，不能保证通过检测。提供真实报告后可以按 [报告与复检](references/reports.md) 对照处理。工具不同、选段不同，结果不作等价比较。

欢迎用自写或获准分享的短例子反馈误判：附上任务要求、原文、实际输出，以及你希望保留的那一笔。请勿在公开反馈中贴未获授权的稿件或带身份信息的报告。

## 授权

技能文本、示例与脚本采用 [MIT License](LICENSE)。许可范围不包含使用者提供的小说原稿、检测报告或第三方服务。
