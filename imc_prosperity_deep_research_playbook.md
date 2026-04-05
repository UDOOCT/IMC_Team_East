# IMC Prosperity Deep Research Playbook

## 1. Executive Summary

This document consolidates the highest-value public materials we identified for IMC Prosperity preparation and translates them into a usable internal framework. The core conclusion is simple:

**Top Prosperity teams do not win because of one magical formula. They win because they build a fast, disciplined research system.**

Across strong historical teams, the recurring edge comes from five capabilities:

1. Building tools before over-optimizing strategies.
2. Identifying structural edge in the simulator and market design.
3. Detecting bot or counterparty behavior and converting it into tradable signals.
4. Running inventory-aware, modular strategies rather than ad hoc logic.
5. Treating manual rounds as an independent profit center, not a side task.

This playbook is designed to help our team internalize those lessons and operationalize them for Prosperity 4.

---

## 2. What the Prosperity 4 Rules Mean Strategically

Based on the competition rules and official framing, the following implications matter operationally:

### 2.1 Team construction matters
- Teams can have up to 5 players.
- Teams are not just helpful for coding; they materially improve performance across both algorithmic and manual rounds.
- Strong teams should deliberately split coverage across:
  - market microstructure / strategy design
  - coding / infrastructure
  - backtesting / analytics
  - manual puzzle solving
  - integration / risk / final submission

### 2.2 Manual rounds must be treated as a real PnL desk
- Each round includes both:
  - an algorithmic trading challenge
  - a manual trading challenge
- Manual challenges contribute real profit to the overall leaderboard.
- There is also separate recognition for strong manual performance.

**Implication:** we should not allocate 95% of effort to algo and 5% to manual. Manual should be run as a parallel alpha stream.

### 2.3 Iteration speed is a competitive edge
- Official guidance explicitly says that teams that perform best keep iterating through the active rounds.
- Even one to two hours per day is described as a minimum.

**Implication:** our edge must come from process speed and research discipline, not last-minute inspiration.

### 2.4 Public repos are useful, but not as copy-paste solutions
- Prosperity 4 uses new challenges.
- The value of old materials lies in patterns, workflows, tools, and mental models.

**Implication:** we reuse:
- research pipelines
- architecture
- archetypes
- EDA checklists
- risk logic
- manual solving structure

We do **not** assume old code transfers directly.

---

## 3. Highest-Value Historical Prosperity Resources

Below is the curated list of the most credible and useful resources we identified.

### 3.1 Frankfurt Hedgehogs — Prosperity 3, Global #2
**Repo:** TimoDiehm/imc-prosperity-3

#### Why it is high value
This is one of the best publicly available end-to-end postmortems from a top-tier team. It is strong because it combines:
- clear round-by-round explanations
- modular strategy thinking
- concrete toolchain usage
- strong microstructure intuition
- explicit lessons learned

#### What they did well
- Round 1: market making on stable/fair-value products
- Round 2: ETF statistical arbitrage
- Round 3: options scalping / volatility-based logic
- Round 4: location arbitrage / conversion logic
- Round 5: trader ID exploitation and informed flow refinement

#### Key transferable concepts
- **Wall Mid** instead of naive midpoint
  - Rather than using best bid/ask midpoint blindly, they infer fair value from durable liquidity walls.
- **Bot behavior identification**
  - They inferred informed traders from trade patterns even before trader IDs became available.
- **Modular architecture**
  - Strategies are separated by product logic, not tangled into one giant monolith.
- **Tooling-first mindset**
  - They emphasize dashboards, visualization, and practical backtesting workflow.

#### Why we care
This repo is the best benchmark for what a “mature Prosperity trading system” looks like.

---

### 3.2 CMU Physics — Prosperity 3, Global #7, US #1
**Repo:** chrispyroberts/imc-prosperity-3

#### Why it is high value
This repo is especially valuable because it exposes the **research process**, not just final answers.

It contains:
- round-specific folders
- exploratory analysis
- grid search workflows
- strategy versions
- manual trading work
- notebooks and iteration history

#### Core strengths
- Strong emphasis on **market-neutral, straight-line PnL**
- Clear separation of idea generation, analysis, and implementation
- Good examples of practical simplification under time constraints

#### Key transferable concepts
- **Stable fair-value market making**
- **Basket premium z-score mean reversion**
- **Options via smile / IV analysis**
- **Bot identification through visualization and statistics**
- **Postmortem discipline**

#### Why we care
This is the best public template for how to run a serious Prosperity research pipeline.

---

### 3.3 Linear Utility — Prosperity 2, Global #2
**Repo:** ericcccsliu/imc-prosperity-2

#### Why it is high value
This repo is exceptional because it demonstrates one of the most important Prosperity lessons:

**mechanism edge often matters more than prediction edge.**

#### Core strengths
- Strong internal backtesting and dashboard setup
- Good documentation of round-specific logic
- Emphasis on understanding simulator mechanics before building models

#### Key transferable concepts
- **Dominant market-maker mid / better fair-value proxy**
- **Mechanism-first thinking on conversions and arbitrage**
- **Avoiding distraction variables**
  - They explicitly found that some apparent inputs were less useful than structural edge.
- **Modified z-score spread trading**
- **Black–Scholes / IV mean reversion / delta hedging**

#### Why we care
This repo is one of the best references for deciding when not to over-model and when to attack the game mechanics directly.

---

### 3.4 Stanford Cardinal — Prosperity 1, Global #2
**Repo:** ShubhamAnandJain/IMC-Prosperity-2023-Stanford-Cardinal

#### Why it is high value
This repo matters because it reveals that many “new” Prosperity ideas are actually recurring archetypes.

#### Recurring patterns already visible there
- fair-value market making
- simple predictive overlays
- pair trading
- basket premium trading
- external/event-driven signals
- flow-based reaction to key traders

#### Why we care
This repo is useful for building a **cross-year strategy taxonomy**. It helps us recognize that new rounds may still reduce to familiar structures.

---

### 3.5 Jasper Merle Toolchain Repos
**Repos:** jmerle/imc-prosperity-2 and jmerle/imc-prosperity-3

#### Why they are high value
These repos are valuable primarily for infrastructure, not for strategy alpha.

#### Tooling highlights
- visualizer
- backtester
- submitter
- leaderboard viewer
- optimizer support in later iterations

#### Why we care
Top teams repeatedly relied on these tools or forks of them. For us, this means:

**tooling is not optional.**

Before aggressive strategy work, we should have:
- replay capability
- local backtesting
- metrics extraction
- rapid submission packaging

---

### 3.6 Alpha Animals — Prosperity 3, Global #9, US #2
**Repo:** CarterT27/imc-prosperity-3

#### Why it is useful
This repo is useful as a cross-check against the top teams.

#### What it confirms
- stable-value market making still works
- better fair-value estimation matters
- basket/stat-arb structures recur
- Black–Scholes style options logic is often viable
- location/conversion arbitrage is powerful
- trader classification is a meaningful edge

#### Why we care
Useful for validation. If multiple strong teams independently converge on the same archetype, that pattern becomes more credible.

---

### 3.7 Manual Trading Resource Repo
**Repo:** gabsens/IMC-Prosperity-2-Manual

#### Why it is useful
This is one of the best public manual-focused resources. The notebooks are self-contained and useful for future participants.

#### What it reinforces
Manual rounds often reduce to:
- probability
- optimization
- search
- simulation
- dynamic programming
- game theory / human behavior priors

#### Why we care
We should maintain manual research with the same rigor as algorithmic research.

---

### 3.8 Supporting Infrastructure / Secondary Utility Repos
#### MichalOkon/imc_prosperity
Useful mainly for simulator support and understanding local testing flow.

#### MarkBrezina/Ctrl-Alt-DefeatTheMarket
Useful as an internal team framework reference for architecture, execution, inventory, and team roles. Less useful as a direct alpha source.

---

## 4. Core Recurring Strategy Archetypes in Prosperity

Across strong historical teams, the same strategy families appear repeatedly. These are the archetypes we should encode into our internal playbook.

### 4.1 Fair-Value Market Making
#### Core idea
Estimate a robust fair value and place passive/active orders around it.

#### Common variants
- constant-value anchor
- wall mid / dominant maker mid
- microprice / depth-weighted mid
- short-horizon predictive mid with low complexity

#### Why it works
Prosperity often contains products where the right challenge is not deep forecasting, but robust execution around fair value.

#### Main risks
- inventory accumulation
- spoof-like quote noise
- poor liquidation near limits
- overreacting to unstable top-of-book changes

#### What we should build
A generic market-making module with:
- fair value estimator
- quote skew based on inventory
- taking logic when price is clearly misaligned
- liquidation policy
- logging of fill quality and inventory stress

---

### 4.2 Basket / Pair / Spread Statistical Arbitrage
#### Core idea
Trade relative mispricing rather than outright direction.

#### Common forms
- ETF vs synthetic basket
- pair spreads
- basket premium/discount
- z-score or modified z-score mean reversion

#### Why it works
Relative value problems are easier to control and often produce smoother PnL than pure directional trades.

#### Main risks
- spread regime shifts
- incomplete hedge ratios
- crowded entry/exit thresholds
- hidden common-factor exposure

#### What we should build
A reusable spread engine with:
- fair spread estimate
- signal score / z-score computation
- hedge ratio support
- inventory netting across legs
- threshold sensitivity analysis

---

### 4.3 Options / Volatility Trading
#### Core idea
Treat vouchers/coupons/derivative-like products as options or near-options and exploit mispricing in implied volatility or relative strikes.

#### Common workflow
1. infer underlying fair value
2. compute theoretical price using Black–Scholes or simplified proxy
3. back out implied volatility
4. compare relative richness/cheapness
5. optionally delta hedge

#### Why it works
When Prosperity introduces derivative-like products, many teams converge on the same basic structure because it is interpretable and fast to deploy.

#### Main risks
- poor hedge execution
- unstable IV estimation
- overtrading small theoretical differences
- inventory and gamma-like risk if hedging is imperfect

#### What we should build
A basic options research notebook template that can do:
- theoretical valuation
- IV calculation
- strike comparison
- smile plotting
- hedge sensitivity analysis

---

### 4.4 Conversion / Location / Mechanism Arbitrage
#### Core idea
Exploit simulator mechanics, conversion rules, or cross-location pricing relationships.

#### Why it matters
This is one of the most important Prosperity-specific lessons:

**Sometimes the right strategy is not prediction. It is mechanism exploitation.**

#### Common signals
- local vs external fair-value gaps
- conversion cost thresholds
- delayed or asymmetric price transfer
- deterministic or semi-deterministic relationship between venues

#### Main risks
- execution frictions
- volume bottlenecks
- under-sized order flow capture
- missing hidden taker behavior

#### What we should build
Whenever a new product has conversions, geography, or external reference prices, our first workstream should be a **mechanism memo**, not a prediction model.

---

### 4.5 Counterparty / Informed Flow Detection
#### Core idea
Some counterparties systematically reveal information. Detect them and react.

#### Common signals
- repeated trade timing near local extrema
- characteristic trade sizes
- repeated profitable aggression
- trader ID edge when available
- persistent directional bias under certain states

#### Why it works
Prosperity repeatedly embeds behavior-based edge in the ecosystem.

#### What we should build
A counterparty scanner that can automatically compute:
- trade-by-trader profitability ex post
- frequency at local extrema
- average follow-through after fills
- trade-size signature clustering
- directional consistency metrics

This should become a standard part of our EDA.

---

### 4.6 Manual Challenge Alpha
#### Core idea
Manual rounds are often structured quantitative puzzles.

#### Frequent solution styles
- graph search / BFS / shortest path
- game theory / mixed strategy reasoning
- Monte Carlo simulation
- dynamic programming
- probability maximization
- portfolio optimization under constraints

#### What we should build
Each manual round should produce:
- one research notebook
- one assumptions memo
- one final answer file
- one short writeup explaining logic and edge cases

---

## 5. External Quant Knowledge That Transfers Well to Prosperity

We filtered for concepts that are directly usable in the Prosperity setting.

### 5.1 Central Limit Order Book / Market Microstructure Basics
We should ensure the whole team speaks a common language around:
- best bid / best ask
- book depth
- passive vs aggressive orders
- maker vs taker
- queue priority
- spread capture
- adverse selection

Why this matters:
Many Prosperity edges are microstructure edges in disguise.

### 5.2 Inventory-Aware Market Making
The core lesson from Avellaneda–Stoikov style thinking is not the full math, but the framework:
- making markets earns spread
- inventory creates risk
- quotes should shift with inventory
- near limits, the system should become asymmetric

This is directly relevant to every basic market-making round.

### 5.3 ETF / Basket Mechanics
Creation/redemption and synthetic fair-value ideas map well to Prosperity basket rounds.

Key transferable ideas:
- basket fair value is synthetic
- premium/discount should be compared against costs and frictions
- relative value is often more stable than outright forecasts

### 5.4 Options / IV / Delta Hedging Basics
A Prosperity team should be able to do the following rapidly:
- calculate theoretical option value
- estimate implied volatility
- compare moneyness and strike relationships
- decide whether hedging is worth the complexity

### 5.5 Order Flow Imbalance and Depth-Based Short-Horizon Signals
Useful transferable concepts:
- aggressive flow matters
- price pressure depends on depth
- depth asymmetry can matter more than naive midpoint changes

This reinforces why wall-mid, maker-mid, and counterparty detection are so powerful in Prosperity.

---

## 6. Operational Lessons for Our Team

### 6.1 Build tools before chasing sophistication
Before strategy refinement, we should have:
- clean data loaders
- replay / visualization tools
- local backtester
- parameter sweep support
- logging standard
- submission packaging

### 6.2 Structure all strategies as modules
Each product module should ideally have:
- fair value estimator
- signal layer
- market taking logic
- market making logic
- inventory / risk overlay
- logging and diagnostics

### 6.3 Run daily postmortems during active rounds
Each day we should explicitly answer:
- Where did today’s PnL come from?
- What edge type produced it?
- What profit was missed and why?
- Was the issue signal, execution, sizing, or risk policy?
- What changed in assumptions?

### 6.4 Separate mechanism questions from prediction questions
When a new round drops, our first diagnostic should be:

**Is this a forecasting problem, a relative-value problem, a mechanism problem, or a behavior-detection problem?**

This prevents us from wasting time building predictive models for edges that are actually structural.

### 6.5 Treat manual and algo as parallel desks
Suggested split:
- one owner for algo integration
- one owner for market microstructure and EDA
- one owner for statistical research / spread modeling
- one owner for manual challenge lead
- one owner for infra / backtest / systems / QA

Even if people overlap, the operating model should recognize both tracks.

---

## 7. Recommended Internal Resource Hierarchy

If we had to prioritize only a few resources, the best sequence is:

### Tier 1: Must-study
1. Prosperity 4 official rules and platform framing
2. Frankfurt Hedgehogs P3 repo
3. CMU Physics P3 repo
4. Linear Utility P2 repo

### Tier 2: Strong supplemental references
5. Stanford Cardinal P1 repo
6. Jasper Merle toolchain repos
7. Alpha Animals P3 repo
8. gabsens manual repo

### Tier 3: Supporting references
9. microstructure primers
10. ETF mechanics notes
11. options and delta/IV primers
12. order-flow imbalance concepts

---

## 8. Proposed Internal Buildout

### 8.1 Repository structure
Suggested internal repo structure:

```text
/data
/eda
/backtest
/trader
/manual
/logs
/reports
/utils
```

### 8.2 Standard EDA checklist for each new round
For every product:
- price series summary
- spread and depth behavior
- midpoint vs wall-mid / maker-mid comparison
- trade size distribution
- inventory stress scenarios
- correlation / basket relationships
- counterparty analysis if trader IDs or identifiable flow exists
- mechanism memo if conversion/location/external references exist

### 8.3 Standard manual workflow
For each manual challenge:
1. restate the problem mathematically
2. identify search / probability / optimization structure
3. build brute-force or simulation baseline
4. simplify / optimize
5. validate with edge cases
6. document final answer and rationale

### 8.4 Standard strategy template
Each product strategy should ideally expose:
- `estimate_fair_value()`
- `generate_signal()`
- `take_orders()`
- `make_orders()`
- `risk_overlay()`
- `log_metrics()`

This keeps the codebase scalable as rounds become more complex.

---

## 9. Final Takeaways

The strongest conclusion from this research is the following:

**Prosperity is best approached like a miniature systematic trading firm.**

The teams that consistently perform well are not simply “better coders” or “better quants” in the abstract. They are better at:
- converting raw market data into interpretable structure quickly
- spotting recurring game mechanics
- distinguishing noise from tradable signal
- building reusable tools
- controlling inventory and execution risk
- institutionalizing iteration

The right goal for us is therefore not “find the one winning strategy.”

The right goal is to build an internal system that can repeatedly do the following faster than most teams:
1. classify the round,
2. extract structure,
3. test archetypes,
4. deploy a controlled strategy,
5. review and improve.

If we execute that well, we give ourselves a credible chance to compete meaningfully in Prosperity 4.

---

## 10. Immediate Next Actions

1. Build or fork the local toolchain:
   - loader
   - visualizer
   - backtester
   - logger

2. Create internal templates for:
   - market-making products
   - spread/basket products
   - option-like products
   - manual rounds

3. Build a shared EDA notebook template.

4. Build a counterparty scanner module.

5. Assign team roles before rounds intensify.

6. Run one or two historical dry runs internally to simulate round workflow.

