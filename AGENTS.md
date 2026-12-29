# Agent 维护约定

这个仓库存放 Nagi Studio 的 agent skills，内容会公开。`prompts/` 放提示词合集，不是 skill：每个合集一个文件夹，只有一份 README.md，在中英文 README 的「提示词」一节登记。

`uv run scripts/check.py` 查所有能机器检查的规矩：目录结构、frontmatter、`agents/openai.yaml`、plugin.json 和中英文 README 的登记、相对链接、500 行上限，以及本地路径、邮箱、token。提交前它必须通过；clone 后跑一次 `git config core.hooksPath .githooks`，提交时就会自动跑。

推荐装 [uv](https://docs.astral.sh/uv/)，哪个系统都一样，它会自己找或下载合适的 Python。不装也行，用 Python 3.10 以上跑 `python3 scripts/check.py`，Windows 上是 `py -3 scripts/check.py`。

脚本查不了的，靠你判断：

- **description** 写什么时候用：每种场景留一个用户会说的原话触发词，中英文都列。模型只靠它决定调不调这个 skill。
- **正文** 用祈使句写给 agent，每一步写清做到什么程度算完成。只在部分情况才用到的长流程拆进 `references/`，主文件写相对链接，说明什么时候去读。
- **只能用户手动调用的 skill**，在 `agents/openai.yaml` 里加 `policy: allow_implicit_invocation: false`。
- **合并前** 在真实任务上试用过，跑一遍 `./scripts/link-skills.sh` 装到本机。
- **隐私**：个人姓名和机构内部信息脚本查不出来，提交前自己看一遍。
