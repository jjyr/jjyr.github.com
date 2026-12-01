---
title: "Why Does Coding with Agents Leave Me So Exhausted?"
date: 2026-10-23T23:12:36+08:00
lastmod: 2026-11-08T15:11:31+08:00
draft: false
description: "Why does coding with agents leave me drained? I look at workflow friction, building Pot, and why I archived it to focus on passing human context."
translation_model: "gemini-4-neon-medium"
---

> **Update (2026-11-08)**: My thinking on Pot and assistant-style AI has changed, and Pot is now archived. See the postscript at the end for details.

Why does coding with agents leave me so exhausted?

I see people complaining about this all the time, and it matches my own experience. I'll spend an entire afternoon working with a coding agent, end up completely drained, and have surprisingly little to show for it.

In this post, I'll share my thoughts on why this happens, along with [Pot](https://pot.jjylab.com/), an open-source AI assistant I built while exploring the problem.

*Let me start with the bluntest, most direct explanation of why.*

### Constantly repeating the same small workflow habits

For example, I ask the AI to work in a separate worktree and branch, sync the main branch with upstream before starting, and open a PR after running tests.

Codex can remember this and follow the workflow by default next time. Still, when switching sessions or after context compaction, there's always a chance it forgets. Codex now builds creating a new worktree right into its session startup flow, which solves that specific piece, but I still have to spell out the rest of the details in every new session.

A human could handle these little things in a few seconds, but repeating them over and over drains my energy and quickly gets frustrating.

Gradually writing down explicit instructions for specific scenarios in AGENTS.md helps with this. For projects that aren't mine, though, where I can't just edit AGENTS.md, I haven't found a great solution yet.

### Misaligned requirements

Everyone interprets requirements a little differently, shaped by their own taste, knowledge, and whatever they've been thinking about lately. A few years ago, there was a running joke about bosses and designers talking past each other, with the boss hovering over the designer's shoulder saying, "Move that button two pixels to the left."
Looking at it now, isn't that basically what directing an AI feels like? In the end, we still have to align with the AI on the details.

My way of dealing with this is to align only at the conceptual level beforehand and cut down on aligning every tiny detail.

For instance, when building the agent connection system and context layer, I just pointed the agent to Codex alongside my own requirements and had it generate an ASCII architecture diagram. Then we aligned on the diagram.

For UI work, it's even easier: I can just tell the agent to reference a specific app's interface (no moral lecturing here - AI is already trained on mountains of uncopyrighted data anyway, and if the goal is to build something around an original idea, I don't think there's any need to feel guilty about it).

### Not getting the code I actually want

The best way to deal with this is to stop obsessing over code details.

When building Pot, I'd first align on an architecture diagram, then let the AI write the code and automatically open a PR with an ASCII diagram of the actual implementation and UI screenshots. That way, I could tell from the PR description alone whether the high-level direction was right and whether the UI looked the way I wanted. If the architecture looked fine, I'd just merge it and only skim the code occasionally. If something looked off in the details, I'd ask the AI to explain and fix it.

![An AI-opened PR with an architecture diagram and before/after UI screenshots](/images/ai-pr-changes.png)

This works great for personal projects. For company codebases where code quality really matters, there's no great shortcut - a human still has to review the code.

As for how to improve the code quality later? Just wait for a newer model to drop and have it refactor everything.

### Pot AI Assistant

> This section reflects my thinking when I first wrote the post. I've since dropped this direction; see the postscript at the end.

I boiled my approach to these problems down to two core ideas:

1. Keep human involvement at a high level. Stay hands-off whenever possible, stop micromanaging every detail (the more details I control, the slower everything gets), and focus only on the outcomes.
2. Let agents gradually learn to handle things according to my preferences. The more an agent can take off my plate, the more productive I become.

In theory, any agent or harness could solve these problems, but I wanted to build an AI assistant from my own perspective. Pot was designed around those two principles.

At the time, I thought assistant-style AI was the right fit. Chat is asynchronous, which makes it easy to stay out of the way when no human input is needed.
Assistants also run in persistent conversations by nature, so instructions and habits accumulate naturally, and a memory system can easily pull user preferences out of the chat history.

The assistant format also fits automation well. Going back to the OpenClaw era, the classic use case was scheduling an assistant to pull together the latest news.
Pot was built with this kind of workflow front and center. For example:

We could spin up an ops assistant for a project and have it check production logs every day for anomalies, automatically file issues, and kick off multiple tasks to investigate, fix them, and open PRs. Then a separate dev assistant could review the PRs, auto-merge them, and deploy the updates. Pot wired together assistant-to-assistant messaging, scheduled jobs, and external Github notifications, so each assistant could decide what to do based on its instructions.

Notice that we're using several different assistants here. Each one maintains its own long-running conversation, so instructions and habits settle into its session memory. Because each assistant only owns a single domain, its context stays focused and useful instead of filling up with unrelated noise.

![Multiple assistants in Pot delegating requests to background tasks](/images/ai-tasks.png)

The spark for Pot came from ChatGPT Dot. Dot made me realize current models can power much more capable AI assistants than what we had in the OpenClaw days. Maybe we're heading back to that era of raising our own assistants.

To avoid burning out, we can train an AI assistant to crack the whip for us.

![AI Assistant](/images/ai-assistant.png)

### Postscript (2026-11-08)

After writing this post, I forced myself to actually build with assistant-style agents, and my mind completely changed. Here are two tweets I posted about it:

> I forced myself to develop with assistant-style agents for two weeks (Dot and Pot, the one I built). It didn't come close to what I had imagined. In my head, I'd just hand a job to the assistant agent and it would steer the task agents to get it done. In practice, I still had to prompt it line by line on how to handle specific tasks. Add the communication overhead between agents on top of that, and everything actually got slower.

> The whole reason I wanted an assistant was so it could learn my habits and pass my preferences down to task agents to reduce my involvement. Thinking about it now, though, that's literally what an agent's memory system already does. Codex and Claude already extract memories and learn preferences from sessions, without all the extra messaging overhead.

[Tweet](https://x.com/jjybtw/status/2118369379855556943)

I think I was looking in the wrong direction. I used to believe that once I gave an assistant enough context about my preferences, it could manage task agents on my behalf. In practice, I just ended up confirming every task's details with the assistant one by one. That was actually worse than using Claude or Codex directly and letting their memory systems do the summarizing - Claude's memory system already distills user preferences from each session and saves them into memory anyway.

So the real problem worth solving is how to pass human context -> agent context more smoothly, not whether the interface is an assistant or a CLI. I've archived Pot and am heading in a new direction.
