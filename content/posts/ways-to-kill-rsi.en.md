---
title: "A Few Ways to Kill RSI in the Future"
date: 2026-09-26T19:27:42+08:00
draft: false
description: "Why would AI self-improvement stall? Using Moore's Law, I look at how ROI, costs, and monopoly limit RSI, and why national rivalry could change that."
translation_model: "gemini-4-neon-medium"
---

![Human Wage vs AI Cost](/images/way-to-kill-rsi.jpg)

## The RSI Takeoff

Whenever AGI comes up these days, one term keeps popping up: RSI (Recursive Self-Improvement).

The core idea is simple: gains in AI can be reinvested to improve AI itself.

Zooming out a bit, each jump in model intelligence speeds up work across human industries. Those gains then flow back into semiconductors, model research, new energy, and everything else that feeds the next generation of AI.

That feedback loop got me thinking: is there anything in nature that works like RSI?

My first thought was rabbits breeding. They mature fast, and each newborn quickly becomes part of the next wave of reproduction. Start with two rabbits, and after a few cycles they'll take over an entire island. Still, that only captures replication, not self-improvement. A 100th-generation rabbit isn't any smarter or more capable than the first two - there are just a lot more of them.

A recent Resident Evil movie gave me a better analogy: the G-virus. It keeps forcing its host to mutate. Every time the boss shows up in the game, it's gone through another round of RSI, evolving from G1 all the way to G5, jumping up a tier in form and destructive power each time.

Anyone who's played the game knows those mutations come at a price. Early on, they make the boss stronger. By its final G5 form, though, it hasn't become some perfected creature - it's a bloated mass of flesh that its own skeleton can't even support, weighed down by its energy demands and stuck in a narrow tunnel. It's just a video game plot, sure, but it lines up surprisingly well with how limits work in the real world.

So what happens if AI tries to iterate on itself endlessly like the G-virus?

## Moore's Law Redux and the Real-World Loop

In the physical world, RSI actually looks a lot like Moore's Law in semiconductors.

Self-improving intelligence isn't a pure code loop floating in a vacuum. It has to run through real-world business and energy conversion:

![RSI Economic](/images/rsi-economic-loop.svg)

Just like Moore's Law, progress started with steady investments in process nodes, then moved into better algorithms and architectures. That's the stage we're in right now, and nobody really knows when it stops.

Still, this kind of exponential climb clearly runs into external limits. Once the low-hanging fruit is gone, reaching the next tier means solving a lot more problems. Every doubling of performance demands far more resources - TSMC's advanced process nodes just to fabricate new chips, new EDA tools to design 3D stacking, and so on. Moving from simply packing in more transistors to complex process nodes, 3D stacking, and architectural overhauls drives up technical complexity, along with R&D and manufacturing costs.

AI works the same way. Pushing intelligence higher hits hardware and neuron limits: more parameters demand bigger hardware to run. Just like human industrial production, the more concentrated it gets, the stronger the economies of scale.

Local models will keep improving too, of course. But constrained by hardware and scale, running locally will always cost more than running in the cloud. Better local hardware and model architectures will help, yet that's really more about technology diffusion. Just like manufacturing, producing Tokens follows economies of scale. Progress in intelligence will show up first in the cloud, where the economics make more sense, and the cloud will always have smarter models. Frontier intelligence can't dodge massive hardware spending by going local.

Everything that grows exponentially in nature hits a wall eventually. Taken to the extreme, AI's ultimate limit is consuming all the energy in the universe (like AC, the ultimate machine in Asimov's *The Last Question*). Long before that, though, there are much bigger hurdles to clear.

I think most of those hurdles are economic. **In the end, intelligence is bounded by economics: when making AI smarter stops paying off, the investment dries up.** As the diagram above shows, if technical complexity pushes costs up faster than commercial revenue can keep pace, profits turn negative, and the RSI loop stalls at some tipping point.

## Limit 1: Economics

Does higher intelligence automatically mean more revenue? Suppose AI really does reach the point where it can directly replace human workers at a lower cost. Would bosses immediately hire AI instead?

Of course they would. The interesting twist, though, is that we'd quickly run into capitalism's own built-in brakes.

**Worried about unemployment and social stability, governments will step in and "distort" the free market.**

To head off mass unemployment, governments typically throw up strong institutional barriers:

- **Policy incentives for hiring humans**: Much like how countries handle undocumented labor and local-worker protections today, governments often mandate local hiring quotas or hand out tax credits and wage subsidies (for instance, Singapore waives foreign worker levies and subsidizes part of local wages, while Japan offers direct corporate tax credits for hiring and raising pay).
- **Redistribution**: Whether it's a future AI automation tax or UBI (Universal Basic Income) funded to offset technological unemployment, the goal is the same - clawing back excess profits from tech to cushion the blow of job losses.

As a result, companies don't actually pick the pure free-market "optimal" choice. With subsidies, tax breaks, and labor protections in place, the effective all-in cost of hiring humans drops, and corporate spending on AI gets hemmed in by policy.

**Going back to the diagram above, this directly caps the commercial revenue side on the right.** Tech optimists assume all human wages across society can cleanly convert into AI API revenue. In reality, policy friction and redistribution siphon a big chunk of it off, putting a hard ceiling on how much real money AI can pull from the market. Once revenue is capped by policy, the first valve on the RSI flywheel gets turned way down.

## Limit 2: The Built-In Tension Between Cost and Intelligence

The second limit is the rising cost of making models smarter.

As model parameters scale from billions (B) to trillions (T) and beyond, infrastructure demands explode:

- **Chips and process nodes**: Hitting the physical limits of wafer area and the sky-high cost of High Bandwidth Memory (HBM).
- **Cluster networking**: Communication latency across clusters of tens or hundreds of thousands of GPUs.
- **Energy infrastructure**: Power grid capacity.

Algorithms might bootstrap themselves through RSI, but **physical infrastructure is still bound by physics and engineering timelines**. Building a fab takes years; expanding the power grid requires permits and construction. None of those underlying layers can keep up with parameter growth. That drag from the physical base can easily choke off the pace everyone expects from RSI.

Right alongside that sits a harsh commercial contradiction.

Cloud providers are obviously trying to squeeze out profits, yet the clusters and electricity needed to run larger, more scalable models cost an astronomical amount. That creates a paradox: **making models smarter can actually shrink the provider's profits.** The break-even point where profit hits zero becomes a hard ceiling on scaling AI intelligence.

Breaking past that ceiling requires real breakthroughs in foundational tech: energy, semiconductors, analog computing, architectures, algorithms, and so on. Sure, AI itself will help speed up those breakthroughs, but even that acceleration has a constraint: **we can only afford to run intelligence at a level that makes economic sense.** If the current business can't fund itself, the cash runs out long before those foundational breakthroughs pay off.

In computer hardware, there's a concept called the **memory wall** - no matter how fast the processor gets, slow memory read/write latency eventually bottlenecks everything.

We can borrow that idea and call this the **human wall**: **the human parts of the chain slow down the entire RSI loop.**

On the supply side, power infrastructure, grid upgrades, and chip fabs are still bottlenecked by slow human construction and permitting cycles.

**Embodied AI and robotics** are often pitched as the ultimate key to breaking this deadlock. Still, we have to be honest: getting from where we are today to **robots that can manufacture things autonomously is a massive, brutal human wall of its own**.

## Limit 3: Monopoly

Without competition, an ecosystem easily settles into a local optimum and stays stuck there, like the dodo.

Big Tech has already proved this. Years ago, Google built impressive internal chatbots like Meena and LaMDA, then kept them on the shelf to protect its existing search-ad cash cow - until OpenAI came along and broke that cozy equilibrium.

Now companies like OpenAI and Anthropic, driven by commercial interests and the pull of monopoly, are doing something similar - using safety and compliance as moats to tightly restrict model weights and allowed use cases. Once a monopoly sets in, the most rational business move is to stop making risky, massive investments and simply milk the existing models. Anthropic's recent Opus 5.5 even explicitly restricts use in chip design. Without open-source models like Deepseek, it's easy to imagine monopolists locking up even more cutting-edge tech to extract huge profits. They might dress it up in lofty talk about safety, but at the core, it's just greed and the natural pull of monopoly driving those calls.

Only when technology spreads across the whole industry - with more companies building specialized hardware and offering cheaper AI services - can we marshal global resources to keep RSI moving and pull AI models out of the local optimum of corporate monopoly.

## The Local Optimum

Looking back at the three factors:
- **Limit 1**: Government policy caps AI profits.
- **Limit 2**: Physical barriers like chips, process nodes, and power grids slow everything down.
- **Limit 3**: Capitalism naturally gravitates toward monopoly and rent-seeking.

Put those three together, and they could easily trap AI in a **local optimum**.

It looks a lot like spaceflight. During the Cold War space race, the US and the Soviet Union poured money in without caring about cost, and put humans on the moon in just ten years. Once the Cold War ended and governments turned off the blank-check funding, space technology quickly stagnated for decades.

Once AI progress becomes an existential matter of national security and geopolitical rivalry, spending is no longer tied to corporate balance sheets. Just like the moon race, governments will open state coffers and subsidize it without caring about short-term returns. With a competitive force that overrides commercial logic stepping in, AI could brute-force its way past foundational tech barriers, break out of the local optimum, and get a stalled RSI loop spinning again.

## Closing Thoughts

There is an even simpler dead end, of course: humanity wipes itself out before RSI ever breaks through the human wall. That doesn't lead to any interesting conclusions, though, so I'll leave it alone.

What I enjoy about thought experiments like this is how they sometimes land on counterintuitive conclusions. Rivalry between nations is usually a bad thing, yet in this scenario, geopolitical competition breaks through capitalism's limits on resource allocation - which actually turns out to be good for AI progress.
