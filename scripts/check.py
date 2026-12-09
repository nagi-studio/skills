#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Checks every skill against the repo's mechanical rules. Run before committing: uv run scripts/check.py, or python3 scripts/check.py"""

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MAX_LINES = 500
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# token 用 re.ASCII：中文属于 \w，不用它的话「密钥是ghp_…」中间没有 \b，会漏掉。
# 邮箱的用户名和域名允许中文，只有结尾的 \b 按 ASCII 算；git@ 登录名在 has_email 里先去掉。
EMAIL = re.compile(r"\b[\w.+-]+@(?:[\w-]+\.)+[A-Za-z]{2,}(?a:\b)")
GIT_LOGIN = re.compile(r"(?<![A-Za-z0-9_.+-])git@")
PRIVATE = [
    (re.compile(r"/Users/[^/\s]+|/home/[^/\s]+|[A-Z]:\\Users\\"), "本地绝对路径"),
    (re.compile(r"\b(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|xox[bp]-[\w-]{10,})", re.ASCII), "token 或 API key"),
]

errors: list[str] = []


def read_utf8(path: Path) -> str:
    # 写明 UTF-8：中文 Windows 默认按 GBK 读，会崩，或者吞掉紧挨中文的 ASCII。
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        sys.exit(f"{path.relative_to(REPO)}：不是 UTF-8，第 {exc.start + 1} 个字节解不开")


def has_email(line: str) -> bool:
    return EMAIL.search(GIT_LOGIN.sub(" ", line)) is not None


def err(path: Path, msg: str) -> None:
    errors.append(f"{path.relative_to(REPO)}: {msg}")


def frontmatter(text: str) -> dict[str, str] | None:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    keys: dict[str, str] = {}
    for line in m.group(1).splitlines():
        k, sep, v = line.partition(":")
        if sep and not line.startswith((" ", "\t")):
            keys[k.strip()] = v.strip()
    return keys


skills = sorted(
    p.parent for p in (REPO / "skills").glob("*/*/SKILL.md") if "deprecated" not in p.parts
)
plugin = json.loads(read_utf8(REPO / ".claude-plugin/plugin.json"))
listed = {s.removeprefix("./") for s in plugin.get("skills", [])}
readmes = {name: read_utf8(REPO / name) for name in ("README.md", "README.en.md")}

for d in skills:
    rel = d.relative_to(REPO).as_posix()
    md = d / "SKILL.md"
    text = read_utf8(md)
    fm = frontmatter(text)
    if fm is None:
        err(md, "缺 frontmatter")
    else:
        if set(fm) != {"name", "description"}:
            err(md, f"frontmatter 只能有 name 和 description，现在是 {sorted(fm)}")
        if fm.get("name") != d.name or not KEBAB.match(d.name):
            err(md, f"name 要和目录名一致且是 kebab-case（目录 {d.name}，name {fm.get('name')}）")
        if not fm.get("description"):
            err(md, "description 是空的")
    if text.count("\n") > MAX_LINES:
        err(md, f"超过 {MAX_LINES} 行，拆到 references/")
    for link in re.findall(r"\]\(([^)#\s]+)\)", text):
        if not re.match(r"[a-z]+:", link) and not (d / link).resolve().exists():
            err(md, f"链接指向不存在的文件：{link}")
    yaml = d / "agents/openai.yaml"
    if not yaml.exists():
        err(d, "缺 agents/openai.yaml")
    else:
        y = read_utf8(yaml)
        for key in ("interface:", "display_name:", "short_description:"):
            if key not in y:
                err(yaml, f"缺 {key.rstrip(':')}")
    if rel not in listed:
        err(d, "没登记进 .claude-plugin/plugin.json 的 skills")
    for name, body in readmes.items():
        if f"](./{rel})" not in body:
            err(d, f"{name} 里没有指向 ./{rel} 的一行")

for s in sorted(listed):
    if not (REPO / s / "SKILL.md").exists():
        errors.append(f".claude-plugin/plugin.json: {s} 不存在")

for f in sorted(REPO.rglob("*")):
    if not f.is_file() or ".git" in f.parts or f.suffix not in {".md", ".yaml", ".yml", ".json", ".sh", ".py"}:
        continue
    if f == Path(__file__).resolve():
        continue
    for n, line in enumerate(read_utf8(f).splitlines(), 1):
        for pat, what in PRIVATE:
            if pat.search(line):
                err(f, f"第 {n} 行像是{what}")
        if has_email(line):
            err(f, f"第 {n} 行像是邮箱")

# 输出编码不是 UTF-8 时（比如 Git 钩子接管道），打不出的字符换成转义，不让报错盖住检查结果。
sys.stdout.reconfigure(errors="backslashreplace")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"ok：{len(skills)} 个 skill")
