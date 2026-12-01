---
title: "What's Left to Build in Coding Agents?"
date: 2026-03-22T10:00:00+08:00
draft: false
description: "With Claude Code and Codex around, what's left for a personal coding agent? I look at orchestration, memory, scheduled tasks, and self-reflection."
translation_model: "gemini-4-neon-medium"
---

In March 2026, AI agents can run for hours on end producing solid code, yet still make blatantly dumb decisions on small design details. Claude code, Codex, and Opencode have basically taken over the market, though personal, homegrown coding agents keep popping up too.

I've been building my own coding agent as well, so I wanted to think through what's still worth exploring in this space right now.

## Task Orchestration

The big three (Claude code, Codex, and Opencode) all support multi-agent orchestration.

We can use workflow plugins like `superpowers` and `compound-engineering-plugin/` to run through a brainstorm -> plan -> execute -> review pipeline, with multiple agents stepping into different team roles along the way.

Multi-agent setups already help in plenty of scenarios. Having each agent own a specific domain makes better use of context and cuts down overall runtime. Still, this kind of orchestration is mostly linear, which is pretty far from what I have in mind.

The orchestration I imagine looks much more like how real software development works, breaking tasks down along two dimensions:
1. How to split a feature across domains
2. Letting the agent responsible for each domain break its own work down further

Each domain's tasks can run in parallel on separate branches or worktrees and be submitted independently, with an overarching reviewer and verifier doing the final check before merging into the main branch. The domain agents stay alive throughout the whole process so they're ready for rework whenever needed.

This setup gets the most out of context, and running things in parallel saves a lot of time.

## Memory

ChatGPT has had memory for a long time. I once bounced an indie game idea off it, and it remembered. For more than a year after that, every time I asked a programming question, it used game dev examples - which just made me feel guilty about abandoning the idea. In the end, I had to wipe the memory to make it stop.

The way I see it, a memory system serves two purposes.

The first is context memory, which fills in background context. For example, ChatGPT can remember what I'm working on so I don't have to repeat myself. I also use a global `AGENTS.md` to record how to log into my remote machines and what each one is for, so ChatGPT can keep that context automatically. I'm focused on the role memory plays rather than how it's implemented (implementations are always changing), so in my book, `AGENTS.md` counts as memory too.

The second is behavioral memory: remembering how I act and using past behavior to help make decisions. Recently, Codex added an agent-based approval reviewer that auto-approves low-risk actions. That's getting close to the kind of decision support I want, except right now each approval review seems to run in an isolated context without tapping into a memory system.

A memory system needs to record, update, and decay memories automatically. We can approximate this today by adding some instructions to a global `AGENTS.md` and updating it periodically, though it still often takes a manual prompt to trigger. A better memory system would let us customize how memories are managed and update them much more proactively.

## Scheduled Tasks

The latest `claude code` supports scheduled tasks, though I don't have access to it anymore.

I often use a mix of agents and scheduled jobs to manage my servers.

An OS cron job checks application logs on the server every day and generates a report.
An AI agent then analyzes the report to judge whether the app looks healthy. If it spots anything unexpected on the server, it summarizes the issue into a bug report, which a coding agent picks up and fixes. After the fix, the AI agent reviews whether our scheduled script itself needs tweaking to watch more things next time.

Collect logs -> agent summarizes -> check for anomalies -> file bug report -> improve the script for next time

I end up prompting AI on a regular schedule with pretty much the same prompts every time. Built-in scheduling in an agent would automate a lot of this.

## Self-Reflection

Both the memory and scheduled tasks sections already touch on self-reflection. When we tell a coding agent to refine the code again, double-check for bugs, or tighten up the workflow, it usually comes back with genuinely useful suggestions.

Improving a coding agent is real metaprogramming - every tweak carries over directly to all our projects and future workflows.

Self-reflection should be built right into the workflow instead of something we have to trigger by hand over and over.

## Omakase

Maybe in the distant future, new features in Claude code and Codex will flatten out every difference between coding agents. Until models get close to perfect, though, there's still plenty of room for personal agents to differentiate themselves across the areas I've covered here, and plenty of others too.

> Omakase means leaving the menu entirely up to the chef - even with a fairly small set of Japanese dishes, there's still plenty of room to stand out.
