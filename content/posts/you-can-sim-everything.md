---
title: "You Can Sim Everything"
date: 2026-11-30T16:57:12+08:00
description: "我在 Fiber 和 Canban 里用 agent 搭建确定性模拟测试，也开始用 Git 历史里修过的 bug，反过来检查这套测试漏掉了什么。"
draft: false
---

## AI 无尽的 review

用上 AI 后，我更享受把它用到 side project 上，因为不用考虑严格的测试和规范，可以纯粹的享受功能倾泻而出的感觉。

但是工作上的软件开发，仍然需要考虑软件工程，保证每个版本的行为和质量，此时的 AI 就没有这么好用了。AI review 可以找出大量的 bug，但也变成了一种煎熬：每次都可以 review 出很多问题，可每次修复后又会 review 出更多的问题。与此同时，AI 写的单元测试却漏洞百出，充斥着错误的假设和无效的测试。

如果我们对代码的细节和程序的状态有更严格的要求，AI 只能写出更多的单元测试去尝试覆盖各种状态，但这些测试的有效性本身难以保证。代码仍然能被 review 出 bug。

考虑 token 的订阅用量持续缩水，我需要一个能稳定测试出 bug 的工具，而非依靠 AI review。

## Deterministic Simulation Tests

DST 是一种依靠确定性模拟来测试的技术。几年前我看到过 TigerBeetle 的文章，介绍他们在用确定性模拟测试（DST）来保证软件的可靠性，但之后就抛到脑后，直到又一次在推特上看到这个词。现在有了 agent，正是实施 DST 的好时机：以前搭一套 DST 太占开发团队的时间，有了 agent，这件事的成本只是一些 token，而且 DST 听起来能解决我的问题。

我对 DST 的理解是，把时钟、I/O、随机数这些外部依赖都放进模拟环境，再故意注入一些故障，然后跑软件中的各种场景。各种场景会在随机注入的多个故障中运行，这样我们可以检测出在各种意料不到的情况组合下，系统是否仍然可以保持 invariant。模拟里的随机故障注入由伪随机数决定，包括什么时候注入什么故障。所以跑出问题时，我们通过 commit ID 和 seed，就可以准确复现。

通过 DST 我们可以不用维护大量的单元测试来覆盖代码，DST 可以随机组合各种故障来执行，而单元测试很难做到这一点。从可维护性上考虑，每次 AI review 出 bug 后，我们可以把其中能泛化的部分做成一个新的故障注入或者随机场景，加入到 DST 中。这样对于每一次的 bug fix，我们引入的不仅仅是一个测试，而是和其他所有故障场景叠加的测试，使用 DST 可以让测试以可维护的方式随着项目一起成长。

## 实际应用

我第一个试的项目是 [Fiber](https://github.com/nervosnetwork/fiber)。Fiber 是一个支付通道网络，节点之间通过 P2P 通信，通过复杂的协议来执行 P2P 交易，还得考虑拜占庭环境下的各种攻击风险。这些可能出现的故障组合在一起，正好是 DST 的拿手好戏。

我让 agent 分析了代码，它建议用 Tokio 的 turmoil 来模拟网络故障，再在我们自己的代码里加几个故障注入接口。大部分模拟代码都放在单独的 crate 里，原有代码则需要加上模拟时用到的一些注入调用。

```rust
#[cfg(all(feature = "simulation", not(target_arch = "wasm32")))]
crate::simulation::before_actor_message(myself.get_id()).await;
```

这个改动和我预计的差不多。这些外部依赖通常比较稳定，平时改得多的还是协议交互和业务逻辑。

接着我让 agent 往 P2P 通信和协议交互里注入故障，比如让对手故意延迟响应、随机离线，或者让节点随机崩溃。

在跑 DST 随机 seed 时，agent 持续遇到了几个模拟 harness（这里的 harness 指的是运行模拟的代码）自身的问题。好在 agent 很快认出问题出在 harness，并直接修复。随后，它报了 6 个 Fiber 自身的状态处理 bug。

6 个 bug 比我想象中少得多。原因是我们注入的故障比较基础，检查的 invariant 也比较少，接下来该注入哪些故障，又该补哪些状态检查？我想，也许可以从历史中学点什么。

> 人类从历史中学到的唯一教训，就是人类没有从历史中学到任何教训。

但我们可以从 Git 历史中学到教训。

于是我让 agent 翻了翻 Fiber 最近的 100 个 commit，挑出修 bug 的那些，按问题类型分了分类。我想知道，以前遇到过的这些 bug，现在这套 DST 能抓到吗？

agent 根据这些历史问题补了几种故障，也调整了注入策略。这一轮跑完，报出来的 bug 到了大概 20 个。

## AI 幻觉与应对

让 agent 继续完善 DST 的时候，我发现有时 AI 幻觉严重，会发生“假模拟”的情况：本来想测一段真实的协议逻辑，结果 agent 把那段真实逻辑也 mock 掉了。有时在 review 出新问题时 AI 可以自行修复这类问题，但是总有一些幻觉造成的错误路径遗留在代码中。

比如下面这段代码，本来我们应该从 P2P 或者网络层去做模拟，这样可以测试我们协议的问题。但是这里直接加入了一些 simulation 环境的特殊接口，导致绕过了 Peer 的协议握手等部分。

```rust
/// Register the output queue for a simulated TCP link.
#[cfg(all(feature = "simulation", not(target_arch = "wasm32")))]
RegisterSimulatedPeer {
    pubkey: Pubkey,
    sender: crate::simulation::SimulatedPeerSender,
    features: FeatureVector,
    reply: RpcReplyPort<Result<(), String>>,
},
/// Resume channels after the simulated peer link is ready.
#[cfg(all(feature = "simulation", not(target_arch = "wasm32")))]
ActivateSimulatedPeer(Pubkey, RpcReplyPort<Result<(), String>>),
/// Disconnect channels from the simulated peer.
#[cfg(all(feature = "simulation", not(target_arch = "wasm32")))]
UnregisterSimulatedPeer(Pubkey),
```

为了应对这类幻觉，我借鉴了一些 code review skill 处理幻觉的做法：

每次用一批没看过历史对话的独立 reviewer agent 去检查，这些 agent 只能看到代码和检查范围，按规模分工检查三件事:

1. 模拟入口有没有真的跑到真实业务代码
2. 故障注入有没有在预期窗口触发
3. 业务代码出错时对应的状态检查（invariant）会不会报错

每条判断都必须给出 `path:line`、证据和反证，再由脚本校验输出格式和行号是否真实存在。

但独立的 reviewer 也可能想错，所以还会加一步破坏性验证（sabotage）：让 reviewer 先预测“如果业务代码改坏了，哪条断言会报错”，再由协调者在隔离的 worktree 里临时改坏一行、重新编译并跑 DST。只有预期断言真的报错，才算证明“确实测到了”；如果依然全绿，就是覆盖盲区。

```text
Builder (writes DST)
   |  X  no chat history / no self-justification
   v
Fresh Reviewer(s) (read-only)
   +-- real logic : sim entry -> real business code
   +-- faults     : fault points fire in expected window
   +-- invariants : predict which assertion catches a bug
   v
Script Check & Isolated Sabotage
   +-- Verify format, real path:line & required checks
   +-- Mutate 1 line in worktree -> build -> rerun DST
         |-- Predicted assertion fails -> verified
         |-- Still green               -> coverage gap
         +-- Unrelated panic           -> unverified
```

进一步消除幻觉，最好的办法就是把真实遇到的 bug 持续泛化并补充到 DST 里：

每次从 code review 或线上抓到一个新 bug，先反问 agent “为什么 DST 没抓到它”, 是外部边界没接入模拟、对应的故障没注入、随机场景没走到这种操作序列，还是状态检查漏了这条 invariant。能泛化的错误就抽象成通用的故障注入、随机场景或状态检查，接回随机 seed 的模拟循环里和已有故障自然叠加。

```text
Real Bug (review / incident / user report)
   |
   v
Why did DST miss it?
   |
   +-- Generalizable ------> Add fault / scenario / invariant
   |                         --> Reproduce (red) -> Fix code (green)
   |                         --> Wire into random-seed loop
   |
   +-- Not generalizable --> Write a fixed test
```

## You can sim everything

Fiber 这种分布式协议本来就是 DST 的传统主场，但即便不是复杂的分布式系统，DST 依然很有价值。后来我把它用到了偏 UI 的桌面应用 [Canban](https://canban.dev) 上，同样在多机通信和 UI 状态刷新里抓出了不少真实问题。

我把这套流程整理成了一个 [skill](https://github.com/jjyr/dst)，现在给项目搭起 DST 已经很简单。搭起来之后，为了让 agent 在日常开发里默认走这套流程，我在项目的 `AGENTS.md` 里加上了这两条规则：

> - **Do NOT write new unit tests**: Never add new unit tests unless explicitly asked.
> - **DST-first & turn bug fixes into DST regressions**: Validate behavior through DST; when fixing a bug, reproduce it in DST via a scenario, injectable fault, or invariant, and record the failing seed.

You can sim everything.

## 参考文章

- TigerBeetle 的 [Simulation Testing For Liveness](https://tigerbeetle.com/blog/2023-07-06-simulation-testing-for-liveness/)
- [jjyr/dst](https://github.com/jjyr/dst)
