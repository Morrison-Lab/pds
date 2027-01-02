# Probability for Data Science

Code

Published

Last modified: 2027-01-02 04:28:31 (PST)

# Welcome

Probability theory is the branch of mathematics concerned with formalizing and quantifying uncertainty. It is the foundation on which statistical inference is built: before we can reason about what data tell us about the world, we need a precise language for describing random phenomena.

These notes collect the probability that data science courses assume. Some key results are listed here, organized by topic:

- [Notation](notation.llms.md)
- [Probability basics](probability-basics.llms.md): [sample spaces](probability-basics.llms.md#def-sample-space) and [events](probability-basics.llms.md#def-event), probability [axioms](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-axiom), [conditional probability](probability-basics.llms.md#def-conditional-prob), and Bayes’ [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem)
- [Random variables](random-variables.llms.md): [probability mass functions](random-variables.llms.md#def-pmf), [probability density functions](random-variables.llms.md#def-pdf), and the [Gaussian](random-variables.llms.md#def-normal) and [exponential distributions](random-variables.llms.md#def-exponential)
- [Cumulative distributions and quantiles](cumulative-distributions.llms.md): [CDFs](cumulative-distributions.llms.md#def-cdf), [quantile functions](cumulative-distributions.llms.md#def-quantile-function), and [densities](random-variables.llms.md#def-pdf) from CDFs
- [Functions of a random variable](transformations.llms.md): the [density of an increasing or decreasing function](transformations.llms.md#thm-density-monotone-function), and the [density of a linear function](transformations.llms.md#cor-density-linear-function)
- [Absolute continuity](absolute-continuity.llms.md): the [fundamental theorem of Lebesgue integral calculus](absolute-continuity.llms.md#thm-lebesgue-ftc), and [densities from absolutely continuous CDFs](absolute-continuity.llms.md#cor-cdf-absolutely-continuous)
- [Joint and conditional distributions](joint-conditional.llms.md): [joint](joint-conditional.llms.md#def-joint-distribution), [marginal](joint-conditional.llms.md#def-marginal), and [conditional](joint-conditional.llms.md#def-cond-distribution) distributions
- [Survival and hazard functions](survival-hazard.llms.md): [survival](survival-hazard.llms.md#def-surv-fn), [hazard](survival-hazard.llms.md#def-hazard), and [cumulative hazard functions](survival-hazard.llms.md#def-cuhaz)
- [Independence](independence.llms.md): independence, [conditional independence](independence.llms.md#def-cind), and (conditionally) [IID](independence.llms.md#def-iid) random variables
- [Markov chains](markov-chains.llms.md): the [definition](markov-chains.llms.md#def-markov-chain), the [transition matrix](markov-chains.llms.md#def-transition-matrix), and [stationary distributions](markov-chains.llms.md#def-stationary-distribution)
- [Expectation](expectation.llms.md): expectation, LOTUS, and linearity, with the [comparison of two expectations](expectation.llms.md#thm-expectation-monotone) and an [outcome at or below the mean](expectation.llms.md#thm-outcome-at-most-mean)
- [Jensen’s inequality](jensens-inequality.llms.md): the [inequality](jensens-inequality.llms.md#thm-jensen-expectation) for a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) of a random variable, and [when its two sides are equal](jensens-inequality.llms.md#thm-jensen-equality)
- [Conditional expectation](conditional-expectation.llms.md): the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) given a value, the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function), and their properties
- [Fubini–Tonelli for expectations](fubini-tonelli.llms.md): the Fubini–Tonelli theorem, the law of iterated expectations, the [expectation of an infinite sum](fubini-tonelli.llms.md#thm-expectation-infinite-sum), and expectations of time-to-event variables and [counts](fubini-tonelli.llms.md#thm-mean-tail-sum)
- [Martingales](martingales.llms.md): the [definition](martingales.llms.md#def-martingale), its [constant mean](martingales.llms.md#thm-martingale-mean), the [Doob martingale](martingales.llms.md#def-doob-martingale) of a variable, the [optional stopping theorem](martingales.llms.md#thm-optional-stopping), [Ville’s inequality](martingales.llms.md#thm-ville), and [Wald’s identity](martingales.llms.md#thm-wald)
- [Random walks](random-walks.llms.md): the [definition](random-walks.llms.md#def-random-walk), [which of two levels](random-walks.llms.md#thm-fair-walk-levels) it reaches first, [how long that takes](random-walks.llms.md#thm-fair-walk-time), and the probability that it [ever reaches a level](random-walks.llms.md#thm-unfair-walk-reaches)
- [Surprisal and entropy](entropy.llms.md): [surprisal](entropy.llms.md#def-surprisal) and [entropy](entropy.llms.md#def-entropy)
- [Cross-entropy and Kullback-Leibler divergence](cross-entropy.llms.md): [cross-entropy](cross-entropy.llms.md#def-cross-entropy) and [KL divergence](cross-entropy.llms.md#def-kl-divergence)
- [Divergences](divergences.llms.md): [Jensen-Shannon divergence](divergences.llms.md#def-js-divergence) and [total variation distance](divergences.llms.md#def-tv-distance)
- [Couplings and the Wasserstein distance](wasserstein-distance.llms.md): [couplings](wasserstein-distance.llms.md#def-coupling), [how often two linked variables must differ](wasserstein-distance.llms.md#thm-maximal-coupling), and the [Wasserstein distance](wasserstein-distance.llms.md#def-wasserstein-distance)
- [Deviations and variance](variance-covariance.llms.md): [deviations](variance-covariance.llms.md#def-deviation), [variance](variance-covariance.llms.md#def-variance), and [conditional variance](variance-covariance.llms.md#def-cond-variance)
- [Covariance and correlation](covariance.llms.md): [covariance](covariance.llms.md#def-cov), [correlation](covariance.llms.md#def-correlation), and [conditional covariance](covariance.llms.md#def-cond-cov)
- [Covariance matrices](covariance-matrix.llms.md): the [covariance matrix](covariance-matrix.llms.md#def-cov-vec-x) of a [random vector](random-vectors.llms.md#def-random-vector) and its [inverse](covariance-matrix.llms.md#def-precision-matrix), and the [Cauchy-Schwarz inequality](covariance-matrix.llms.md#thm-cauchy-schwarz-expectation)
- [Moments](moments.llms.md): [moments](moments.llms.md#def-moment) and [moment generating functions](moments.llms.md#def-mgf)
- [Loss and risk](loss-risk.llms.md): [loss functions](loss-risk.llms.md#def-loss-function), [risk](loss-risk.llms.md#def-risk), the [best predictor](loss-risk.llms.md#thm-best-predictor), and [irreducible risk](loss-risk.llms.md#def-irreducible-risk)
- [Additive noise](noise-models.llms.md): the [additive noise decomposition](noise-models.llms.md#def-additive-noise-decomposition), the [distribution of the noise](noise-models.llms.md#thm-noise-distribution-shift), and the [second moment of noise plus a random variable](noise-models.llms.md#thm-second-moment-noise-sum)
- [Zero-one loss](zero-one-loss.llms.md): the [definition](zero-one-loss.llms.md#def-zero-one-loss) and [its risk](zero-one-loss.llms.md#thm-zero-one-risk)
- [Key distributions](distributions.llms.md): the [Bernoulli distribution](random-variables.llms.md#def-bernoulli), [binomial distribution](distributions.llms.md#def-binomial), [Poisson distribution](distributions.llms.md#def-poisson), [Laplace distribution](distributions.llms.md#def-laplace), [gamma distribution](distributions.llms.md#def-gamma), and [Weibull distribution](distributions.llms.md#def-weibull)
- [Categorical and multinomial distributions](categorical-multinomial.llms.md): the [categorical](categorical-multinomial.llms.md#def-categorical-dist) and [multinomial](categorical-multinomial.llms.md#def-multinomial-dist) distributions, and the [covariance of two counts](categorical-multinomial.llms.md#thm-multinomial-covariance)
- [Geometric distribution](geometric-distribution.llms.md): the [definition](geometric-distribution.llms.md#def-geometric-dist), its [memoryless property](geometric-distribution.llms.md#thm-geometric-memoryless), its [mean](geometric-distribution.llms.md#thm-geometric-mean), and its [entropy](geometric-distribution.llms.md#thm-geometric-entropy)
- [Beta distribution](beta-distribution.llms.md): the [definition](beta-distribution.llms.md#def-beta-dist), its [mean](beta-distribution.llms.md#thm-beta-mean), and its [variance](beta-distribution.llms.md#thm-beta-variance), with the [rule of succession](beta-distribution.llms.md#thm-rule-of-succession) for coin tosses
- [Dirichlet distribution](dirichlet-distribution.llms.md): the [definition](dirichlet-distribution.llms.md#def-dirichlet-dist), the [beta distribution of one variable](dirichlet-distribution.llms.md#thm-dirichlet-marginal), its [mean](dirichlet-distribution.llms.md#thm-dirichlet-mean), and the [forecast of the next symbol](dirichlet-distribution.llms.md#thm-next-symbol)
- [Sums of independent random variables](sums.llms.md): the [PMF](sums.llms.md#thm-pmf-sum) and the [density](sums.llms.md#thm-density-sum) of a sum, the [convolution](sums.llms.md#def-convolution) of two functions, and sums of [Gaussian](sums.llms.md#thm-gaussian-sum) and [gamma](sums.llms.md#thm-gamma-sum) variables
- [The largest and the smallest of independent variables](largest-smallest.llms.md): the [CDF of the largest](largest-smallest.llms.md#thm-cdf-largest), the [survival function of the smallest](largest-smallest.llms.md#thm-survival-smallest), the [smallest of several exponential times](largest-smallest.llms.md#thm-smallest-exponential), and [which of two comes first](largest-smallest.llms.md#thm-first-exponential)
- [Chaos and probability](chaos.llms.md): the [doubling map](chaos.llms.md#def-doubling-map), [sensitive dependence on the start](chaos.llms.md#def-sensitive-dependence), and [how a rule without chance gives coin flips](chaos.llms.md#thm-doubling-coin-flips)
- [Mixture distributions](mixture-distributions.llms.md): the [mixture of densities](mixture-distributions.llms.md#def-mixture), its [mean](mixture-distributions.llms.md#thm-mixture-mean), and the [negative binomial distribution](mixture-distributions.llms.md#def-nb)
- [Multivariate Gaussian distribution](multivariate-gaussian.llms.md): [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis), and [conditional](joint-conditional.llms.md#def-cond-density) and [marginal distributions](joint-conditional.llms.md#def-marginal)
- [Concentration matrices of Gaussian vectors](gaussian-concentration.llms.md): the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) and [partial correlation](gaussian-concentration.llms.md#def-partial-correlation)
- [Matrix Gaussian distribution](matrix-gaussian.llms.md): the [definition](matrix-gaussian.llms.md#def-matrix-gaussian) and [when its rows are independent](matrix-gaussian.llms.md#thm-matrix-gaussian-indpt-rows)
- [Limit theorems](limit-theorems.llms.md): the Central Limit Theorem
- [The Chernoff bound](chernoff-bound.llms.md): the [bound for a mean](chernoff-bound.llms.md#thm-chernoff-mean), and the [KL divergence as its rate](chernoff-bound.llms.md#thm-chernoff-kl) for a share of successes
- [Almost sure convergence](almost-sure-convergence.llms.md): the [first Borel-Cantelli lemma](almost-sure-convergence.llms.md#thm-borel-cantelli), and the [strong law of large numbers](almost-sure-convergence.llms.md#thm-strong-law-bounded)
- [Counting rare events](poisson-approximation.llms.md): [Le Cam’s theorem](poisson-approximation.llms.md#thm-poisson-approximation) on the number of independent rare events, and the [Poisson limit of the binomial distribution](poisson-approximation.llms.md#thm-binomial-poisson-limit)
- [Drawing without replacement](without-replacement.llms.md): the [hypergeometric distribution](without-replacement.llms.md#def-hypergeometric) of the [number of marked items](without-replacement.llms.md#thm-marked-count), with its [mean and variance](without-replacement.llms.md#thm-hypergeometric-moments), and [how much the replacement matters](without-replacement.llms.md#thm-with-or-without)
- [At least one of many events](at-least-one.llms.md): the [inclusion-exclusion principle](at-least-one.llms.md#thm-probability-inclusion-exclusion), and [lower bounds](at-least-one.llms.md#thm-pairwise-union) that go with the [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound)
- [Gaussian vectors with many entries](long-gaussian-vectors.llms.md): the [distribution of the squared length](long-gaussian-vectors.llms.md#thm-gaussian-length), which is [close to its mean](long-gaussian-vectors.llms.md#thm-gaussian-shell), and the [dot product](long-gaussian-vectors.llms.md#thm-gaussian-dot-product) of two such [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space)
- [Gaussian tails and errors from noise](gaussian-tails.llms.md): [upper](gaussian-tails.llms.md#thm-gaussian-tail-upper) and [lower](gaussian-tails.llms.md#thm-gaussian-tail-lower) bounds for a large [Gaussian](random-variables.llms.md#def-normal) value, and the [probability](probability-basics.llms.md#def-probability) that noise turns [one message into another](gaussian-tails.llms.md#thm-nearest-signal)
- [Markov chains in the long run](markov-long-run.llms.md): the [approach to the stationary distribution](markov-long-run.llms.md#cor-markov-limit), and the [share of time at each value](markov-long-run.llms.md#cor-markov-share)
- [Simulating random variables](simulation.llms.md): draws from any distribution [from uniform numbers](simulation.llms.md#thm-quantile-transform), the [uniform value of a CDF](simulation.llms.md#thm-cdf-uniform), and [importance sampling](simulation.llms.md#def-importance-sampling)
- [The delta method](delta-method.llms.md): the [continuous mapping theorem](delta-method.llms.md#thm-continuous-mapping), and the [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution) of a function of an estimate

Most of this material should be review from an introductory probability or mathematical statistics course (e.g., UC Davis’s Epi 202). These notes began as the probability chapter of the Morrison Lab’s [*Regression Models for Epidemiology*](https://morrison-lab.github.io/rme/), which applies them to regression and survival models (see [Additional resources](#sec-additional-resources)).

# Using these notes in another site

Course sites link to these pages by URL; they do not include this repository as a git submodule. A host site that keeps a copy of this repository at its root, named `pds`, can still include fragments with paths that start with `pds/`, for example `{{< include pds/_subfiles/_thm-bayes.qmd >}}`. This site includes its own fragments the same way, through a `pds` symlink that points at the repository root.

Quarto resolves `@id` cross-references only within one rendered page, so a host site that links to a result here uses an explicit link, `[text](expectation.qmd#thm-lotus)`.

# Additional resources

## Comparable courses

Several universities offer open-access courses with comparable or complementary coverage of probability for data science, computer science, and statistics:

- **Stanford University CS 109**: [*Probability for Computer Scientists*](https://web.stanford.edu/class/cs109/) (Chris Piech, Mehran Sahami, and David Varodayan) introduces counting, probability axioms, random variables, joint distributions, limit theorems, and machine learning applications.
- **Stanford University Probability Coders**: [*Probability for Computer Science*](https://probabilitycoders.stanford.edu/) is an interactive online book that runs Python in the browser.
- **Stanford University STATS 116**: [*Theory of Probability*](https://web.stanford.edu/class/stats116/) (John Duchi) provides a rigorous mathematical treatment of probability spaces, conditioning, random variables, transform methods, and limit theorems (see also [lecture notes](https://adembo.su.domains/math-136/nnotes.pdf) by Amir Dembo).
- **UC Berkeley Data 140 / Stat 140**: [*Probability for Data Science*](https://data140.org/textbook/) (Ani Adhikari and Jim Pitman) blends mathematical probability theory with Python simulations and computational data science applications.
- **Stanford University EE 278**: [*Probability and Statistical Inference*](https://web.stanford.edu/class/ee278/) (Ayfer Özgür and Tsachy Weissman) builds on probability for hypothesis testing, empirical risk minimization, concentration inequalities (Markov, Chebyshev, Hoeffding), Gaussian random vectors and minimum mean-square error estimation; its [previous notes](http://web.stanford.edu/class/ee278/lectures.html) are handwritten lectures on these topics. The prerequisite probability course has open lecture notes by [David Tse](https://web.stanford.edu/~dntse/classes/ee178_278a.html) and [Abbas El Gamal](https://isl.stanford.edu/~abbas/aeglect178.php).
- **Harvard University Stat 110**: [*Introduction to Probability*](https://www.youtube.com/playlist?list=PL2SOU6wwxF0uwwH80KTQ6ht66KWxbzTIo) (Joseph K. Blitzstein; companion textbook Blitzstein and Hwang [\[1\]](#ref-blitzstein2019introduction), online at [probabilitybook.net](https://www.probabilitybook.net)) covers conditioning, distributions, transform methods, and Markov chains with an emphasis on intuitive storytelling.
- **MIT 18.05**: [*Introduction to Probability and Statistics*](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/) (Jeremy Orloff and Jonathan Bloom, MIT OpenCourseWare) bridges probability, discrete and continuous random variables, and both Bayesian and frequentist statistical inference.
- **MIT 6.041 / 6.431**: [*Probabilistic Systems Analysis and Applied Probability*](https://ocw.mit.edu/courses/6-041-probabilistic-systems-analysis-and-applied-probability-fall-2010/) (John Tsitsiklis, MIT OpenCourseWare) covers probability spaces, conditioning, independence, transform methods, and Bernoulli and Poisson processes.
- **Cal Poly / Kevin Ross**: [*An Introduction to Probability and Simulation*](https://bookdown.org/kevin_davisross/probsim-book/) (Ross [\[2\]](#ref-ross-probsim)) develops probability concepts through simulation in R and Python, providing intuitive frameworks including conditioning as “slicing and renormalizing” and “taking out what is known” in conditional expectation.

## Textbooks and companion notes

- Ross [\[3\]](#ref-ross2019first), an undergraduate calculus-based [probability](probability-basics.llms.md#def-probability) text
- Gut [\[4\]](#ref-gut2013), a graduate text on the measure-theoretic foundations of probability, as a companion to Billingsley [\[5\]](#ref-billingsley1995probability)
- Miller [\[6\]](#ref-problifesaver)
- Blitzstein and Hwang [\[1\]](#ref-blitzstein2019introduction)
- Hastie et al. [\[7\]](#ref-hastie2009elements)
- Texts for computer scientists and data scientists:
  - Baron [\[8\]](#ref-baron2019probability), which develops probability and statistics with Monte Carlo methods
  - Forsyth [\[9\]](#ref-forsyth2018probability), which emphasizes data representation, exploratory plots, and machine learning tools
  - Johnson [\[10\]](#ref-johnson2003probability), a text with simulation and discrete decision theory
  - Mitzenmacher and Upfal [\[11\]](#ref-mitzenmacher2017probability), which applies probability to randomized algorithms and data analysis
  - Lehman et al. [\[12\]](#ref-lehman2017mathematics), whose probability chapters (free online) cover [conditional probability](probability-basics.llms.md#def-conditional-prob), [random variables](random-variables.llms.md#def-random-variable), [expectation](expectation.llms.md#def-expectation), and [deviations](variance-covariance.llms.md#def-deviation)
  - Wasserman [\[13\]](#ref-wasserman2004all), a concise course in statistical inference, whose first chapters cover probability, random variables, and expectation
  - Downey [\[14\]](#ref-downey2025think), a free online text that teaches probability and statistics with Python simulation
- James et al. [\[15\]](#ref-james2021islr2e)
- Amir Dembo and Kevin Ross, [*Stochastic Processes*](https://adembo.su.domains/math-136/nnotes.pdf) lecture notes (Dembo and Ross [\[16\]](#ref-dembo-notes), Stanford MATH 136 / STAT 219)
- Amir Dembo, [*Probability Theory*](https://web.stanford.edu/~montanar/TEACHING/Stat310B/NOTES/amir_notes.pdf) lecture notes (Stanford STAT 310 / MATH 230, the measure-theoretic sequel to this material; used in STATS 310B)
- John Duchi, [*Lecture Notes on Statistics and Information Theory*](https://web.stanford.edu/class/stats311/) (Stanford STATS 311), which develops entropy and divergences beyond the definitions here
- Morrison Lab’s [*Regression Models for Epidemiology*](https://morrison-lab.github.io/rme/), which applies this material to regression and survival analysis

## Video channels

The DATA 571 (Machine Learning) course notes keep a curated list of [online video channels](https://morrison-lab.github.io/lds/chapters/channels.html), with levels, for probability and statistics as well as machine learning, AI, computer science and mathematics.

# References

\[1\]

J. K. Blitzstein and J. Hwang, *Introduction to probability*, 2nd ed. Chapman and Hall/CRC, 2019. doi: [10.1201/9780429428357](https://doi.org/10.1201/9780429428357).

\[2\]

K. Ross, “An introduction to probability and simulation.” Bookdown, 2022. Available: <https://bookdown.org/kevin_davisross/probsim-book/>

\[3\]

S. M. Ross, *A first course in probability*, 10th ed. Hoboken, NJ: Pearson, 2019.

\[4\]

A. Gut, *Probability: A graduate course*, 2nd ed. in Springer texts in statistics. New York: Springer, 2013. doi: [10.1007/978-1-4614-4708-5](https://doi.org/10.1007/978-1-4614-4708-5).

\[5\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[6\]

S. J. Miller, *The probability lifesaver: All the tools you need to understand chance*. in A princeton lifesaver study guide. Princeton: Princeton University Press, 2017. doi: [10.1515/9781400885381](https://doi.org/10.1515/9781400885381).

\[7\]

T. Hastie, R. Tibshirani, and J. Friedman, *The elements of statistical learning: Data mining, inference, and prediction*, 2nd ed. Springer, 2009. doi: [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7).

\[8\]

M. Baron, *Probability and statistics for computer scientists*, 3rd ed. Chapman and Hall/CRC, 2019. Available: <https://www.routledge.com/Probability-and-Statistics-for-Computer-Scientists/Baron/p/book/9781138044487>

\[9\]

D. Forsyth, *Probability and statistics for computer science*. Springer, 2018. doi: [10.1007/978-3-319-64410-3](https://doi.org/10.1007/978-3-319-64410-3).

\[10\]

J. L. Johnson, *Probability and statistics for computer science*. Wiley-Interscience, 2003.

\[11\]

M. Mitzenmacher and E. Upfal, *Probability and computing: Randomization and probabilistic techniques in algorithms and data analysis*, 2nd ed. Cambridge University Press, 2017. Available: <https://www.cambridge.org/9781107154889>

\[12\]

E. Lehman, F. T. Leighton, and A. R. Meyer, *Mathematics for computer science*. MIT OpenCourseWare, 2017. Available: <https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/>

\[13\]

L. Wasserman, *All of statistics: A concise course in statistical inference*. Springer, 2004. doi: [10.1007/978-0-387-21736-9](https://doi.org/10.1007/978-0-387-21736-9).

\[14\]

A. B. Downey, *Think stats: Exploratory data analysis*, 3rd ed. O’Reilly Media, 2025. Available: <https://allendowney.github.io/ThinkStats/>

\[15\]

G. James, D. Witten, T. Hastie, and R. Tibshirani, *An introduction to statistical learning: With applications in R*, 2nd ed. Springer, 2021. doi: [10.1007/978-1-0716-1418-1](https://doi.org/10.1007/978-1-0716-1418-1).

\[16\]

A. Dembo and K. Ross, “Stochastic processes.” Stanford University, 2021. Available: <https://adembo.su.domains/math-136/nnotes.pdf>

Back to top
