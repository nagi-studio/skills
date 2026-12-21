# WorkBuddy Code（`codebuddy`）

派活给腾讯 WorkBuddy Code 时读。这里只写它独有的部分：派活步骤照 [../SKILL.md](../SKILL.md)，Windows 的编码、引号和 stdin 写法照 [windows.md](windows.md)。参数 2026-12-20 在 Windows 上用 v2.191.3 试过，换版本先跑 `codebuddy --help` 对一遍。

## 装和登录

- 装：`npm install -g @tencent-ai/codebuddy-code`（Node 18+）。
- 登录：终端跑 `codebuddy`，选 `Log in via Chinese Site`（国内站，走 `copilot.tencent.com`）或 `Log in via International Site`（国际站，走 `www.codebuddy.ai`），在浏览器里授权。
- 登录状态存在 `CodeBuddyExtension/Data/Public/auth/` 里，上一级目录看系统：macOS 是 `~/Library/Application Support/`，Windows 是 `%LOCALAPPDATA%\`，Linux 是 `~/.local/share/`。

## 按活的类型挑参数

| 活的类型 | 参数 | 效果 |
|---|---|---|
| 只读 | `--tools "Read,Grep,Glob,WebFetch,WebSearch"` | Write、Edit、Bash 不加载；管不到 MCP 工具，项目配了 MCP 时放进单独的 worktree |
| 动手，只改文件 | `--permission-mode acceptEdits` | 能 Write、Edit，Bash 被拒 |
| 动手，还要跑命令 | `-y` | 基本全放行，高危操作仍可能询问；只给受信任的任务，放进单独的 worktree |

```bash
codebuddy -p "<任务说明>" <上表的参数> --output-format json </dev/null > "$OUT"
# 接着上次的对话问
codebuddy -p -r "<session_id>" "<追问>" <上表的参数> --output-format json </dev/null > "$OUT"
```

要读工作目录以外的文件，加 `--add-dir <目录>`。

## 取结果

`--output-format json` 返回消息数组，取最后一条 `type == "result"`：正文在 `result`，续接用 `session_id`，`is_error` 要是 false。加了 `--json-schema '<schema>'` 时读 `structured_output`，这时 `result` 是空串。PowerShell 里这样取：

```powershell
$r = Get-Content $out -Raw -Encoding UTF8 | ConvertFrom-Json | Where-Object { $_.type -eq 'result' } | Select-Object -Last 1
```

## 排错

- **`Authentication required`**：没登录或登录过期，重新登录。从另一个 CodeBuddy / WorkBuddy 会话里调它时，先清掉宿主注入的 `CODEBUDDY_*` 环境变量，例如 `CODEBUDDY_CREDENTIALS_IN_MEMORY`、`CODEBUDDY_FORCE_HEADLESS_BUNDLE`。
- **`fetch auth state` / `fetch auth token` 报 TLS 断连、502 或超时**：确认本机能访问所选登录站的域名，再重试。
- **没有 `result` 或为空**：先看 stderr，再看 `~/.codebuddy/logs/<日期>/` 下最新的日志。
