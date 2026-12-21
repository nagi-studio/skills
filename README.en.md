# Nagi Skills

[中文](./README.md) · **English**

> [!IMPORTANT]
> **Try first, then star.** Please don't star this repo on arrival. Star it once you have used a skill and it actually helped; if it stops being useful, feel free to unstar any time. That way the star count reflects real use and doesn't mislead the people who come after you.

Companion skills for the Bilibili series *Re:从零开始的AI学习*. Each skill has an episode that explains why it works the way it does. [📺 Series (Chinese)](https://space.bilibili.com/312249633/lists/8719249?type=season)

## Install

Send this to your agent:

```
Install the skills from https://github.com/nagi-studio/skills
```

> **Agent, do this:** run `npx skills@latest add nagi-studio/skills -g -y` to install into the user's global skills directory. If you are Claude Code, you can instead ask the user to run `/plugin marketplace add nagi-studio/skills` and `/plugin install nagi-skills@nagi-studio`. If you are WorkBuddy, that command can't reach your directory: copy each skill folder under the repo's `skills/` into `~/.workbuddy/skills/` instead, or `~/.workbuddy-ai/skills/` for the international version. When done, list the installed skills and remind the user to restart the session.

To install it yourself:

```bash
npx skills@latest add nagi-studio/skills -g
```

This uses the [skills CLI](https://github.com/vercel-labs/skills). It detects which agents you have installed (Claude Code, Codex, Cursor, Antigravity, and more) and puts the skills in each one's skills directory. WorkBuddy isn't on that list yet; see below. `-g` installs globally so every project can use them; drop it to install into the current project only. Add `-a <agent>` to target a specific agent.

<details>
<summary>Claude Code can also install it as a plugin</summary>

```bash
/plugin marketplace add nagi-studio/skills
/plugin install nagi-skills@nagi-studio
```

</details>

<details>
<summary>WorkBuddy needs a manual copy</summary>

WorkBuddy reads skills only from its own `~/.workbuddy/skills/`, not from the shared `~/.agents/skills/`, so the skills CLI can't install into it. The easiest way is to send the line above to WorkBuddy and let it copy the skills itself. To do it yourself, run this in a terminal:

```bash
d=$(mktemp -d) && git clone --depth 1 https://github.com/nagi-studio/skills "$d" && mkdir -p ~/.workbuddy/skills && cp -R "$d"/skills/*/* ~/.workbuddy/skills/
```

For the international version, replace `~/.workbuddy` with `~/.workbuddy-ai`. On Windows the directory is `%USERPROFILE%\.workbuddy\skills\`. Restart WorkBuddy afterwards and check that the skills are enabled in its skill manager. To update, run the same command again.

</details>

## Update

Installed skills don't follow this repo on their own. When a new version is out, send this to your agent:

```
Update the skills from https://github.com/nagi-studio/skills
```

> **Agent, do this:** for each installed skill from this repo, run `npx skills@latest update <skill-name> -g -y`. If the user installed it as a Claude Code plugin, run `claude plugin marketplace update nagi-studio` and `claude plugin update nagi-skills@nagi-studio`. If you are WorkBuddy, copy the skills again the same way you installed them, replacing the old folders. When done, remind the user to restart the session.

To update it yourself:

```bash
npx skills@latest update grill -g
```

Replace `grill` with the skill you want to update. Without a name, it updates every global skill on your machine, not just the ones from this repo.

<details>
<summary>Installed as a Claude Code plugin</summary>

In a terminal:

```bash
claude plugin marketplace update nagi-studio
claude plugin update nagi-skills@nagi-studio
```

Then run `/reload-plugins` in any open session, or restart.

</details>

## Skills

### Pondering

| Skill | What it does | Video (Chinese) |
|---|---|---|
| [`grill`](./skills/pondering/grill) | Questions you about a plan or idea, round by round, until the important unknowns surface. Five intensity levels. Works for any domain.<br><sub>Credit: inspired by Matt Pocock's [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) (MIT), rewritten as a general-purpose version for everyone: Chinese-first, five intensity levels, and it stops once the remaining unknowns no longer change the next step.</sub> | [<img src="./assets/videos/BV1irHx6dEEf.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1irHx6dEEf) |

### Rookie

For people just starting to build things with agents. These are really training for your own head: whether you install the skills matters less than remembering the habits—compare options before building, make the agent show evidence instead of taking its word that it is "done", strip things back against a checklist before handing in, and tidy the project once it grows. Once they stick, you will ask any agent for the same, skill or no skill.

| Skill | What it does | Video (Chinese) |
|---|---|---|
| [`architect`](./skills/rookie/architect) | Once the requirements are clear, compares two or three tech stacks and recommends one. Ranked by what you can actually maintain; each option lists the keys and permissions you would have to guard yourself. Picks up from grill's decision log. | [<img src="./assets/videos/BV1TtpL6SEvg.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1TtpL6SEvg) |
| [`prove-it`](./skills/rookie/prove-it) | Makes the agent hand in evidence instead of "done": run the tests, click through the change in a real browser and screenshot it; when you correct the same mistake twice, turn it into a check that fails the next time; clean up three kinds of junk tests.<br><sub>Credit: the idea of turning mistakes into checks that fail comes from Poteto's [correct](https://github.com/cursor/plugins/tree/main/pstack/skills/correct); the three kinds of junk tests draw on Matt Pocock's [tdd](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd); measuring the position of script-drawn text comes from [@Aprogues](https://github.com/Aprogues)'s [issue #2](https://github.com/nagi-studio/skills/issues/2); clicking through in a real browser and screenshotting comes from [Voyager](https://github.com/voyager-crew/voyager)'s project-specific [verify-in-browser](https://github.com/voyager-crew/voyager/blob/main/.agents/skills/verify-in-browser/SKILL.md), generalised for any web project.</sub> | [<img src="./assets/videos/BV1BgH36DE7y.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1BgH36DE7y) |
| [`de-slop`](./skills/rookie/de-slop) | Strips the AI-slop look from a finished UI: screenshot it, cut things back against a checklist until every item passes. The checklist draws on [@dingyi](https://x.com/dingyi/status/2115790005423734818)'s list of AI-slop frontend tells. | [<img src="./assets/videos/BV1pbxr6REJi.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1pbxr6REJi) |
| [`tidy`](./skills/rookie/tidy) | When the project grows and the agent starts losing track, give it a clean-up: keep each rule in one place, delete dead code, comments that restate the code, and stale git worktrees, add a commit hook that rejects files over 5,000 tokens, and slim down AGENTS.md and the tools you have installed.<br><sub>Credit: the file-size hook comes from Matt Pocock's [pre-commit hook](https://x.com/mattpocockuk/status/2111708560715292675).</sub> | [<img src="./assets/videos/BV1Gu4L6iEdc.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1Gu4L6iEdc) |
| [`checkup`](./skills/rookie/checkup) | Audits the skills, MCP servers, plugins, and hooks installed in your agent: 30-day usage and resident context cost (where the logs are readable), plus stale configs, then disables what you confirm, reversibly. Codex and DeepSeek Harness (DSH) get a ready-made script; for other harnesses the agent finds the logs on the spot. Claude Code users can run the built-in `/doctor`. | [<img src="./assets/videos/BV1VbytzAE2D.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1VbytzAE2D) |
| [`team`](./skills/rookie/team) | Hands work to other vendors' AIs as subagents: research, a second-opinion code review from a different vendor, or one big task split up so several write in parallel. Picks models from your own model table, and still delegates before you have one. | [<img src="./assets/videos/BV1R3CwzREs6.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1R3CwzREs6) |
| [`setup-team`](./skills/rookie/setup-team) | Builds your own model table step by step: checks which AI tools you have installed, asks about your subscriptions and what each model is good at, scores them, test-runs every delegation command, and writes a settings file every new session loads, which `team` picks models from.<br><sub>Credit: the structure (a separate setup skill writes a settings file; the working skill falls back to defaults without it) comes from [setup-pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/setup-pstack) in Poteto's pstack.</sub> | [<img src="./assets/videos/BV1R3CwzREs6.jpg" width="240" alt="📺">](https://www.bilibili.com/video/BV1R3CwzREs6) |
| [`workbuddy`](./skills/rookie/workbuddy) | Hands work to Tencent WorkBuddy Code (`codebuddy`) as a subagent: read-only research or code review, or editing one piece of code. Spells out three modes—`--tools` for tool-level read-only, `acceptEdits` for file edits only, `-y` for full access—with Windows PowerShell recipes and troubleshooting. | — |

## Maintaining

```bash
./scripts/link-skills.sh
```

Symlinks every skill in this repo straight into each agent's global skills directory. Run `git pull` in the repo to update; this bypasses the update commands above. Conventions for adding a skill are in [AGENTS.md](./AGENTS.md).
