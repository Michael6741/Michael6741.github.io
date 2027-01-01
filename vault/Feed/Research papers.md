---
type: feed
tags: [feed, research]
---
# Research papers

The newest papers on trading and markets from [arXiv](https://arxiv.org) (quantitative finance), gathered automatically twice a day. Each one links to the idea it studies, so the concept notes (and the agents that use them) can find it. Worth a look when an idea could be tested: add it to the [[Ideas inbox]].

Careful: a paper's backtest isn't proof. Most published trading results fade out of sample ([[Overfitting]], [[Lesson - Great backtests can be fake]]).

## Stocks
### [The Price of Protection Against Adverse Residual Correlations](https://arxiv.org/abs/2612.47527v1)
2026-12-30 · William S. Smyth
> Our study concerns a manager who has been asked to protect a minimum-variance portfolio against correlations that prove worse than estimated. Protection means a reduction in worst-case variance, where the worst case keeps each asset's variance and its covariance with an index of the same assets and lets the remaining (residual) correlations turn as adverse as possible. Worst-case variance is defin...

### [A Sign-Guided Lasso for Multi-Response Regression with Correlated Predictors](https://arxiv.org/abs/2612.42943v1)
2026-12-26 · Artur Sepp · about [[Backtesting]]
> We develop the sign-guided Lasso for multi-response regression of asset returns on correlated factors in short samples. A gate pools the multi-factor evidence on each loading across a learned asset cluster. It imposes the pooled sign where that evidence is strong and a zero where it is weak, and a sparse-group Lasso refits the loadings under these restrictions. We establish when each restriction h...

### [Maximum-Likelihood Value: A Currency-Independent Standard of Value from Relative Market Prices](https://arxiv.org/abs/2612.40219v1)
2026-12-24 · Tomonori Kanno
> We propose a neutral measure of value derived from market prices as a candidate financial anchor for international valuation. Market prices reveal exchange ratios but leave open how to compare values across dates. We model changes in exchange value and select the most likely changes consistent with observed prices. Starting from geometric normalization, we derive Maximum-Likelihood Value (MLV) by ...

### [How Fair Can Auto-Deleveraging Be Without Increasing Risk?](https://arxiv.org/abs/2612.40535v1)
2026-12-24 · Pranay Anchuri
> Perpetual futures let traders go long or short on an asset by posting equity against a position. When the price moves faster than an exchange can liquidate losing positions, the exchange forcibly closes winning positions to cover the losses. This is called auto-deleveraging. The exchange must decide which accounts to cut, by how much, and how fair the cuts are. Campbell et al. showed how to cut po...

### [Online Queue-Position Estimation from Level-2 Order Books Using Level-3 Supervision](https://arxiv.org/abs/2612.36065v1)
2026-12-22 · Nick Firoozye, Philip Treleaven · about [[Market regime]] · [[Backtesting]]
> Passive limit-order execution depends on the volume resting ahead in the price-level queue, which is exact in order-by-order (Level-3, L3) feeds but unobservable in aggregated depth-by-price (Level-2, L2) feeds. Existing L2 backtesters and execution engines either assume fixed heuristics based on queue fraction or ignore cancellations altogether. We cast L2 queue-position tracking as an online est...

### [Financial Contagion Dynamics: An Effective-Network Susceptible-Infected Model](https://arxiv.org/abs/2612.35397v1)
2026-12-21 · Ixandra Achitouv, Theodore Farmachidi
> Financial markets are complex systems in which interactions between assets can facilitate the propagation of financial stress. Understanding how such interactions shape contagion dynamics remains a central challenge in assessing systemic risk. Here, we investigate financial stress propagation at the level of individual stocks using an empirical interaction network constructed from intraday financi...

### [How Much Do You Earn as a Stock Trader? Investment Performance, Trading Costs, and the Implicit Wage of Individual Investors](https://arxiv.org/abs/2612.31948v1)
2026-12-19 · Honggao Cao · about [[Trading costs]]
> People who trade their own stocks supply both the capital and the labor. How much do they earn for the work? We compare what an investor ends up with after expenses with what she would have had by leaving her investments alone. Dividing the difference by the additional hours spent on trading gives her implicit hourly wage. Published studies using brokerage records can compare investment outcomes, ...

### [Building AI Agents for Nonstationary Environments in Finance and Beyond](https://arxiv.org/abs/2612.30728v1)
2026-12-18 · Irene Aldridge
> Many systems that learn to make a sequence of decisions by trial and error are built on the assumption that the world they act in does not change over time. Real data, such as stock market prices, routinely break this assumption. A common view is that a learner facing a changing world should update its beliefs as quickly as possible. We show that this view is incomplete: the right choice depends o...

### [Probabilistic mid-price forecasting with relative order book representations](https://arxiv.org/abs/2612.21695v1)
2026-12-14 · Peiguang Zhang, Heping Fang, Peng Yang · about [[Market regime]]
> Probabilistic mid-price forecasting guides liquidity provision, yet differing price scales, depth, and static-quote rates complicate calibration across stocks. Existing workflows either leak unit mismatch or collapse spreads under adaptive scaling, while models entangle coordinates with bilateral history. To separate both effects, the Relative-state Limit Order Book predictor (RelaLOB) pairs relat...

### [LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction](https://arxiv.org/abs/2612.23417v1)
2026-12-14 · Namhyoung Kim, Jiwon Park, Yosep Na, Jae Wook Song · about [[Factor investing]] · [[Sharpe ratio]]
> Modern neural architectures improve cross-sectional stock-return prediction, but their latent representations lack stable financial identities across stocks and dates. We propose LEXICON, an interpretable factor model in which prediction and explanation share one computation path. LEXICON comprises: (i) a frozen anchor dictionary of atomic financial concepts, expressed as natural-language proposit...

### [Asymmetric Information-Based Stock Trading Statistical Modeling and Data Analysis: An Information Transmission Approach](https://arxiv.org/abs/2612.16128v1)
2026-12-10 · Yuan Zhao, Atah Abdi, Ali Abdi
> Informed trading, where some participants act on private information unavailable to others, creates information asymmetries that undermine fairness in financial markets. Several models have been developed to estimate the probability of informed trading (PIN) from trading data. While PIN quantifies the fraction of trades based on private information, it does not offer detailed insights on daily inf...

### [Performance as a Path: Function-on-Scalar and Scalar-on-Function Regression for Comparing Trading-Strategy Backtest Paths](https://arxiv.org/abs/2612.13072v1)
2026-12-08 · Krzysztof Ozimek · about [[Drawdown]] · [[Backtesting]]
> Standard - or more modern, probabilistic - strategy evaluation compresses an entire backtest into a handful of scalar statistics (performance measures), or random variables built around them, discarding information about a strategy's own performance trajectory, and about how two strategies' performance paths co-evolve conditionally on a scalar- or path-valued regressor. This paper introduces a pat...

### [Learning tilt intensity and direction in end-to-end portfolio optimization with dual-space governance](https://arxiv.org/abs/2612.12578v1)
2026-12-08 · Huijia Wang, Angelos Stefanidis, Zhengyong Jiang, Jionglong Su · about [[Sharpe ratio]]
> End-to-end portfolio optimization trains on a decision loss, so training should decide a portfolio's tilt intensity and direction. The former is how far it tilts from reference weights; the latter, which stocks it overweights. However, if the network outputs only a return signal, which the allocation layer standardizes across stocks with fixed scaling, training cannot set either directly. We show ...

### [Semantic Dispersion in Earnings Conference Calls and Stock Market Reactions](https://arxiv.org/abs/2612.14020v1)
2026-12-08 · Pierpaolo Luchetti, Roy Cerqueti
> Earnings conference calls are an important channel through which firms can reduce information asymmetry between managers and investors. However, managers may not always use these calls to provide a clear and transparent representation of the firm's current situation, particularly when disclosing unfavorable news. In this context, not only the content of the information disclosed matters, but also ...

### [Forecasting Index Rebalancing with Private Inventories](https://arxiv.org/abs/2612.11507v1)
2026-12-07 · Khizar Qureshi, Jose Blanchet
> Index rebalancing changes the stocks in an index or their weights. In turn, funds that track it trade after the change announcement. These changes give traders a chance to profit by getting ahead of the funds. Consider two traders who trade twice and then must close their positions. Each knows its own initial holdings but learns about its rival's from observed orders. Public forecasts of index mem...

### [Fractional distributions and polynomially tilted stable law](https://arxiv.org/abs/2612.12082v1)
2026-12-07 · Stephen H. Lihn · about [[Market regime]]
> Fractional distribution families can be organized around the polynomially tilted positive stable variable. We give an explicit parameter mapping for fractional gamma and fractional chi variables, relating degrees of freedom to the polynomial tilt exponent. A reciprocal transformation yields the characteristic branch with negative degrees of freedom. Under a joint parameter limit in which the magni...

### [Diffusion of the correlation matrix of stock returns: empirical patterns and a model driven by the volatility of risk factors](https://arxiv.org/abs/2612.04096v1)
2026-12-02 · Sebastien Valeyre · about [[Volatility]]
> Measuring how the correlation matrix of stock returns changes over time is difficult, because the changes of the true matrix are hidden by measurement noise. We use five minute returns and reduce the matrix of 500 stocks to 23 market-neutral risk factors built from financial information, which makes it possible to measure the increments of the matrix. We characterise them by two patterns: the grow...

### [Diffusion of the correlation matrix of stock returns: empirical patterns and a model driven by the volatility of risk factors](https://arxiv.org/abs/2612.04096v2)
2026-12-02 · Sebastien Valeyre · about [[Volatility]]
> Measuring how the correlation matrix of stock returns changes over time is difficult, because the changes of the true matrix are hidden by measurement noise. We use five minute returns and reduce the matrix of 500 stocks to 23 market-neutral risk factors built from financial information, which makes it possible to measure the increments of the matrix. We characterise them by two patterns: the grow...

### [Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning?](https://arxiv.org/abs/2612.02021v1)
2026-12-01 · Christian Abou Hamad, Dorian Delacour, Theodore Gourgues-Nassans, Carl Handouka
> End-to-end portfolio learning trains a covariance model directly on the realized risk of the portfolio it produces. When an investor cannot sell short, it feels natural to train with the same long-only optimizer used in practice. We test whether this alignment actually helps or whether forbidding short sales instead blocks the learning signal. Because a long-only minimum-variance portfolio holds o...

### [Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning?](https://arxiv.org/abs/2612.02021v2)
2026-12-01 · Christian Abou Hamad, Dorian Delacour, Theodore Gourgues-Nassans, Carl Handouka
> End-to-end portfolio learning trains a covariance model directly on the realized risk of the portfolio it produces. When an investor cannot sell short, it feels natural to place a long-only optimizer inside the training loop so the model learns from the exact rule it will face in practice. We test whether this alignment actually helps or whether forbidding short sales instead blocks the learning s...

### [Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning?](https://arxiv.org/abs/2612.02021v3)
2026-12-01 · Christian Abou Hamad, Dorian Delacour, Theodore Gourgues-Nassans, Carl Handouka
> End-to-end portfolio learning trains a covariance model directly on the realized risk of the portfolio it produces. When an investor cannot sell short, it feels natural to place a long-only optimizer inside the training loop to match the mandate. We test whether this alignment helps or whether forbidding short sales blocks the learning signal. Because a long-only minimum-variance portfolio holds f...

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

### [Portfolio Optimisation with Causal Networks](https://arxiv.org/abs/2611.39911v2)
2026-11-29 · Joshua Muthu · about [[Risk parity]] · [[Sharpe ratio]]
> Hierarchical portfolio allocators typically take the return correlation matrix as their input, but correlation carries no notion of direction or causality. Causal discovery algorithms supply this as a directed acyclic graph (DAG), which can be decomposed into a skeleton (which assets are linked) and edge orientations (which assets affect which). This paper asks whether replacing the correlation ma...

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

### [Cleaning correlation matrices with external information: a review and the Maximum Variance estimator](https://arxiv.org/abs/2611.30843v5)
2026-11-23 · Sébastien Valeyre · about [[Factor investing]] · [[Risk parity]] · [[Sharpe ratio]]
> Rotationally invariant estimators clean the eigenvalues of an empirical correlation matrix but keep its noisy eigenvectors. The Maximum Variance (MaxVar) estimator corrects the eigenvectors with external information: the leading eigenvectors are restricted to linear combinations of the maximum variance portfolios of predefined groups of assets, and the rest of the spectrum is replaced by a single ...

### [Can AI Reduce Risk in Anticipatory Medium-Term Quantitative Trading?](https://arxiv.org/abs/2612.08107v1)
2026-11-23 · Yue Deng · about [[Drawdown]]
> Anticipatory trading aims to buy or sell stocks near potential price turning points to maximize returns or minimize losses in the future, while medium-term holding periods help reduce exposure to unexpected market shocks through timely profit-taking and stop-loss, with lower execution costs than high-frequency trading. However, anticipatory trading is usually riskier because stock prices may conti...

### [Trust and Lottery-Related Anomalies](https://arxiv.org/abs/2611.27020v1)
2026-11-20 · Reza Bradrania, Ya Gao
> We examine whether social trust shapes the pricing of lottery-like stocks by influencing investors' beliefs regarding optimistic information associated with extreme future payoffs. We argue that higher social trust reduces investors' skepticism toward optimistic information associated with extreme future payoffs, increasing demand for lottery-type stocks and leading to overpricing and lower subseq...

### [Novel Physics-Inspired Trading Signals from OHLCV Data: Acceleration, Relative Rebound, Critical Slowing, Consensus, and Volume Propulsion](https://arxiv.org/abs/2612.08094v1)
2026-11-20 · Wei Hao Khoong · about [[Drawdown]] · [[Sharpe ratio]]
> This paper defines six causal, long-only trading rules from OHLCV bars, adapting ideas from mechanics, stochastic dynamics, critical transitions, statistical physics, and volume-mediated price models. The rules are Candle Acceleration; an acceleration-gap adaptation of the coefficient-of-restitution (COR) dip indicator; Oscillator Well; Critical Slowing; Spin Consensus; and Volume Propulsion. Each...

## Crypto
### [The Cost of Waiting When Mean Reversion Fails to Pay What Investors Capture after Execution and Costs](https://arxiv.org/abs/2612.49486v1)
2026-12-30 · Ajay Kumar Verma, Shravya Barkam · about [[Mean reversion]] · [[Trading costs]]
> A pairs trade buys one of two similar assets when it appears undervalued and sells the other. It earns a profit if the gap between their prices closes, a movement known as mean reversion. This paper examines how much of such a recovery an investor can retain after delayed execution and trading costs. We apply one trading rule to more than one hundred pairs of exchange-traded funds and cryptocurren...

### [What Backtests Cannot See](https://arxiv.org/abs/2612.43535v1)
2026-12-27 · Marcell Molnár · about [[Volatility]] · [[Backtesting]] · [[Trading costs]]
> Can a backtest show whether indirect links in a financial network are worth trading? We prove a limit for comparisons of risk- and cost-adjusted performance. In a network model with quadratic trading costs, the signal-to-noise ratio of the comparison between a truncated signal and the full one is at most proportional to the square root of the utility lost by truncation. A sharp version covers ever...

### [Store of Value or Settlement Asset? Stablecoin Use Among Highly Active Ethereum Wallets](https://arxiv.org/abs/2612.39882v1)
2026-12-23 · Benjamin Gillen, Gourab Mukherjee, Austin Pollok
> We consider the use of dollar-denominated stablecoins as settlement assets and stores of value. Financial intermediaries that settle transactions require sufficient liquidity to meet payment obligations, whereas those holding stablecoins for customers must safeguard the assets entrusted to them. Distinguishing between these uses is difficult, as blockchain records provide limited information about...

### [Parameter Selection for Topological Data Analysis of Financial Market Instabilities](https://arxiv.org/abs/2612.31824v1)
2026-12-19 · Gustavo Didier, Marian Gidea, Ruslan Gokhman
> We further develop an existing Topological Data Analysis (TDA) method to detect early warning signals of financial market instabilities in time-series. Specifically, we introduce a new procedure for selecting suitable values for two parameters of the TDA method, namely the time delay used to embed the time series in a high-dimensional space and the size of the sliding window applied to the time se...

### [Multi-Period Portfolio Optimization via Spatio-Temporal Graph Attention Networks for Tactical Wealth Accumulation](https://arxiv.org/abs/2612.19974v1)
2026-12-12 ·  Supriadi · about [[Drawdown]] · [[Sharpe ratio]]
> Conventional graph-enhanced and hierarchical portfolio optimizers operate primarily in a myopic, single-period, self-financing setting that ignores ongoing investor cash inflows, remaining horizons, and trajectory-level wealth targets. Consequently, strategies tuned solely for next-period variance or Sharpe ratios often face compounding drag in bull markets or sequence-of-returns vulnerability nea...

### [What Can Machine Learning Learn About Bitcoin's Next-Day Direction?](https://arxiv.org/abs/2612.18797v1)
2026-12-11 · Wirachapong Suwanphibun, Shivesh Prakash, Xin Yang Soo · about [[Momentum]] · [[Volatility]]
> We forecast the sign of Bitcoin's next-24-hour return every hour, using 25 causal price, volatility and order-flow features from Binance spot data. We compare 20 supervised learners from eight families: penalised logistic regression, discriminant analysis, nearest neighbours, linear and kernel SVMs, a single tree, bagged and boosted trees, multilayer perceptrons and a GRU. We also include AR, Kalm...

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

### [Yield, Exit Liquidity and Looping in Tokenised Real-World-Asset Funds: A Stock-Flow Simulation of Seventeen Funds on Solana Lending Venues](https://arxiv.org/abs/2612.31416v1)
2026-11-02 · Stylianos Kampakis, Linas Stankevičius · about [[Volatility]] · [[On-chain data]]
> Tokenisation lets investors trade fund shares on a blockchain at any hour, but the loans, receivables and bills inside those funds still take days or months to turn into cash. On Solana, many of these tokens are also posted as collateral and borrowed against, so a fund can be held partly by leveraged investors who may need to unwind at once. This paper asks what each fund really pays for its risks...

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

### [PEG-Bench: Auditing Predictive Rankings Against Post-Cost Performance](https://arxiv.org/abs/2612.23048v1)
2026-10-13 · Ke Wang, Yangyang Liang
> Forecasting leaderboards rank predictive performance, but model selection for cost-bearing decisions also depends on how predictions become actions. We introduce PEG-Bench, a protocol that compares predictive rankings with post-cost proxy performance and evaluates action mappings while holding forecasts fixed. We study 90 days of cryptocurrency limit-order-book data from two assets and two venues,...

### [Asymmetric $q$-Gaussian Distributions from Tsallis Maximum Entropy](https://arxiv.org/abs/2610.16663v1)
2026-10-12 · Francesco Cesarone, Massimiliano Corradini, Nicolò Giunta, Serena Rocci
> Within the framework of non-extensive statistical mechanics, $q$-Gaussian distributions arise as maximum-entropy solutions of Tsallis entropy under suitable escort moment constraints. Although widely used in physics, biology, geology, finance, and related fields, standard $q$-Gaussians are intrinsically symmetric and cannot capture asymmetric fluctuations often observed in empirical data. We ask w...

### [Public warnings elicit little precaution against Bitcoin's quantum vulnerability](https://arxiv.org/abs/2612.23015v1)
2026-10-07 · Yulin Liu · about [[On-chain data]]
> Many major risks require large numbers of individuals to act on their own before disaster strikes, yet whether warnings lead to action is hard to observe directly. Once a quantum computer can break Bitcoin's signatures, coins whose public keys are already on the ledger can be stolen. As of September 2026 about 7.16 million coins, 36% of the supply, were in this position, while moving them to a new...

### [Implementing Topological Data Analysis to Optimize Forecasting of Short-Horizon Volatility in High Frequency Cryptocurrency Markets](https://arxiv.org/abs/2612.19077v1)
2026-10-06 · Matt Koffman · about [[Volatility]] · [[Market regime]]
> This paper builds upon the novel introduction of Topological Data Analysis as a feature in machine learning models used to trade equities. Specifically, we aim to improve upon current industry-standard realized-volatility models within high-frequency cryptocurrency markets. We do this by adding various topological features derived from persistent homology, in an aim to improve forecasting performa...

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

Back to [[Feed]]
