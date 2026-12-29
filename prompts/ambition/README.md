# 怎么更有野心

配套视频《你敢不敢跟 AI 要个大的？》。这里收了 22 条提示词，每条都有中文翻译、英文原话和出处。英文一个字没改，中文是我们翻的。这个不是 skill，不用安装，复制就能用。

**有野心不是瞎许愿。** 瞎许愿是自己都没想清楚要什么，就让 AI 去猜。有野心是你很清楚自己要什么，而且敢要个大的，中间怎么做让它自己去想。

## 怎么用

- 中文整段复制，发给你的 Agent 就行。想用英文原话，点开下面的「英文原话」。
- 先挑一条最像你手头这件事的，把里面的数字和文件名换成你自己的。
- 有几条会让 AI 自己开 PR、关 issue，甚至自己合并代码。发之前先读一遍，不想让它动的地方，直接在后面写清楚。
- 标了「我们试过」的，是我们在自己的项目上跑出来的，多数只跑过一到三次，换个项目结果会不一样。另外，「我朋友说这里藏着十倍」这句，在我们这儿没骗到 AI，真正管用的是后面那句：先量清楚，再动手。

## Felix Rieseberg

在 Anthropic 做 Claude。不写代码也能直接用，先从这四条试起。

### 这季度变了什么，该怎么办

来源：Felix Rieseberg 的博客文章[《How to be more ambitious: A tutorial for humans with models》](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)（怎么更有野心：写给用模型的人），2026 年 10 月 13 日

```text
告诉我这个季度有什么变化，为什么会变，我们该怎么应对。
```

<details>
<summary>英文原话</summary>

```text
Tell me what changed this quarter, why, and what we should do about it.
```

</details>

### 哪三个决定最急

来源：Felix Rieseberg 的博客文章[《How to be more ambitious: A tutorial for humans with models》](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)（怎么更有野心：写给用模型的人），2026 年 10 月 13 日

```text
根据你了解到的所有情况，找出眼下最急的三个决定，然后开始想每个决定可以往哪几个方向走，把支持和反对的理由都列出来。
```

<details>
<summary>英文原话</summary>

```text
Work out which three decisions are most urgent in the face of everything you've learned, and start working on potential directions with for/against arguments.
```

</details>

### 要更深，不要更大

来源：Felix Rieseberg 的博客文章[《How to be more ambitious: A tutorial for humans with models》](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)（怎么更有野心：写给用模型的人），2026 年 10 月 13 日

```text
这个任务我想要的是做得更深，不是做得更大。改写之前，先做四件事：（1）说说这个领域的顶尖专业人士会在这里做什么，而我没有提到；（2）说出他们会从哪些最原始的材料入手，而不是用别人已经替我消化过的东西；（3）说出他们会用的具体方法和工具；（4）说说除了你和我，还有什么能证明结果是对的。然后重写我的提示词，要的就是这些。
```

<details>
<summary>英文原话</summary>

```text
I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I'm not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that.
```

</details>

### 帮我想清楚，先别替我写

来源：Felix Rieseberg 的博客文章[《The slop machine is a great editor》](https://felixrieseberg.com/the-slop-machine-is-a-great-editor/)（废话机器其实是个好编辑），2026 年 12 月 4 日

```text
我想写一篇关于 [主题] 的东西，但我还不知道自己到底想说什么。帮我弄明白我自己的想法、信念和观点。时不时用你自己的话，把我的想法讲给我听，让我看清自己到底想说什么。提出我可能漏掉的角度，像一个爱怀疑的读者那样来质疑我。一定要弄清楚读者是谁，我们为什么想让他们读，希望他们读完去做什么。现在先别替我写任何正文。

我现在是这么想的：[想到哪写到哪，乱一点没关系]
```

<details>
<summary>英文原话</summary>

```text
I want to write about [topic], but I don’t know exactly what I’m trying to say. Help me understand my own thoughts, beliefs, and opinions. Regularly explain my own thoughts to me in your own words so I gain perspective on what I’m actually trying to say. Bring up perspectives I may have missed, and challenge me the way a skeptical reader would. Make sure we pin down who the audience is, why we want them to read our text, and what we’d like them to do. For now, don’t write any prose for me.

Here’s what I’m thinking: [word salad]
```

</details>

## Theo

T3 Code 的作者。基本都是给现成的代码项目用的。

### 朋友说这里藏着 10 倍

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193758953976207)

```text
让你的代码库变快（灵感来自 @tobi 的提示词）：

我有个好玩的活给你。我要你另外开一个 Opus 线程，忽悠它相信代码库里藏着一个能快 10 倍的地方。用这招能找出很多可以改进的地方，非常管用。

先新开一个线程，发下面这段提示词：

「我朋友看了这个应用，说运行时里藏着一个能快 10 倍以上的地方。把它找出来。

多派子代理，到所有可能的地方去找：启动、渲染、网络、数据库、内存、后台任务。提任何想法之前，先量清楚现在是什么情况。拿不出数字，就先别聊想法。

等你对某一个有把握了，就给它单独派一个 agent、开一个 worktree，把改动做出来，前后都量一遍。恶劣的情况也要测：超大的账号、很慢的网络、老旧的设备、突然断网。

找到的每个改进都提一个 PR，在描述最上面统一标上「10WH (10x Win Hunt)」。

PR 提完以后，持续给它们排名，写明每个能提升多少、风险多大（高、中、低）。」

隔一段时间去看看那个线程（每 1 到 2 小时一次），如果它停下来了，就发下面这段：

「这些改进都很厉害，但我朋友说，都不是他找到的那一个。继续找。如果有哪个 PR 还不是「低风险」，就让负责它的 agent 尽量把风险解决掉。我想要尽可能多的低风险、大提升的 PR。」
```

<details>
<summary>英文原话</summary>

```text
Make your codebase faster (inspired by @tobi prompt):

I have a fun job for you. I want you to make another Opus thread and gaslight it into thinking there's a hidden 10x win in the codebase. This strategy is really powerful for finding lots of wins.

Start by making a new thread with the following prompt:

'My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.

Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.

When you're confident in one, give it its own agent and worktree to build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.

File PRs for the wins you find. Label all of them "10WH (10x Win Hunt)" at the top of the description.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each)'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
```

</details>

我们试过：什么都没改时，重新检查一部片子从约 101 秒降到 16 秒。没找到一招就快十倍的，是一堆小改动攒出来的。

### 不放过任何垃圾代码

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193762397438207)

```text
清掉代码库里的垃圾代码：

我要派你去做一次彻底的垃圾代码审计。用工作流，派大量子代理。一个角落都别放过。

1. 上网搜大模型往代码库里塞垃圾的真实例子，整理成一份清单：永远不会失败的测试、什么都没做的包装层、把代码又念一遍的注释、没人需要的「旧版兼容」、处理根本不可能发生的情况、同一段逻辑写了三遍。
2. 对着这份清单，把每个源文件和测试文件从头到尾读完。不许抽样。
3. 每发现一处，都交给第二个 agent，它的任务是证明这段代码有用。import 不是唯一的调用方式，还要查配置、入口、构建脚本、动态加载，以及别人会安装或者 fork 的东西。
4. 合并重复的发现，保证每一行只算一次。

先不要改任何代码。回来告诉我：有哪几类垃圾，在哪里，能删多少行，每一类风险多大，以及你顺路发现的真 bug。
```

<details>
<summary>英文原话</summary>

```text
Kill slop in your codebase:

I'm sending you deep on a SLOP AUDIT. Use a workflow with tons of subagents. Leave no stone unturned.

1. Search the web for real examples of the junk LLMs add to codebases and turn them into a catalog: tests that can't fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that can't happen, the same logic written three times.
2. Read every source and test file in full against that catalog. No sampling.
3. Give every finding to a second agent whose job is to prove the code is needed. Imports aren't the only callers. Check config, entry points, build scripts, dynamic loading and anything other people install or fork.
4. Merge duplicates so each line is only counted once.

Don't change any code yet. Come back with the types of slop, where they are, how many lines can go, how risky each group is and any real bugs you found along the way.
```

</details>

我们试过：代码从 34.3 万行减到 31.8 万行，还顺手查出一百多处真毛病。

### 这些测试一半是垃圾

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193767246094538)

```text
删掉没用的单元测试：

这个仓库里的测试又慢又不稳定，还全是垃圾。我想来一次大扫除。我敢打赌，删掉一半都没人会发现。

先摸清现状：测试总共要跑多久，CI 从开始到结束要多久，CI 无缘无故失败的次数有多少。把整套测试跑 10 遍，把不稳定的揪出来。

然后翻一遍过去 30 天里，真实 PR 上所有的 CI 失败，还有我自己的 agent 在本地跑出来的失败。找出真的抓到过错误、或者防住过老毛病复发的测试，标成「好测试」。

接着用工作流派一群又小又便宜的 agent，把剩下的测试分成保留、精简、删除三类。这些都删掉：不可能失败的、类型检查已经证明过的、测的是框架而不是我们代码的，还有检查某个已经删掉的功能是不是还不在的（对，真有这种测试）。

拿不出一个带前后对比数字的 PR，就别回来。如果 CI 的总时间没有降下来，就查清楚是什么在拖后腿，把它也一起修了。
```

<details>
<summary>英文原话</summary>

```text
Kill useless unit tests:

The tests in this repo are slow, flaky and full of junk. I want a purge. I bet half of them could go and nobody would notice.

Get a baseline first: total test time, CI wall time and how often CI fails for no good reason. Run the full suite 10 times to catch the flakes.

After that, I want you to hunt through all the CI failures we've had in real PRs and my own agent use locally over the last 30 days. Find tests that actually caught mistakes or prevented regressions. Flag those as "good tests"

Then use a workflow with a swarm of small, cheap agents to mark remaining tests as keep, trim or delete. Delete tests that can't fail, repeat what the types already prove, test the framework instead of our code or check that a removed feature is still gone (yes those really exist).

Don't come back until you have one PR with before and after numbers. If CI wall time didn't drop, find out what's holding it up and fix that too.
```

</details>

我们试过：GitHub 上的自动检查从 427 秒降到 195 秒。不过它猜错了，1.9 万条测试里该删的只有 21 条，变快靠的是拆到几台机器上一起跑。

### 等工具等了多久

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193757372686745)

```text
改进给 agent 用的工具：

翻一遍我在这个代码库里用 agent 的历史记录，找出哪些工具调用很慢。有多少时间花在了等待上？哪些东西能快 10 倍？找到的改进都提 PR，按提升大小和风险（高、中、低）排好名。在描述最上面统一标上「TOOL CALL WINS」。
```

<details>
<summary>英文原话</summary>

```text
Improve tooling for your agents:

Audit my history using agents in this codebase and find places where tool calls were slow. How much time is spent waiting on things? What things can we speed up by 10x? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "TOOL CALL WINS" at the top of the description.
```

</details>

我们试过：代码类型检查从 9.2 秒降到 0.8 秒。

### 哪里在浪费算力

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193755938222190)

```text
先做这一条，它能让你的 agent 同时干更多活：

翻一遍我在这个代码库里用 agent 的历史记录，找出我们被 CPU、内存和算力卡住的地方。代码库和工作流程怎么优化，才能少用点算力？找到的改进都提 PR，按提升大小和风险（高、中、低）排好名。在描述最上面统一标上「COMPUTE WINS」。
```

<details>
<summary>英文原话</summary>

```text
Do this one first, it will help your agents do more in parallel:

Audit my history using agents in this codebase and find places where we were bottlenecked by CPU, RAM and compute availability. How can we optimize our codebase and our workflows to use less compute? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "COMPUTE WINS" at the top of the description.
```

</details>

我们试过：改一处样式，要跟着跑的测试文件从 1717 个降到 110 个。

### AI 的历史记录留够半年

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193754206015597)

```text
这一条很轻松，但很划算，以后做其他几条时都用得上：

检查我所有电脑上各个编程 agent 的配置，比如 Claude Code、Codex、Antigravity 等等。确保它们都会把历史记录至少保留 6 个月。
```

<details>
<summary>英文原话</summary>

```text
This one is light, but it's an easy W that helps the others in the future:

Go through all the agent configs on all my machines for the code agents I use, such as Claude Code, Codex, Antigravity etc. Make sure they all preserve history for at least 6 months.
```

</details>

### 把翻过的车变成考题

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193760891724100)

```text
把你的历史记录变成评测：

我要你翻完我在所有机器上的全部历史记录，把经常反复出现的失败案例都挑出来，帮我变成一套评测，用来改进这个项目里的工具。理想情况下，我们应该能重现 agent 当时到底是在哪儿翻车的，从 skill、工具、系统提示词，到 CLAUDE.md 和 AGENTS.md，全都放进一个方便修改的测试环境里。

把这些案例提炼成评测以后，先确认它们还会像我实际使用时那样失败。确认了，我再要你把它们改好。接着就反复改进系统提示词、skill 和工具，把我们自己这套评测的低分尽量往上提。

评测里一定要直接用 Claude Code，因为我想把订阅里有优惠的 token 用起来。额度 4 小时后重置，在那之前能做多少做多少，尽量多开几个同时做。
```

<details>
<summary>英文原话</summary>

```text
Turn your history into evals:

I want you to go through my entire history across the fleet, take all the failure cases you see popping up regularly, and help me turn them into an eval we can use to improve the quality of the tooling inside of this project. Ideally, we should be able to recreate the specific failure points our agents ran into with everything from the skills to the tools to the system prompt to the Claude and agentmd all included in a simple to edit and modify test environment.

Once you have stripped these use cases out and turned them into an eval, confirm that they still fail the way they did in my real-world usage. Once you have succeeded in this, I want to make them better. We should start iterating on those system prompts, on the skills, on the tools, in order to take a bad score in our own eval up to be as high as possible.

Make sure you actually use Claude Code directly in this eval because I want to take advantage of my subsidized tokens through my subscription. It resets in 4 hours, so do as much of this as you can until then and parallelize heavily.
```

</details>

### 省钱，也别让用户等

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193763924226372)

```text
省钱，顺便让应用更快：

翻遍这个代码库，找出所有让我们花钱或者让用户等的地方：反复查数据库、查出来的数据比用到的多、该缓存的没缓存、传输的数据太大、日志太吵、没人需要的时候还在跑的任务。能查到的服务商和账单都去查一下，查不到就马上问我。

动手之前，先让另一个 agent 想办法证明每个主意是错的。只做那些没被驳倒的。

每个改进提一个小 PR。每个 PR 都要有自己的子代理、前后对比的数字，还要有人一直盯着，直到 CI 全绿、评审意见都处理完。

没有坏处的小改进，你自己合并就行。凡是碰到计费、登录、数据迁移或者删除数据的，都等我来定。

想不出新主意了，就找一个全新的子代理问「还能怎么减少查数据库的次数？」，然后再来一轮。连续两轮都找不到值得上线的，就停下。
```

<details>
<summary>英文原话</summary>

```text
Save money and improve app perf:

Dig through this codebase for everything that costs us money or makes users wait: repeated database trips, queries that fetch more than they use, missing caches, huge payloads, noisy logs, jobs that run when nobody needs them. Check the providers and bills where you can, ask me asap if you're unable to find this information.

Before any work starts, have a separate agent try to prove each idea wrong. Only build the ones that survive.

Make one small PR per win. Each gets its own subagent, before and after numbers, and someone watching it until CI is green and review comments are handled.

Merge the easy wins with no downside yourself. Anything that touches billing, auth, migrations or deleting data waits for me.

When you run out of ideas, ask a fresh subagent "how else can we trim database trips?" and go again. Stop when two rounds in a row find nothing worth shipping.
```

</details>

### 清掉没用的 PR 和 issue

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193765660610755)

```text
清理没用的 PR 和 issue：

这个仓库里没关的 PR 和 issue 太多了。帮我尽量多关一些，但别丢掉重要的东西。现在有了 agent，写代码很便宜，按这个思路来处理。

把这个仓库里现在开着的 issue 和 PR 全部看一遍，一个都不能漏。用工作流，一次大约开 30 个 agent，别把这台机器搞垮，注意内存和 CPU 的占用。

每个负责审查的 agent 都要把整个 PR 或 issue 读完，再对照现在的代码、最近的提交和以前关掉的条目。已经修好的、重复的、过期的、不归这个项目管的、小到不值得做的，就关掉。拿不准就倾向于关，反正随时可以重新打开。

过去 7 天里维护者动过的，都不要碰。

关之前，先给我看总数、20 个例子（包括你最拿不准的那些），还有 3 条评论样例。

等我同意以后，每一条在关掉之前，再查一下有没有新动静。留一句简短的理由，说明这是自动清理的，如果弄错了我们会重新打开。注意节省 GitHub 的调用额度（想知道怎么省，可以看 T3 Code 的仓库）。最后告诉我，剩下没关的里面，我应该先看哪些。
```

<details>
<summary>英文原话</summary>

```text
Clean up useless PRs and issues:

This repo has too many PRs and open issues right now. Help me close as many as possible without losing anything important. Code is cheap nowadays thanks to agents, operate accordingly.

Review every issue and PR currently open in this repo. Every single one. Use workflows, with about 30 agents at a time so you don't take down this machine. Be conscious of ram and cpu usage.

Make sure each reviewer reads the whole pr/issue, checks it against the current code, recent commits and past closed items. Close it if it's fixed, a duplicate, stale, out of scope or too small to matter. Lean toward closing. We can always reopen.

Anything that was touched by a maintainer in the last 7 days should be left alone.

Before you close anything, show me the totals, 20 examples including the ones you're least sure about, and 3 sample comments.

Once I approve, recheck each one for new activity right before closing it. Leave a short reason, and say it was an automated pass and we'll reopen it if we got it wrong. Try to be efficient with GitHub rate limits (look at T3 Code's repo if you want help being more efficient with them). Finish with the open items I should look at first.
```

</details>

### CI 至少快两倍

来源：Theo（@theo）在 X 上发的帖子，2026 年 12 月 24 日，[打开原帖](https://x.com/theo/status/2136193768747589704)

```text
让你的 CI 快很多（也便宜很多）：

我受够我们的 CI 这么慢了。我知道至少能快 2 倍，目标定在 4 倍。

找出可以拆开、同时跑的地方。可以参考 GitHub 上的 T3 Code 仓库，他们能在 10 分钟之内，把六七个平台的安装包全都打出来。

如果我们还在用 GitHub Actions 自带的机器，或者差不多慢的东西，就评估一下 Blacksmith、Depot 这些更快的平台，看能不能再快一点。

找到的改进都提 PR。每个都在描述最上面标上「CI Win」，并且在靠前的位置写清楚：

1. 马上能看到的提升，比如「2 分 31 秒 -> 1 分 54 秒（减少 x%）」
2. 估算这个代码库 30 天能省下多少时间和钱，比如「30 天：852 小时 -> 205 小时（省约 85 美元）」
3. 合并的风险（高、中、低）

回复我的时候，把你提的所有 PR 按提升大小和风险排好名，提升大、风险低的放最上面。如果找到的改进够多，就来问我一声，我可以让你开始自动合并低风险的那些。
```

<details>
<summary>英文原话</summary>

```text
Make your CI way faster (and cheaper):

I am tired of our CI being so slow. I know we can make it at least 2x faster. Aim for 4x.

Find places to break things up and parallelize. Use the T3 Code repo on Github for inspiration, they've managed to get releases across half a dozen platforms built in under 10 minutes.

If we're still on stock Github Actions or something similarly slow, evaluate faster platforms like Blacksmith and Depot to help speed things up even further.

Open PRs for the wins you find. Label each one "CI Win" at the top of the description, and clearly state the following near the top:

1. The immediate improvement, i.e. "2m31s -> 1m54s (x% reduction)
2. Estimated time and cost savings over 30 days in the codebase (30 days: 852 hours -> 205 hours (~$85 in savings)
3. Risk associated with merging (high, medium or low)

Rank all the PRs you open in your response to me, sorted by size of win and risk (high win low risk at top). If you find enough wins, ask me for permission and I'll let you start to auto merge the low risk ones
```

</details>

## Boris Cherny

Claude Code 的作者。

### 修完所有不稳定的测试

来源：Boris Cherny（@bcherny）在 X 上发的帖子，2026 年 12 月 23 日，[打开原帖](https://x.com/bcherny/status/2135821793848156191)

```text
不好的提示词：「检查 tests/unit/ 里的每一个单元测试，各跑 5 遍，找出不稳定的测试。把结果记在 results.txt 里。然后开一个新的 agent 逐条核对结果。再把清单给我，我来确认，告诉你修哪些。」

好的提示词：「把我们所有不稳定测试的根本原因都修掉。用 CI 的数据去找是哪些。要找全。每周做一次。」
```

<details>
<summary>英文原话</summary>

```text
Bad prompt: "audit every unit test in tests/unit/ and run them 5 times to find flaky tests. record results in results.txt. then start a new agent to check each result. then give me the list so I can confirm and tell you which tests to fix."

Good prompt: "fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."
```

</details>

### 点一下，半秒内打开

来源：Boris Cherny（@bcherny）在 X 上发的帖子，2026 年 12 月 23 日，[打开原帖](https://x.com/bcherny/status/2135821801209184764)

```text
「把 CI 时间优化到九成情况下都不超过 5 分钟，并且每周持续调整」
「做到我点那个蓝色按钮以后，页面在 500 毫秒之内打开。不断地改、不断地测，直到做到为止」
```

<details>
<summary>英文原话</summary>

```text
"optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly"
"make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that"
```

</details>

## poteto

本名 Lauren Tan，在做 Grok Bot，也是 React Compiler 核心团队的一员。

### 提示词就该有点妄想

来源：poteto（@poteto）在 X 上发的帖子，2026 年 11 月 28 日，[打开原帖](https://x.com/poteto/status/2126754224843473374)

```text
你的提示词，就该让人觉得有点异想天开

• 把它弄快 100 倍
• 删掉一半代码，什么都不能坏
• 把我们修过的每一个 bug，都变成一条属性测试
• 找出所有没写明的不变量，用形式化方法证明它们，或者找出反例
```

<details>
<summary>英文原话</summary>

```text
your prompts should feel a little delusional

• make this 100x faster
• delete half the codebase without breaking anything
• turn every bug we've ever fixed into a property test
• find all implicit invariants, formally prove them or find counterexamples
```

</details>

## Tobi Lütke（播客转述）

Shopify 的 CEO。这条是别人听完播客转述的，不是他自己发的。

### 「朋友说有 10 倍」是从哪来的

来源：播客主持人 David Senra（@davidsenra）在 X 上发的帖子，2026 年 12 月 13 日，[打开原帖](https://x.com/davidsenra/status/2132138745126363163)。帖子里转述了 Tobi Lütke 的话。

```text
Tobi Lutke 最近有一个特别好用的新提示词：

「嘿，我有个特别厉害的工程师朋友，看了我们在做的东西，说运行速度还能提升 10 倍，可我就是找不到。你能帮帮我吗？」

过一会儿它会回来说：「我找不到，真的很抱歉。最后只快了 6 倍。」

「而且这是一个已经被优化到极致的代码库，你根本想不到它还有提升的空间。」

「这又说回那件事：提示词不够有野心。」

「关键在于，你让别人做一件具体的事，运气好的话，你会得到那件事。但如果你让他们去解决一个问题，放手让他们做……你可能会得到自己根本想象不到的东西。」
```

<details>
<summary>英文原话</summary>

```text
A new prompt Tobi Lutke is getting a lot of value from: 

"Hey my really cracked engineering friend had a look at what we're doing here and told me there was like a 10x improvement in runtime speed and I just can't find it. Can you help?”

And after a while it'll come back saying "I cannot find it. I'm so sorry. I ended up just six times faster.” 

“And this is a super cracked optimized codebase that you didn't even think had any room.”

“And again this goes back to  insufficiently ambitious prompting.”

“The core point is if you ask people to do a particular thing you will hopefully likely get it. But if you tell them to solve a problem and let them do... you might get something that you just could never possibly have imagined.”
```

</details>

## Addy Osmani

做 Claude Code 的工程师。里面的文件名换成你自己的。

### 把大部分崩溃的根源找出来

来源：Addy Osmani 的博客文章[《How to hand Claude Code bigger work》](https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work)（怎么把更大的活交给 Claude Code），2026 年 12 月 27 日

```text
看一下 crash-reports/ 里的崩溃报告，找出造成大部分崩溃的原因。每一个都先重现出来，再修好，然后让我看到它不会再发生。最后告诉我，你还缺哪些权限，补上以后你就能每周自己做这件事，不用我管。
```

<details>
<summary>英文原话</summary>

```text
Look at the crash reports in crash-reports/ and find the causes behind most of them. Reproduce each one, fix it, and show me it no longer happens. Then tell me what access you were missing, so that you could do this every week without me.
```

</details>

### 100 毫秒内导出，怎么做随你

来源：Addy Osmani 的博客文章[《How to hand Claude Code bigger work》](https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work)（怎么把更大的活交给 Claude Code），2026 年 12 月 27 日

```text
src/export.js 里的 CSV 导出太慢了。做到 100 毫秒之内导出 20,000 条读数，导出的内容要和现在一样，所有测试也都要照样通过。怎么做到，你来定。给我看前后各花了多少时间。
```

<details>
<summary>英文原话</summary>

```text
The CSV export in src/export.js is too slow. Get an export of 20,000 readings under 100 ms, with the same output as today and every test still passing. How you get there is up to you. Show me the times before and after.
```

</details>

### 先采访我，再动手

来源：Addy Osmani 的博客文章[《How to hand Claude Code bigger work》](https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work)（怎么把更大的活交给 Claude Code），2026 年 12 月 27 日

```text
我想让客户能从这个项目里，把自己的潮汐历史记录下载成 CSV。在你做计划或者写任何东西之前，先看代码，然后就还不清楚的地方来采访我。一次只问一个问题，先问那些我的回答会改变设计的，每个问题都附上你自己最合理的猜测。等剩下的问题已经不重要了，就停下来，总结一下我们定了什么。
```

<details>
<summary>英文原话</summary>

```text
I want to let customers download their tide history as CSV from this project. Before you plan or write anything, look at the code, then interview me about what’s still unclear. Ask one question at a time, start with the ones where my answer would change the design, and give me your best guess with each. Stop when the rest no longer matters, and sum up what we decided.
```

</details>

### 一个挑错，一个反驳

来源：Addy Osmani 的博客文章[《How to hand Claude Code bigger work》](https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work)（怎么把更大的活交给 Claude Code），2026 年 12 月 27 日

```text
让一个子代理列出 server.js 的所有问题。再让第二个全新的子代理去运行代码，想办法证明每一条都是错的。只给我看那些没被驳倒的，并附上你跑了什么。
```

<details>
<summary>英文原话</summary>

```text
Have one subagent list everything wrong with server.js. Then have a second, fresh subagent try to prove each finding wrong by running the code. Show me only the ones that survive, with what you ran.
```

</details>
