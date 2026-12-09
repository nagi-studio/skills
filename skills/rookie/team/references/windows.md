# Windows（PowerShell）无头派活注意事项

Windows 下不要照抄 bash 的 `</dev/null` 和 `command -v`。以下按 Windows PowerShell 5.1（系统自带默认）和 PowerShell 7 实测整理。

## 1. 检测工具

- PowerShell 没有 `command -v`，改用 `Get-Command <命令> -ErrorAction SilentlyContinue`。
- 不要直接用 `where`：在 PowerShell 里它是 `Where-Object` 的别名；真要用系统的 `where`，写 `where.exe <命令>`。

## 2. 替代 `</dev/null`（防卡住等 stdin）

PowerShell 不支持 `<` 输入重定向，写 `</dev/null` 会直接报语法错：

- **支持从 stdin 读任务的工具**（如 `codex exec -`）：用 here-string 管道传入，顺带避开引号转义：
  ```powershell
  $ErrorActionPreference = 'Continue'
  $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
  @'
  <任务说明>
  '@ | codex.cmd exec - -m <模型> -s read-only -o "$outFile"
  if ($LASTEXITCODE -ne 0) { throw "exit $LASTEXITCODE" }
  ```
- **不用从 stdin 读任务的命令**：管道接 `@()`，不送任何内容，输入流直接结束，例如 `@() | codex.cmd exec -s read-only -o "$outFile" review --uncommitted`。不要用 `"" |`，它会送进一个空行。

## 3. 执行策略与 `.cmd` 垫片

- npm 全局安装的 CLI（如 `codex`、`claude`、`gemini`）在 Windows 上会同时生成 `.ps1` 和 `.cmd`。
- PowerShell 默认 `Restricted` 执行策略会拦截 `.ps1`，优先显式调用 `<命令>.cmd`（例如 `codex.cmd`）。

## 4. PowerShell 5.1 编码与 `stderr`

- PowerShell 5.1 默认 `$OutputEncoding` 是 US-ASCII，管道传中文会变成 `????`；默认 `[Console]::OutputEncoding` 跟随控制台代码页，中文系统通常是 936，也就是 GBK，直接接 UTF-8 标准输出会乱码。`[Console]::OutputEncoding.CodePage` 能查到当前值。
- 调用前显式设 UTF-8 无 BOM：
  ```powershell
  $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
  [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
  ```
- 优先使用工具自带的输出文件参数（如 `codex.cmd exec -o "$outFile"`），再用 `Get-Content $outFile -Raw -Encoding UTF8` 读回。
- 多数 CLI 会把进度日志打到 `stderr`，先设 `$ErrorActionPreference = 'Continue'`，再显式检查 `$LASTEXITCODE`。

## 5. 给原生 `.exe` 传长任务（引号与反斜杠）

- 给不支持 stdin 的原生 `.exe`（如 `agy -p "<任务>"`）直接传含双引号、多行文本或末尾反斜杠的变量时，PowerShell 5.1 会吞掉引号或拆碎参数。
- 两种稳妥做法：
  1. **最省事**：把任务说明写成临时 UTF-8 文件，`-p` 只传一句短指令，让子代理去读该文件。
  2. **必须直传全文**：用 `.NET ProcessStartInfo` 按 Win32 `CommandLineToArgvW` 规则转义后再启动，不要依赖 PowerShell 5.1 的默认参数拼接。

## 6. Windows 下部分 CLI 行为差异

- **Antigravity (`agy`)**：
  - `--sandbox` 在 Windows 沙箱不可用时可能仅打日志仍返回 `0`；
  - 无头模式下默认拒绝读取工作区外文件，未加 `--add-dir` 时也可能返回 `0` 并输出空内容或 `no output produced`，收活时务必同时核对 `$LASTEXITCODE` 和报告非空。
