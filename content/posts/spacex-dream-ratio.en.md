---
title: "SpaceX's Price-to-Dream Ratio"
date: 2026-06-14T21:44:02+08:00
draft: false
description: "How much of SpaceX's valuation bets on orbital data centers? I start from launch and Starlink revenue to see how long it takes to grow into $2.1T."
translation_model: "gemini-4-neon-medium"
---

Let's take a crack at valuing SpaceX.

SpaceX has a lot of businesses, which roughly break down into three segments:

- Space: launch and spaceflight business
- Connectivity: Starlink business
- AI: the former xAI business

Q1 2026 Revenue Breakdown

| Segment | Q1 2026 Revenue | Share |
| --- | --- | --- |
| Space | $619 | 13.2% |
| Connectivity | $3,257 | 69.4% |
| AI | $818 | 17.4% |
| Total | $4,694 | 100% |

Annualizing Q1 revenue gives roughly $13.8B. Based on the closing price on its June 12 IPO day, its market cap is around $2.1T.

Looking at price-to-sales:

- Valuation / Revenue = roughly 152x P/S
- By comparison, Tesla trades at around 15x P/S

Looking at SpaceX's existing businesses alone, there's no way they justify a $2.1T market cap.

## Future Businesses: Terafab and Orbit Data Center

Beyond what's already up and running, SpaceX has plenty of "blue-sky" bets - literally up in the sky. The two with the strongest commercial potential are both tied directly to AI:

- Terafab: hyperscale chip fabs
- ODC: Orbit Data Center (space-based data centers)

SpaceX's "price-to-dream ratio" is basically held up by these two bets.

Terafab is still way too early. It's hard to tell how many years it will take to catch up to TSMC and generate real profits. I can't even pin down a clear timeline right now - it feels like it'll be at least 3 to 5 years before it even takes shape.

The other bet is ODC, or orbital data centers. It sounds just as sci-fi, but Starlink is already commercialized and running smoothly, which at least proves SpaceX has the engineering chops for orbital infrastructure. SpaceX isn't the only player, either. Back in 2025, Google kicked off [Project Suncatcher](https://research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/) to explore building orbital data centers with TPUs, with plans to launch two prototype TPU satellites in early 2027. Musk's target for commercialization is 2028, which lines up closely. Maybe ODC is closer than we think, and it wouldn't be surprising to see Google and SpaceX team up.

## The Business Case for ODC

ODC isn't just a cool tech story; it has a real business case too, with both a "push" and a "pull."

The push comes from the bottlenecks in ground-based AI infrastructure.

Scaling compute for hyperscalers isn't just about buying GPUs anymore. They have to solve three things at once: data center facilities, power, and time to power. Massive data centers need land, buildings, cooling, electrical systems, and substations. At the same time, hyperscalers have to lock in power contracts well ahead of time, and even invest directly in nuclear, natural gas, geothermal, and SMR power projects.

In other words, scaling compute on the ground isn't just a chip cost - it's an entire stack of physical infrastructure.

The pull comes from what ODC could replace.

If SpaceX can move part of that AI compute into orbit, powered by solar and cooled through radiative heat dissipation in space, it could in theory cut down on ground data center construction, reduce reliance on terrestrial power plants and contracts, and most importantly, shrink time to power.

For hyperscalers, the scarcest resource isn't necessarily cheap electricity. It's how fast they can bring gigawatt-scale compute online.

So I wouldn't think of ODC's value as just "cheaper electricity in space." It's really about using SpaceX's launches, satellite manufacturing, and Starlink network to replace part of the facility cost, power cost, and waiting-for-power cost of ground-based AI data centers.

Removing ground-level power constraints could even unlock extra demand! We'll ignore that for now, though - otherwise things get way too optimistic and the dream valuation could blow past $5T! Looking at hyperscalers' profits, they've pretty much burned through their cash cushions and started borrowing. Until AI starts bringing in fresh profits, capital constraints will probably cap how fast they can expand. So we'll assume demand doesn't explode beyond trend here.

## Estimating from the Demand Side

That means we can estimate this market straight from the demand side. The logic is simple: hyperscalers were already spending money on data center builds and power infrastructure. If SpaceX offers a better alternative in orbit, we can estimate what slice of that budget shifts over to SpaceX's ODC business.

The core approach is to look at how much the major hyperscalers - AWS, Google, Azure, and Meta - have spent on data center construction and power contracts over the past three years, then apply a growth assumption to project future demand.

| Company | Disclosed Data Center Projects |
| --- | --- |
| Google | ~$5.3B |
| Microsoft | ~$6.8B |
| AWS | ~$41.0B |
| Meta | ~$10.0B, excl. Blue Owl |
| Subtotal | ~$63.1B |
| Incl. Meta Blue Owl | ~$90.1B |

Based on disclosed deals, that comes to about $90B over three years, or $30B a year on average.

Power investment is trickier since there's no clean public data, so I asked AI for a rough ballpark:

| Type | Rough Capital Intensity |
| --- | --- |
| Natural gas / gas turbines | ~$1M-$2M/MW |
| Solar | ~$1M/MW, but low capacity factor |
| Wind | ~$1.5M-$2M/MW |
| Battery storage | Separate, varies widely by duration |
| Nuclear / SMR | Potentially $5M-$10M+/MW |
| Transmission / substations / grid tie-in | Separate, varies widely by project |

So I'm using $4M/MW as a midpoint assumption for blended power-delivery cost - not hard data, just a reasonable middle ground.

Let's make an optimistic assumption that demand keeps climbing over the next few years, especially with autonomous driving and robotics models taking off, pushing hyperscaler spending on data centers and power up 20% a year. On top of that, public pushback against building new power plants near cities stalls terrestrial data center builds, sending a wave of contracts to SpaceX's ODC. Let's optimistically assume SpaceX captures 50% of future hyperscaler spending on data centers and power. That gives us a 5-year ODC revenue projection:

| Year | Annual Power Demand | Total Load | Annual New Load | Power Capex | Data Center Capex | Total Addressable Pool | SpaceX Revenue (50%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Year 1 | 185.4 TWh | 21.16 GW | +3.53 GW | $14.1B | $30.7B | $44.8B | $22.4B |
| Year 2 | 222.5 TWh | 25.40 GW | +4.23 GW | $16.9B | $36.8B | $53.7B | $26.9B |
| Year 3 | 267.0 TWh | 30.48 GW | +5.08 GW | $20.3B | $44.2B | $64.5B | $32.3B |
| Year 4 | 320.5 TWh | 36.58 GW | +6.10 GW | $24.4B | $53.0B | $77.4B | $38.7B |
| Year 5 | 384.4 TWh | 43.89 GW | +7.32 GW | $29.3B | $63.6B | $92.9B | $46.5B |

That's our estimated ODC revenue. Now let's add Space and Connectivity back in, assuming a conservative 20% annual growth rate:

| Year | Space Revenue | Connectivity Revenue | ODC Revenue | Total Revenue | P/S Needed for $2.1T |
| --- | --- | --- | --- | --- | --- |
| Year 1 | $4.4B | $13.7B | $22.4B | $40.5B | 51.9x |
| Year 2 | $4.8B | $16.4B | $26.9B | $48.1B | 43.7x |
| Year 3 | $5.1B | $19.7B | $32.3B | $57.1B | 36.8x |
| Year 4 | $5.6B | $23.6B | $38.7B | $67.9B | 30.9x |
| Year 5 | $6.0B | $28.3B | $46.5B | $80.8B | 26.0x |

Okay, so now we have a mildly optimistic estimate. Even if we grant SpaceX a 30x P/S premium for its monopoly position and the Musk factor, it still takes four years - with ODC executing without a hitch - for SpaceX to grow into a 30x P/S multiple and justify a $2.1T market cap. For anyone buying today, it's hard to call this a value investment. That said, I suspect once ODC actually becomes real, a new carrot like Terafab will kick in and push the valuation higher all over again.

Just like Tesla and its perpetually rich valuation, Musk's companies can't be judged purely on P/E or P/S. Still, what stands out to me from these numbers is that SpaceX is bound to be just as volatile as Tesla.
