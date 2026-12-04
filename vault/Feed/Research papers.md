---
type: feed
tags: [feed, research]
---
# Research papers

The newest papers on trading and markets from [arXiv](https://arxiv.org) (quantitative finance), gathered automatically twice a day. Each one links to the idea it studies, so the concept notes (and the agents that use them) can find it. Worth a look when an idea could be tested: add it to the [[Ideas inbox]].

Careful: a paper's backtest isn't proof. Most published trading results fade out of sample ([[Overfitting]], [[Lesson - Great backtests can be fake]]).

## Stocks
### [Diffusion of the correlation matrix of stock returns: empirical patterns and a model driven by the volatility of risk factors](https://arxiv.org/abs/2612.04096v1)
2026-12-02 · Sebastien Valeyre · about [[Volatility]]
> Measuring how the correlation matrix of stock returns changes over time is difficult, because the changes of the true matrix are hidden by measurement noise. We use five minute returns and reduce the matrix of 500 stocks to 23 market-neutral risk factors built from financial information, which makes it possible to measure the increments of the matrix. We characterise them by two patterns: the grow...

### [Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning?](https://arxiv.org/abs/2612.02021v1)
2026-12-01 · Christian Abou Hamad, Dorian Delacour, Theodore Gourgues-Nassans, Carl Handouka
> End-to-end portfolio learning trains a covariance model directly on the realized risk of the portfolio it produces. When an investor cannot sell short, it feels natural to train with the same long-only optimizer used in practice. We test whether this alignment actually helps or whether forbidding short sales instead blocks the learning signal. Because a long-only minimum-variance portfolio holds o...

### [Two Faces of Financial Chaos](https://arxiv.org/abs/2611.41833v1)
2026-11-30 · Masoud Ataei, Shengyuan Chen, Zijiang Yang, Sepideh Forouzi · about [[Volatility]] · [[Market regime]]
> The VIX measures the implied volatility of a stock index, and it is silent when stocks move apart while the index stays calm. The financial chaos index (FCIX) measures the realized disagreement among the returns of all pairs of stocks, and this paper studies what the FCIX records that the VIX does not. The closed form of the FCIX equals the average pairwise disagreement of returns, and its exact r...

### [The Pairing Bias: Pricing and Liquidity Distortions in Graph-Structured Markets](https://arxiv.org/abs/2611.41622v1)
2026-11-30 · Weilin Li, Jiahua Xu · about [[Volatility]] · [[On-chain data]]
> Unlike stock markets, where every asset is quoted in the local currency, on-chain AMM markets are graph-structured. A token can be paired with any other token, and its USD price is derived through intermediate tokens (its hubs, such as ETH). Market-data platforms and traders still rely on standard metrics such as market cap, which ignore how tokens are paired and thus distort measured value and ri...

### [Anchored Identification of Market Regimes for Dynamic Asset Allocation](https://arxiv.org/abs/2611.41189v1)
2026-11-30 · Antoine Allain, Florian Kogelbauer · about [[Drawdown]] · [[Sharpe ratio]] · [[Market regime]]
> A portfolio manager who allocates assets depending on market regimes needs the regimes to retain their economic meaning when the underlying model is re-estimated. We develop a semi-supervised procedure that uses economic templates and fourteen historical months selected as clear examples of crisis, inflation, expansion, or fragile market conditions to guide the identification of these regimes. Usi...

### [When the Benchmark Is the Decision: A Construction Audit for Matched-Benchmark Evaluation of Regularised Allocation Rules](https://arxiv.org/abs/2611.40781v1)
2026-11-30 · Jiahao Chen
> A common way to argue that an allocation rule performs well is to compare it with a benchmark that has been matched to it on some measure of concentration or dispersion. We show that when the benchmark optimises the same objective over the same feasible set using the same inputs, and its matched measure is set to the rule's own realised value, the benchmark is the rule itself. The argument uses on...

### [Does News Sentiment Add to Return Forecasts? A Leakage-Controlled Walk-Forward Evaluation with Market-Aligned Labels](https://arxiv.org/abs/2611.40394v1)
2026-11-30 · Sohom Mandal · about [[Market sentiment]]
> Does news sentiment help predict stock returns? This paper tests a simple idea on market data: add a causal headline-sentiment signal to a standard set of price-based features and check, under strict out-of-sample rules, whether next-day return forecasts improve. Sentiment is zero when there is no news and otherwise carried forward with exponential decay after a one-day publication lag, so it neve...

### [Portfolio Optimisation with Causal Networks](https://arxiv.org/abs/2611.39911v1)
2026-11-29 · Joshua Muthu · about [[Risk parity]] · [[Sharpe ratio]]
> Hierarchical portfolio allocators typically take the return correlation matrix as their input, but correlation carries no notion of direction or causality. Causal discovery algorithms supply this as a directed acyclic graph (DAG), which can be decomposed into a skeleton (which assets are linked) and edge orientations (which assets affect which). This paper asks whether replacing the correlation ma...

### [When Does Learning Improve Correlation Mixtures for Value-at-Risk and Expected Shortfall?](https://arxiv.org/abs/2611.39301v1)
2026-11-29 · Yifan He, Svetlozar T. Rachev
> Does learning the weights of two correlation estimators improve one-day Value-at-Risk and Expected Shortfall forecasts over equal mixing? Using a retrospective evaluation of four portfolios of exchange-traded funds over 3,772 dates, we find that the incremental improvement from learning mixture weights over equal mixing is statistically inconclusive, even for the stock--bond portfolio, where the l...

### [Conditional Extreme Market Risk Forecasting from Intraday Return Curves](https://arxiv.org/abs/2611.38974v1)
2026-11-28 · Mohamed Chaouch, Amina Angelika Bouchentouf · about [[Volatility]]
> We develop a semiparametric framework for forecasting extreme conditional Value-at-Risk (VaR) and Expected Shortfall (ES) using intraday return curves rather than daily summary statistics. Under a functional location-scale model, the conditional mean and volatility of next-day returns are estimated by local linear regression, while extreme tail risk is estimated through the Hill estimator and Weis...

### [Unanimously Bullish: Correlated Bias Among Independent LLM Trading Signals, and Why Per-Call and Portfolio Scoring Disagree](https://arxiv.org/abs/2611.38503v1)
2026-11-28 · Qiyu Zhang
> Trading systems that combine several large language models assume the models err independently. We test this on a live ledger of daily calls from Claude, Gemini and DeepSeek on large US-listed stocks. When all three call the same stock, 97.0 % of calls in calm markets and 95.6 % after a fall are unanimous Buys. Their errors are highly correlated (rho = 0.96), so they act as 1.03 effective voters, ...

### [Don't Model the Price, Model the Investors: Price Forecasting through Agent Role Learning with On-Policy Distillation](https://arxiv.org/abs/2611.37390v1)
2026-11-27 · Kelvin J. L. Koa, Ziling Liu, Yuncong Liu, Zhengxi Qian
> To date, there is limited theoretical justification to show that there exists any reliable way to reason over market information to forecast asset prices. In this work, we propose a new paradigm by forecasting prices by modeling investor behavior in response to market information. RoleCast represents the market as investor archetypes, trains an LLM agent to simulate each archetype's portfolio acti...

### [Graph-Informed Deep Factor Model for Statistical Arbitrage](https://arxiv.org/abs/2611.34209v2)
2026-11-25 · Evelyn Zhu, Mucheng Zhu, Brendan Martin, Mihai Cucuringu · about [[Mean reversion]] · [[Factor investing]] · [[Sharpe ratio]]
> Statistical arbitrage exploits temporary mispricings between similar assets in the cross-section of daily equity returns. We propose a nonlinear single-factor model, called a Graph-Informed Deep Factor (GIDF) model, whose per-stock loadings have cross-sectional dependence conditional on a latent network. The network captures cross-sectional return dependencies that remain after removing the domina...

### [Rank-size analysis of optimal portfolio weights with a reverse-engineering application](https://arxiv.org/abs/2611.34171v1)
2026-11-25 · Roy Cerqueti, Francesco Cesarone, Alessio Di Paolo, Valerio Ficcadenti · about [[Risk parity]]
> This paper investigates the shape of optimal portfolio weights using rank-size analysis. We consider four portfolio selection models: Global Minimum-Variance (GMV), minimum-CVaR, Risk Parity (RP), and the Most Diversified Portfolio (MDP). For each model, we fit seven rank-size specifications to the sorted portfolio weights generated over rolling windows. To compare the fitted specifications, we co...

### [Cleaning correlation matrices with external information: a review and the Maximum Variance estimator](https://arxiv.org/abs/2611.30843v4)
2026-11-23 · Sébastien Valeyre · about [[Factor investing]] · [[Risk parity]] · [[Sharpe ratio]]
> Rotationally invariant estimators clean the eigenvalues of an empirical correlation matrix but keep its noisy eigenvectors. The Maximum Variance (MaxVar) estimator corrects the eigenvectors with external information: the leading eigenvectors are restricted to linear combinations of the maximum variance portfolios of predefined groups of assets, and the rest of the spectrum is replaced by a single ...

### [Do Candlestick Charts Suffice? The Incremental Economic Value of Technical Indicators in Stock Return Prediction](https://arxiv.org/abs/2611.30584v1)
2026-11-23 · Peng Liu, Yanyan Zheng · about [[Sharpe ratio]]
> Although technical analysis remains widely used in practice, the need for manually constructed indicators is increasingly questioned as deep learning models can extract features directly from OHLC price data. This paper examines the standalone economic value of trading volume and manually constructed technical-indicator groups and whether adding these groups to OHLC candlestick charts provides inc...

### [Trust and Lottery-Related Anomalies](https://arxiv.org/abs/2611.27020v1)
2026-11-20 · Reza Bradrania, Ya Gao
> We examine whether social trust shapes the pricing of lottery-like stocks by influencing investors' beliefs regarding optimistic information associated with extreme future payoffs. We argue that higher social trust reduces investors' skepticism toward optimistic information associated with extreme future payoffs, increasing demand for lottery-type stocks and leading to overpricing and lower subseq...

### [Neckpinches in a Positively Curved Market: Ricci Flow with Surgery on the Nikkei-225](https://arxiv.org/abs/2611.25860v1)
2026-11-19 · Siddharta Laloux, Bhargavi Srinivasan
> We study the intrinsic geometry of the Nikkei-225 through the discrete Ollivier-Ricci curvature (ORC) of its empirical correlation graph, using the graph Ricci flow and surgery methodology of arXiv:2510.15942. The 226-node correlation graph, built from daily returns between January 2020 and June 2026, is ORC-spherical: every edge has strictly positive curvature before any flow, close to the equal-...

### [Stock bubbles in limited participation models with power utilities](https://arxiv.org/abs/2611.24912v1)
2026-11-18 · Kasper Larsen
> We prove that the equilibrium state-price deflated cum-dividend stock-price process in Guasoni, Larsen, and Leoni (2025) is a strict local martingale. Our result is based on proving that the unrestricted trader faces an endogenously complete model.

### [When Price Charts Rhyme: Historical Visual Retrieval for Stock Return Prediction](https://arxiv.org/abs/2611.23723v1)
2026-11-18 · Hui Chen, Haoyu Liu, Ke Wu, Dexin Zhou · about [[Sharpe ratio]]
> We study whether visually similar price histories predict similar future returns, using a vision model to retrieve each stock's most similar charts from three decades of U.S. price histories. A representation pretrained only on natural images already retrieves neighbors whose realized returns predict the cross-section of stock returns. Aligning the representation with subsequent returns more than ...

### [Which Past Matters? Training History and Multi-Forecast Horizon in Equity Transformers](https://arxiv.org/abs/2611.23126v1)
2026-11-17 · Chariton Chalvatzis
> More historical data can improve estimation while introducing relationships that transfer poorly to current market conditions. We therefore examine how training quantity and historical selection interact with forecast horizon in intraday equity prediction. We deploy twelve configurations which combine four sampling and validation policies with 6, 12 and 24 month training quantities under a fixed c...

### [Covariate-Indexed Inclusion Probabilities on Unbalanced Panels](https://arxiv.org/abs/2611.22730v1)
2026-11-17 · Paul Schneider
> We estimate the probability that an item with given covariates belongs to a set when the cross-section changes over time and items and periods are dependent. We propose two convex models whose fitted probabilities are nonnegative by construction and remain valid whatever the dependence between items, for which we establish consistency, finite-sample bounds and limit distributions for serially depe...

### [Revisiting Equity-Bond Diversification under Tail Risk and Structural Market Change: Evidence from Global ETFs and Model-Implied Option Prices](https://arxiv.org/abs/2611.21897v1)
2026-11-16 · Farzana Afroz, Abootaleb Shirvani, Nicholas Appiah, Svetlozar T. Rachev · about [[Volatility]] · [[Sharpe ratio]]
> This study examines thirty equity--bond and multi-asset exchange-traded funds (ETFs) listed in the United States, Canada, and Australia using daily U.S.-dollar returns over 2020--2024. A rolling-window framework compares minimum-variance and Conditional Value-at-Risk (CVaR) portfolio optimization under long-only and long--short constraints against an equally weighted benchmark. Performance is asse...

### [EWMA Principal Eigenportfolios of Equity Returns: Market Representation and Beta-Hedging Performance](https://arxiv.org/abs/2611.20363v1)
2026-11-16 · Andrew Kangmin Kim, Aurora Neyan Zhou · about [[Volatility]]
> This study examines whether an adaptively estimated principal eigenportfolio improves equity beta hedging relative to capitalisation-weighted and equal-weighted market benchmarks. Using stock returns from a historically changing S&P 500 universe, it constructs a portfolio from the leading principal component of an exponentially weighted second-moment matrix of volatility-standardised returns. The ...

### [Dynamic Spatio-Temporal Graph Attention Networks with Nested Clustered Optimization for Multi-Asset Portfolios](https://arxiv.org/abs/2611.19903v1)
2026-11-15 ·  Supriadi · about [[Momentum]] · [[Risk parity]] · [[Drawdown]] · [[Sharpe ratio]] · [[Market regime]]
> Nested Clustered Optimization (NCO) insulates asset allocation from Markowitz covariance ill-conditioning. However, classical tree clustering relies on static pairwise Pearson correlation, failing to capture time-varying, asymmetric downside risk contagion across multi-asset markets. We propose a unified deep graph machine learning architecture: Dynamic Spatio-Temporal Graph Attention Networks wit...

### [Who Should Be on the Panel? Task-Conditioned Persona Selection for LLM Trading Agents](https://arxiv.org/abs/2611.18150v1)
2026-11-13 · Boming Yang, Yuquan Wang, Jiaxian Guo, Yusuke Iwasawa · about [[Drawdown]]
> Multi-agent LLM systems are built by fixing a cast of roles and then designing how the cast coordinates. Which agents should make up the group for a given task is left to the designer, and the same cast is reused for every task. Financial trading makes the cost of that choice visible: stocks trade differently, and the trading styles suited to one need not suit another. We study task-conditioned pe...

### [Global Seasonality Factor Investing](https://arxiv.org/abs/2611.15657v1)
2026-11-11 · Andrew Butler, Adam Butler, Maciej Zawadzki · about [[Momentum]] · [[Sharpe ratio]] · [[Trading costs]]
> We study seasonality as a factor for predicting risk-adjusted returns across global futures markets. We document five seasonality anomalies that, in aggregate, are pervasive across bond, commodity and equity markets. We demonstrate that each seasonality factor produces excess returns that are not reasonably explained by established global time series carry, momentum and skewness factors. We apply ...

### [Idiosyncratic Market Effects in Global Time Series Momentum](https://arxiv.org/abs/2611.15646v1)
2026-11-11 · Andrew Butler, Maciej Zawadzki, Adam Butler · about [[Momentum]] · [[Factor investing]]
> Time series momentum is a pervasive explanatory factor in financial markets whereby a market's recent historical average return positively predicts future returns. Recent applications of statistical learning augment the traditional linear model definition with a more descriptive global nonlinear factor model. We extend the work of \citet{MoskowitzNonlinear} and demonstrate that models fit at the i...

### [Making sense of rule 605](https://arxiv.org/abs/2611.13365v1)
2026-11-09 · Peter B. Lerner
> The paper analyzes monthly reports of two companies: one market maker, Virtu, and one broker-dealer, SoHo, in the period between January 2021 and March 2024. The predictive power of standard methods for the probability laws of stock orders- linear regression and LSTM- is poor, despite their probability laws being relatively stable. However, the month-to-month correlations are highly stable and pre...

### [Retrospective Analysis of Team-Following Trading Profitability in Pumpfun Meme Coins Using Funding Networks](https://arxiv.org/abs/2611.11436v1)
2026-11-08 · Fail Gafarov
> If the right token-creation teams had been known, how much could following them have returned, and what is left when only information available before each launch is used? We study ten separately recorded Pumpfun windows (April 2024 to September 2026), each reconstructed independently from real-SOL reserve states and finite-capital accounts that start with one SOL. Teams are directed funding group...

### [Objective Diversification of Dynamic Hedging](https://arxiv.org/abs/2611.10333v1)
2026-11-07 · Brian Sing Fan Chan, Carlin Chun Fai Chu
> A hedging objective reflects the risk preference of the hedger, so the conventional approach is to estimate the hedge ratio directly under the chosen objective. This paper asks whether that estimate should be used alone. We construct five objective-specific rolling hedge-ratio estimators---minimum variance, least absolute deviation (LAD), downside semivariance, lower-tail quantile, and Expected Sh...

### [The Logic of Factor Portfolios: Boolean Rules, Interactions, and Trading Costs](https://arxiv.org/abs/2611.09834v1)
2026-11-06 · Ziyao Wang, Svetlozar T. Rachev, Frank J. Fabozzi · about [[Momentum]] · [[Volatility]] · [[Factor investing]] · [[Sharpe ratio]] · [[Trading costs]]
> Investors turn signals into holdings through decision rules: buy the top decile, hold stocks with high momentum and low volatility, exclude stocks that fail a screen. Many such rules are Boolean functions of threshold statements about signal ranks, and writing them this way shows both what a rule holds and how often it trades. A Walsh decomposition splits the return of any rule into exposures to i...

### [The End-of-Day Reversal After 2019: A Pre-Registered Test on S&P 500 Stocks Excluding Heavily Traded Names](https://arxiv.org/abs/2611.09286v1)
2026-11-06 · Alex Vidovich, Zivana Zerjal
> Baltussen, Da and Soebhag (2025) document an end-of-day reversal in U.S. stocks through December 2019: intraday losers outperform intraday winners over the last half hour of trading. We test it on later data, on point-in-time S&P 500 members excluding about 80 heavily traded stocks we had examined in earlier, unpublished work. Under a private pre-registration, the 2016-2019 data had to reproduce t...

### [Constrained defined-contribution pension management: A reparameterized neural network approach](https://arxiv.org/abs/2611.06495v1)
2026-11-04 · Yueman Feng, Wenyuan Li
> This paper studies constrained defined contribution (DC) pension management under a two-factor financial market model. The pension participant is allowed to invest in cash, two nominal bonds, an inflation-linked bond, and a stock index. Moreover, they can also purchase term life insurance to manage pre-retirement death risk. Unlike traditional literature, we consider a pension member restricted to...

### [Mitigating Return Drag and Regime Whipsaws in Sector Rotation: An Asymmetric Downside-Aware Nested Clustered Optimization Framework](https://arxiv.org/abs/2611.05310v1)
2026-11-03 ·  Supriadi · about [[Momentum]] · [[Drawdown]] · [[Market regime]] · [[Backtesting]]
> Hierarchical clustering and Nested Clustered Optimization (NCO) mitigate the mathematical ill-conditioning of classical Markowitz covariance matrices. However, two structural vulnerabilities persist in equity markets: (1) symmetric variance penalizes upside and downside return dispersion identically, inducing acute return drag against soaring momentum sectors; and (2) unconstrained Hidden Markov M...

### [Safe Portfolio Learning from Untrusted Predictions: Signed Trust, Abstention, and Cross-Universe Polarity Failure](https://arxiv.org/abs/2611.04826v1)
2026-11-03 · Amirhossein MohammadpourAzari, Mohammad Zarei, MohammadAmin Fazli
> Portfolio use of machine predictions must often proceed while the predictions' economic direction, reliability, and timing remain untrusted, and while feedback from overlapping multi-period positions arrives with delay. A controller chooses among Safe, Follow, and Reverse portfolio actions, so signal orientation is learned rather than assumed. A share-adaptive master updates action probabilities f...

### [Aggregate Calibration Can Mask Stress-State Undercoverage: Bounded-Memory Forecast Intervals under Recurrent Financial Stress](https://arxiv.org/abs/2611.04223v1)
2026-11-03 · Ruihang Han, Li-Hsiang Lin · about [[Volatility]]
> Sequential forecast intervals are often evaluated by aggregate coverage even when calibration memory is bounded. This can be misleading when economically important states recur after long absences: a recent-only buffer may satisfy its overall coverage target while no longer containing errors from earlier episodes of the returning state. We study this problem in next-day financial range forecasting...

### [PanelGP: A Probabilistic Factor Model for Asset-Return Panels](https://arxiv.org/abs/2611.04040v1)
2026-11-02 · Andrea Ruglioni, Damir Filipovic · about [[Volatility]] · [[Factor investing]] · [[Sharpe ratio]] · [[Trading costs]]
> We develop PanelGP, a conditional factor model for large panels of stock returns in which firm characteristics determine the factor loadings and economic conditions determine the expected factors. Both relations are estimated nonparametrically with Gaussian-process priors. The kernel choice nests instrumented principal component analysis (IPCA) as well as smooth nonlinear maps. Asset-specific load...

### [Thinking Fast, Trading Late: System One Decision Models vs the Market](https://arxiv.org/abs/2611.03985v1)
2026-11-02 · Amir Dehkordi, Alireza Kargarzadeh, Nariman Khaledian, Navid Parvini · about [[Sharpe ratio]] · [[Backtesting]]
> Large language models (LLMs) read company news at scale, and backtests suggest that their readings predict stock returns. We ask how much of that predictability survives a test that rules out look-ahead, memorization and selection. We propose OLIVIA, a protocol for such tests: point-in-time inputs with company identities masked, selection on validation data only, an analysis plan frozen by cryptog...

### [Penalize the Common Trade: A Collision-Aware Layer for Learned Portfolios](https://arxiv.org/abs/2611.03453v1)
2026-11-02 · Eric Benhamou, Jean-Jacques Ohana, Beatrice Guez, Ethan Setrouk · about [[Momentum]] · [[Volatility]] · [[Drawdown]] · [[Sharpe ratio]]
> Different learning systems can make nearly the same trade when they share data, objectives, or representations. The market then sees decision concentration even if the models look diverse. We call exposure to this shared direction a signal collision. A linear-impact game shows the basic externality: each allocator chooses too much common exposure because it does not bear the full price effect impo...

## Crypto
### [Options Flow in Spot Crypto ETFs Does Not Predict the Weekend: A Pre-Specified Null, a Contrarian Lead, and a Frozen Forward Test](https://arxiv.org/abs/2612.02319v1)
2026-12-01 · Henry Zhang
> Spot bitcoin and ether ETFs trade options during US market hours, while the coins they hold trade all weekend. Does Friday's options flow in these ETFs predict the weekend crypto move? We test this with the printed flow that retail traders see: notable prints recorded by a commercial flow provider on IBIT, ETHA, FBTC, GBTC, ARKB and BITO, labelled bullish or bearish by the usual aggressor and type...

### [High-Frequency Financial Data for Public Randomness](https://arxiv.org/abs/2611.38999v1)
2026-11-28 · Silvia Onofri, Andrey Shternshis, Stefano Marmi, Jeremy Clark
> A randomness beacon provides cryptographic protocols with a publicly verifiable source of unbiased randomness for tasks such as selection, challenge generation, and auditing. Financial data is an attractive entropy source for such beacons because it is publicly observable, difficult to predict, and, in some markets, generated continuously. Prior work has characterized the entropy in daily stock cl...

### [Design an Algorithmic Stablecoin based on a Predictive PID Controller](https://arxiv.org/abs/2611.30982v1)
2026-11-23 · Yuqiao Zhao, Wai-Ki Ching, Chi-Wing Wong
> Cryptocurrencies issued based on blockchain technology have attracted increasing attention in recent years. However, their high volatility makes it difficult for them to become circulating currencies. This led to the creation of stablecoins. Existing stablecoins can be divided into three main categories: stablecoins pegged to fiat currencies, stablecoins collateralized by crypto assets, and algori...

### [Modeling Joint Tail Risk and Dependence for Cryptocurrencies via a Copula-Based Semiparametric Framework](https://arxiv.org/abs/2611.28524v1)
2026-11-21 · Cathy W. S. Chen, Takaaki Koike, Aaron E. P. Lin
> This study proposes a Bayesian copula-based bivariate semiparametric framework for jointly forecasting Value-at-Risk (VaR) and Expected Shortfall (ES) while modeling cross-asset tail dependence. The marginal dynamics are specified using four ES-CAViaR-type models, including extensions incorporating Rogers-Satchell and Garman-Klass volatility measures. To construct the copula inputs, we use the emp...

### [AllocFlow: End-to-End Portfolio Trading Action Generation from Raw Market Data](https://arxiv.org/abs/2611.19937v1)
2026-11-15 · Annan Wang, Yuchen Xie, Yu Cen, Leon Liangyu Chen
> Real-world portfolio management requires converting noisy market observations into coordinated, simultaneous allocations across multiple assets under shared capital constraints. Advances in forecasting models and alpha discovery help identify opportunities. However, traditional pipelines often decouple signal forecasting from portfolio construction, potentially misaligning learning with allocation...

### [Fine-Tuning an Order-Flow Foundation Model for Sub-Second Forecasting](https://arxiv.org/abs/2611.14117v1)
2026-11-10 · Fedor Shabashev
> Generative models have become the standard approach in language and vision. These models are typically pretrained first and then fine-tuned. Recent work demonstrates how to pretrain an autoregressive generative model on Level-3 order-flow data. However, to our knowledge, no one has fine-tuned such a model yet for downstream tasks. Here we first pretrain a 300M-parameter generative model on Level-3...

### [Deceleration without identification: testing a power-law trend in Bitcoin prices under persistent noise](https://arxiv.org/abs/2611.13962v1)
2026-11-10 · Carlos Baquero, Raquel Menezes
> Plotted against time since its first block on logarithmic axes, the price of Bitcoin lies close to a straight line, and a power law in time has been proposed as its long-run trend. A good fit is weak evidence: when deviations from a trend are as persistent as a random walk, regressions on time find trends and high $R^2$ where none exist. We first bound what fifteen years of weekly prices can revea...

### [Does a Trading Policy Need to Know What It Trades? Microstructure Invariance and Zero-Shot Transfer of Execution Policies](https://arxiv.org/abs/2611.08701v1)
2026-11-05 · Hieu Tran, Hong Yu
> Execution algorithms are calibrated asset by asset, because the queues, trade rates and bid-ask spreads they face differ by orders of magnitude across assets. For reinforcement learning this is zero-shot generalisation across contexts of very different scales, and microstructure invariance proposes a normalisation fixed by theory: measured in each asset's own units of time, size and price, markets...

### [Neural Realized Measures: Forecast-Supervised Intraday Aggregation for Volatility Forecasting](https://arxiv.org/abs/2611.07287v1)
2026-11-05 · Brian Sing Fan Chan, Jennifer So Kuen Chan
> High-frequency volatility forecasting typically separates measurement from prediction: intraday observations are first compressed into a daily realized measure using a fixed aggregation rule, and the resulting statistic is then passed to a forecasting model. This conventional pipeline therefore treats measure construction as forecast-agnostic preprocessing. We ask whether the aggregation stage its...

### [Hard to Fool: A Bounded LLM Research Loop for Quantitative Finance, and What Two Dozen Campaigns Found](https://arxiv.org/abs/2611.06607v1)
2026-11-04 · Henry Zhang
> Agentic research loops that let a language model propose a change, run a fixed experiment and keep whatever improves the metric work well in machine learning. In trading research the same loop is a machine for producing false discoveries: a backtest that "improves the metric" is, by default, overfit, look-ahead, a multiple-comparisons artifact, cost-free, or market drift wearing a strategy. We des...

### [How market volatility responds to a preceding price trend: a lag-resolved measurement in cryptocurrencies and equities](https://arxiv.org/abs/2611.04533v1)
2026-11-03 · Gulsah Bicki, Taylan Akdogan
> We quantify the response of market volatility to a preceding price trend as a function of lag at minute resolution. The asymmetry of the response is investigated. The sample consists of trades in three of the largest cryptocurrencies on a single exchange and in three large US stocks and the S&P 500 exchange-traded fund between 2020 and 2026. For the cryptocurrencies the asymmetry is positive, matc...

### [Sparse Autoencoders as Implicit Diversification Regularisers for Cross-Sectional Cryptocurrency Returns](https://arxiv.org/abs/2610.39205v1)
2026-10-29 · Weijia Han, Lisha Qu
> Factor models are central to asset pricing and portfolio construction, but neural factors are often difficult to interpret, and their effect on portfolio risk is unclear. A sparse autoencoder (SAE) may address both concerns by describing daily returns across many assets with only a few active features. We ask whether this sparse representation produces stable financial factors and better-diversifi...

### [Weekend Crypto Volatility and Monday Market Risk](https://arxiv.org/abs/2610.35702v1)
2026-10-26 · Pedram Ebadollahyvahed, Nneka Umeorah
> Cryptocurrencies trade continuously while major traditional markets close over the weekend. We examine whether weekend cryptocurrency volatility predicts Monday variance in equity, commodity and fixed-income markets. Using daily range-based variance measures for Bitcoin, Ether, XRP, the S&P 500, gold and a US Treasury ETF over 2017-2026, we augment heterogeneous autoregressive models with a common...

### [Market Regime-Based Multi-Asset Portfolio Optimization Using Nested Clustered Optimization for Tactical Asset Allocation](https://arxiv.org/abs/2610.27751v4)
2026-10-20 ·  Supriadi, Bambang Siswoyo
> We investigate the interaction between market regime detection and Nested Clustered Optimization (NCO) for tactical asset allocation across heterogeneous multi-asset portfolios. The central empirical question is whether conditioning the NCO pipeline, encompassing covariance estimation, hierarchical clustering, and weight allocation, on latent market states genuinely enhances risk-adjusted performa...

### [The Control Layer Behind Rule-Following Agents Trading Across Market Conditions](https://arxiv.org/abs/2610.26324v2)
2026-10-19 · Saad Naja, Nasser Odtallah, Jake Van-Praag, Sarah May
> Trading discipline often fails people. Our study tested whether four AI trading agents followed their strategies and risk rules. Offering traders the evidence and an agent evaluation toolkit to separate luck from following the rules, before giving agents meaningful autonomy or capital. Our study analysed 2,627 closed positions from 12 February to 27 August 2026 across the same asset universe and e...

### [Market Efficiency in a Changing Asset Population: Mobility, Entry, and Survival over Cryptocurrency's Full History](https://arxiv.org/abs/2610.23283v2)
2026-10-16 · Antonis Ballis, Christos Ioannidis
> Weak-form efficiency implies symmetry restrictions on the Markov chain governing movement across the cryptocurrency capitalisation distribution. We test them on the full listed population: 8,970 assets, 690 weekly cross-sections, 2013 to 2026, with entry, exit and survival observed rather than inferred. Symmetry is rejected in every era, but the asymmetry falls by seventy percent, and what converg...

### [Basis-Only Funding Is Not Dividend Fair: Settlement Design in Crypto Equity Perpetuals](https://arxiv.org/abs/2610.22839v1)
2026-10-16 · Donghwa Seo, Doohwi Cha, Seunghan Son, Juyeong Lee
> Crypto venues increasingly list perpetual futures on equities and other real-world assets (RWAs), which trade continuously yet reference dividend-paying stocks: a long equity perpetual marked to the ex-dividend cash price bears the ex-dividend drop without receiving the dividend. We ask whether the premium-index funding architecture these venues run -- funding set from the contemporaneous basis $e...

### [Agentic AI in Automated Markets](https://arxiv.org/abs/2610.22522v2)
2026-10-15 · Irene Aldridge, Lourenco Belleau-Bhowmik, James Chan, Josh Chang
> Automated markets increasingly host autonomous, learning trading agents and are powered by formulaic automated market makers (AMMs). We study how heterogeneous agent behavior shapes stress, risk-adjusted performance, liquidity, and volatility in these types of markets. Three behavioral archetypes are modeled as agentic reinforcement learning (RL) systems: a rational arbitrageur, a manipulator, and...

### [NEST: Stale-Robust Tokenized-Stock Measurement for a Crypto-Treasury LETF Stack](https://arxiv.org/abs/2610.21491v1)
2026-10-15 · Doohwi Cha, Minsuk Sung, Minjae Lee, Hyeonjun Yeo
> Tokenized equities trade while listed markets are closed, so their marks could improve off-hours measurement along layered exposures that link Bitcoin, crypto-treasury stocks, and leveraged ETFs. A token return and the next opening gap, however, share the price move from the previous close to the token mark, so part of their apparent fit is mechanical. We develop NEST, a stale-robust protocol that...

### [Common Signals, Spurious Cross-Excitation, and Identification in Multivariate Hawkes Processes](https://arxiv.org/abs/2610.19428v1)
2026-10-14 · Jiwon Jung, Kiseop Lee
> Multivariate Hawkes models are widely used to measure endogenous interactions in event data, but latent common signals can generate apparent excitation even without structural interaction. We characterize the resulting linear projection and construct stable, nonnegative Hawkes processes that share the mean intensity and Bartlett spectrum of common-signal models despite having different excitation ...

### [Asymmetric $q$-Gaussian Distributions from Tsallis Maximum Entropy](https://arxiv.org/abs/2610.16663v1)
2026-10-12 · Francesco Cesarone, Massimiliano Corradini, Nicolò Giunta, Serena Rocci
> Within the framework of non-extensive statistical mechanics, $q$-Gaussian distributions arise as maximum-entropy solutions of Tsallis entropy under suitable escort moment constraints. Although widely used in physics, biology, geology, finance, and related fields, standard $q$-Gaussians are intrinsically symmetric and cannot capture asymmetric fluctuations often observed in empirical data. We ask w...

### [Exchange Rate Determination for Cryptocurrency Mergers: A Formal Framework](https://arxiv.org/abs/2609.39264v1)
2026-09-30 · Massimiliano Sala, Daniela Visetti
> Many of the thousands of existing cryptocurrencies suffer from declining adoption, low liquidity and weak security, and merging two of them into a single ecosystem is a natural alternative to abandonment. No rigorous framework exists, however, for determining a fair exchange rate in such a merger. Unlike that of a corporation, the value of a cryptocurrency is driven by network effects, so the exch...

### [Loss Choice or Model Choice? The Role of Forecast Level in Cryptocurrency Volatility Forecasting](https://arxiv.org/abs/2609.27024v1)
2026-09-22 · Andrzej Tokajuk, Jarosław A. Chudziak
> Volatility forecasts play a central role in financial risk management because their overall level and day-to-day movements affect downstream decisions. Most studies compare forecasting models while keeping the training loss fixed. Yet losses emphasise different errors and can target different properties of future volatility, so raw comparisons may combine persistent forecast-level differences with...

### [Behavioral Prior Elicitation via LLM for Heterogeneous-Agent Bitcoin Flash-Crash Simulation](https://arxiv.org/abs/2611.03660v1)
2026-09-22 · Tran Phuong Linh Pham, Thi Minh Phuong Ngo, Phuong Thao Nguyen, Quang Minh Nguyen
> Bitcoin perpetual futures trade continuously with shallow liquidity and high price impact, making them prone to millisecond-scale flash crashes. Agent-based limit order book simulators are a natural tool for studying such events, but their behavioral parameters are usually hand-crafted or require full order book histories that are rarely available at scale. We propose a four-stage pipeline that co...

### [Asymptotic Invariance of Kelly Allocation Under Power-Law Asset Dynamics: Evidence from Bitcoin](https://arxiv.org/abs/2609.22612v1)
2026-09-18 · Ivan J. Vera-Marun
> We examine log-optimal portfolio allocation when the long-run price of an asset follows a power-law trajectory, $P(t)=At^α$, and its instantaneous return variance decays as $σ^2(t)=σ_0^2 t^{-2γ}$. Under a zero risk-free-rate benchmark, the continuous-time Kelly fraction scales as $K^\ast(t)=(α/σ_0^2)t^{2γ-1}$. Exact temporal invariance therefore occurs when $γ=1/2$, whereas deviations from this va...

### [Public Opinion as an Option: Leveraging Prediction Markets to Hedge Exposure to Spot Crypto Volatility](https://arxiv.org/abs/2609.14267v1)
2026-09-13 · Prashanth Bhaskara, Aadit Jerfy
> This paper proposes an investment strategy through resource allocation into Kalshi Crypto Event Contracts in order to effectively hedge exposure to spot asset volatility. Using Bitcoin as a proof of concept, we treat corresponding Kalshi markets on the asset's future price as option contracts, and through construction of different portfolio allocations present a framework for which event contracts...

### [Historical Reflections on Interest Rates and the Emergence of the Yield Curve](https://arxiv.org/abs/2609.07958v1)
2026-09-07 · Olivier Guéant
> This text grew out of a historical introduction initially written for a study of interest rates in cryptocurrency markets. The difficulty of defining a term structure for a currency without a conventional bond market led naturally to a more fundamental question: under what historical conditions does a yield curve become observable at all? Credit existed long before modern money, and interest-beari...

### [Measuring DeFi Risk](https://arxiv.org/abs/2609.07902v1)
2026-09-07 · Jeremy Bertomeu, Xiumin Martin, Ibrahima Sall
> Decentralized finance (DeFi) lending has grown from nonexistent in 2017 to nearly 40 billion US Dollars in deposited funds in May 2022. Using cryptocurrency as collateral, the platforms match speculative margin trading with yield-seeking depositors lending coins pegged to the dollar (stable coins). Depositors receive claims guaranteed by a basket of collateral, akin to new stable coins. We develop...

### [Asymmetric Long-Memory GARCH: Sign-Dependent Kernel Injection in a Two-Dimensional Markov Chain](https://arxiv.org/abs/2609.06422v1)
2026-09-06 · Kennedy Titus Kayaki, Kyungsub Lee
> We introduce ALM-GARCH, an asymmetric long-memory GARCH model in which positive and negative innovations enter conditional variance with different injection amplitudes and kernel offsets. These departures define testable level and memory channels relative to a nested symmetric benchmark. Positive Harris recurrence holds for interior configurations under a Foster-Lyapunov condition. Across five equ...

### [Artificial Intelligence in Equity and Crypto Markets: Progress, Profitability Evidence, and the Limits of Automated Investing](https://arxiv.org/abs/2609.04917v1)
2026-09-04 · Linsen Zhu, Mengqing Cai
> Artificial intelligence (AI) now supports investment workflows from data and prediction through research, portfolios, execution, and tool use. Technical capability, however, is not evidence of investment profitability. This critical state-of-the-art review examines public research available through 31 August 2026 on listed equities, exchange-traded funds, centralized crypto spot, perpetual futures...

### [Quantum Circuit Learning for Volatility Modeling: Multifractal Analysis of Realized Volatility Time Series](https://arxiv.org/abs/2609.04569v1)
2026-09-03 · Tetsuya Takaishi
> Herein, we propose a quantum circuit learning framework for modeling the realized volatility (RV) of Bitcoin and investigate the statistical properties of the predicted time series through multifractal analysis. Unlike conventional GARCH-type models, which require a pre-specified functional form for the volatility process, a parameterized quantum circuit directly approximates the volatility functi...

### [Pricing and Calibration of Bitcoin Inverse Options via the Rough Bergomi Model](https://arxiv.org/abs/2608.27575v1)
2026-08-27 · Riccardo Caruso
> Bitcoin inverse options, traded on the Deribit exchange and settled in the underlying cryptocurrency rather than in fiat currency, combine extreme and genuinely rough volatility dynamics with a non-linear, currency-dependent payoff structure. This paper develops and empirically validates a pricing and calibration framework for these instruments based on the rough Bergomi (rBergomi) model of Bayer,...

### [The Loop-Gain Matrix: Coupled Rebalancing Feedback and the Blind Spots of Scalar Stability Monitoring](https://arxiv.org/abs/2608.22768v1)
2026-08-24 · Jihwan Woo
> The stability of markets hosting leveraged exchange-traded products is governed not by any single product's loop gain but by the spectral radius of a loop-gain matrix, and scalar per-product monitoring underestimates system feedback by construction. Recent work measures the self-reinforcement of a leveraged fund's daily close rebalancing through a scalar loop gain and treats cross-asset spillovers...

### [Short-horizon mean reversion in cryptocurrency markets: a matched cross-market measurement](https://arxiv.org/abs/2608.21888v1)
2026-08-22 · Nadav A. Kitron, Jonathan M. Wengrowicz
> At 15-minute horizons, directional mean reversion is far stronger and more pervasive in cryptocurrency markets than in US equities: scored under one matched, strictly out-of-sample protocol, 90% of 183 Binance pairs carry significant directional reversal against 2.7% of 187 US stocks and ETFs, in every focal coin-year since 2021. The signal lives in signs, not magnitudes: lag-one return autocorrel...

### [Universality and Heterogeneity of Stylized Facts in Cryptocurrency and Equity Markets](https://arxiv.org/abs/2608.10852v2)
2026-08-11 · Jaesung Kim, Changhee Cho, Jae Woo Lee
> This study investigates whether the macroscopic statistical maturity of cryptocurrencies implies dynamical equivalence with an equity-market benchmark. We analyze one-minute data (2020--2025) for Bitcoin, Ethereum, XRP, and E-mini S\&P~500 futures using the Complexity--Entropy Causality Plane (CECP) and directed horizontal visibility graphs (DHVG). While conventional stylized facts overlap across ...

### [The Triadic Stress Index in Financial Markets](https://arxiv.org/abs/2608.10788v1)
2026-08-11 · Alberto Acedo
> The Triadic Stress Index (TSI) takes a network index whose four factors were first observed in soil microbiome co-occurrence networks and applies it, without alteration, to the correlation network of financial assets. We test it on five markets spanning 2006-2026 (equities including banking crises and the AI sector, cryptocurrencies, commodities, foreign exchange and sovereign debt), against three...

### [When Cross-Venue Agreement Is Not Price Discovery: Disclosure Frontiers for 24/7 Equity-Perpetual Oracles](https://arxiv.org/abs/2608.09188v1)
2026-08-10 · Donghwa Seo, Doohwi Cha, Seunghan Son, Juyeong Lee
> Crypto-listed equity perpetuals trade while the primary cash market is closed, yet still need a mark for margin, funding, and liquidation. We model the closed-window mark as the fixed point of an oracle operator with two blocks: external anchoring and self/peer derivative reference. From marks and proxies alone the two are observationally equivalent: every reduced form admits infinitely many topol...

### [Measuring the engine of a liquidation cascade: subcritical branching inside a first-order transition](https://arxiv.org/abs/2608.03616v1)
2026-08-04 · Ramon Marc Garcia Seuma
> We study seven major crypto-perpetual liquidation cascades (2022-2025), and in the largest of them we can watch the mechanism directly. From the on-chain fill log of a fully transparent venue we measure the branching ratio of that event -- the October 2025 crash, the largest on record -- in flight, with both of its factors observed and no free constants. It ran deeply subcritical: the structural r...

### [Methodology for Modelling Token Economies and Performing Event Impact Analysis with DeTEcT](https://arxiv.org/abs/2608.02475v1)
2026-08-03 · Rem Sadykhov, Geoffrey Goodell, Philip Treleaven
> The objective of this paper is to provide a methodology for applying the DeTEcT framework to modelling token economies, to formalise the configuration of the simulation environment, and to introduce an event analysis framework. A token economy is an economic system that has a unique mechanism for controlling its monetary supply, and a medium, in the form of a token or currency, for the valuation o...

### [Bootstrapping autoregressive duration models](https://arxiv.org/abs/2607.28294v2)
2026-07-30 · Giuseppe Cavaliere, Anders Rahbek, Frederik Vilandt
> This paper develops bootstrap methods for likelihood-based inference in autoregressive conditional duration (ACD) models, where the sample size is endogenously determined by durations observed over a fixed time span. This feature fundamentally shapes the asymptotic framework, particularly so when the durations do not have finite expectation. Building on recent limit theory for heavy-tailed and int...

Back to [[Feed]]
