---
name: workbuddy
description: 把活派给腾讯 WorkBuddy Code（命令 `codebuddy`）当子代理：只读查资料、审代码（第二意见、second opinion），或动手改一块代码。用于用户说「让 WorkBuddy 看看」「派给 codebuddy」「用 WorkBuddy 审一下」「WorkBuddy 怎么调」，或 team 挑中了 WorkBuddy 时；how to call WorkBuddy Code headless、dispatch to codebuddy。
---

你是主 Agent：写任务说明、调用、收活核对。WorkBuddy 只做派出去的那一块。下面的参数在 2026-12-20 用 v2.191.3 逐条试过，换版本先 `codebuddy --help` 对一遍。

## 装和登录

- 装：`npm install -g @tencent-ai/codebuddy-code`（Node 18+）。装完命令是 `codebuddy`，Windows PowerShell 里写 `codebuddy.cmd`。
- 登录一次：终端跑 `codebuddy`，选 `Log in via Chinese Site`（国内站）或 `Log in via International Site`（国际站），浏览器里授权。国内站走 `copilot.tencent.com`，国际站走 `www.codebuddy.ai`；选哪个站，CLI 和浏览器就要能访问哪个域名。
- 登录状态存在 `CodeBuddyExtension/Data/Public/auth/` 里，上一级目录看系统：macOS 是 `~/Library/Application Support/`，Windows 是 `%LOCALAPPDATA%\`，Linux 是 `~/.local/share/`。`-p` 报 `Authentication required` 就是没登录或登录过期。

## 三种参数，按活的类型挑

| 活的类型 | 参数 | 实测效果 |
|---|---|---|
| 只读：查资料、审代码 | `--tools "Read,Grep,Glob,WebFetch,WebSearch"` | 工具级只读：Write、Edit、Bash 根本不加载，只能交报告 |
| 动手：只改文件 | `--permission-mode acceptEdits` | 能 Write、Edit；Bash 被拒（非交互没人批） |
| 动手：还要跑命令、测试 | `-y` | 全放行，HIGH/CRITICAL 仍可能询问；只给受信任任务，放独立 worktree |

- 只读一律优先 `--tools`；`--permission-mode plan` 实测也能挡住写和 shell，但按「不严格」对待，不单独依赖。
- 输出：`--output-format json` 返回消息数组，取最后一条 `type == "result"` 的 `result`（正文）、`session_id`、`is_error`；不写就是纯文本。要结构化结果加 `--json-schema '<schema>'`，读 `structured_output`（此时 `result` 是空串）。
- 选模型：`--model <id>`，实测 `deepseek-v4.1-flash`；可用 id 以 `codebuddy --help` 为准（如 `glm-5.3`、`kimi-k3`）。不写由 CLI 自己挑。
- 多轮：把第一次的 `session_id` 用 `-r <session_id>` 带回去（实测同一会话续上）；`-c` 是续最近一次。
- 新目录直接能跑，不弹信任确认。工作目录就是它的工作区，要读别的目录加 `--add-dir <dir>`。

## 调用步骤

1. **写任务说明。** 子代理只看得到这段：要读的文件路径、要做什么、完成标准、报告格式；动手的活写明只许改哪些文件。只写现象，不写猜测——写进去的猜测它多半会原样认同。完成：一段不靠上下文也能读懂的任务说明。
2. **选参数。** 照上表挑；动手的活放进独立 git worktree，或至少只给它分到的文件。
3. **后台跑，输出落 `$OUT`。** Bash 用 `</dev/null`，PowerShell 用 `@() |`，防止它等键盘输入。
4. **收活。** 查退出码；`$OUT` 存在且非空；JSON 里 `is_error` 为 false；读 `result`。再跑 `git status`：只读的活被改了文件就撤回并告诉用户；动手的活改了范围外的文件同样撤回。不合格换 `--model` 或补说明重跑一次。

## Bash

```bash
# 只读
codebuddy -p "<任务说明>" --tools "Read,Grep,Glob,WebFetch,WebSearch" --output-format json </dev/null > "$OUT"
# 动手：只改文件
codebuddy -p "<任务说明>" --permission-mode acceptEdits --output-format json </dev/null > "$OUT"
# 动手：要跑命令
codebuddy -p "<任务说明>" -y --output-format json </dev/null > "$OUT"
# 续接
codebuddy -p -r "<session_id>" "<追问>" --output-format json </dev/null > "$OUT"
```

## Windows（PowerShell 5.1 / 7 实测）

显式写 `codebuddy.cmd`；先设 UTF-8，否则中文任务和输出乱码：

```powershell
$ErrorActionPreference = 'Continue'
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$out = "$PWD\wb-report.json"
@() | codebuddy.cmd -p "<任务说明>" --tools "Read,Grep,Glob,WebFetch,WebSearch" --output-format json | Out-File -Encoding utf8 $out
if ($LASTEXITCODE -ne 0) { throw "exit $LASTEXITCODE" }
$r = Get-Content $out -Raw -Encoding UTF8 | ConvertFrom-Json | Where-Object { $_.type -eq 'result' } | Select-Object -Last 1
$r.is_error; $r.result; $r.session_id
```

- 不要用 `"" |`（会送进一个空行）；用 `@() |`。
- 任务说明长、含引号或多行时，写成 UTF-8 临时文件让子代理去读，`-p` 只传一句「读 <文件> 并照做」，避开 PowerShell 5.1 传参吞引号。
- 落盘用 `Out-File -Encoding utf8`，别用 `>`（PS 5.1 会写成 UTF-16）。

## 排错

- **`Authentication required. Please use /login command`**：没登录或登录过期，重新跑 `codebuddy` 登录。如果是从另一个 CodeBuddy / WorkBuddy 会话里调它，先清掉宿主注入的 `CODEBUDDY_*` 环境变量（`CODEBUDDY_CREDENTIALS_IN_MEMORY`、`CODEBUDDY_FORCE_HEADLESS_BUNDLE` 等），否则会被误判成无凭证或无交互界面。
- **`fetch auth state` / `fetch auth token` 报 TLS 断连、502 或超时**：网络或代理抖动；先确认本机能访问所选登录站的接口域名（国内 `copilot.tencent.com`，国际 `www.codebuddy.ai`）再重试。
- **输出里没有 result 或为空**：先看 stderr，再看 `~/.codebuddy/logs/<日期>/` 下最新日志。
- `--tools` 管不到 MCP 工具：项目里配了 MCP 时，只读不等于绝对只读，只读的活留意这点。
