# The multivariate Gaussian distribution

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 06:36:27 (PST)

# 1 Definition and density

> **NOTE:**
>
> *Remark*. On this page, $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ [denotes](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) $\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ with respect to $\mathbf{\Sigma}$, since $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $\mathbf{\Sigma}$ are fixed in each [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) that uses it:
>
> $$\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \sqrt{{{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}.
> \tag{1}$$
>
> The [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) is defined because the [quadratic form under it is nonnegative](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#lem-mahalanobis-nonneg).

> **NOTE:**
>
> **Definition 1 (Multivariate normal distribution (multivariate Gaussian distribution))** A $p \times 1$ [random vector](random-vectors.llms.md#def-random-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, \ldots, X_p)}^{\top}$ has the **multivariate normal [distribution](random-variables.llms.md#def-distribution)** (or **multivariate Gaussian distribution**) with mean parameter $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} \in \mathbb{R}^p$ and variance parameter $\mathbf{\Sigma}$, a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), written $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, if $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has [joint density](joint-conditional.llms.md#def-joint-pdf):
>
> $$\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \stackrel{\text{def}}{=}
> {\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}}^{1/2}
> \text{e}^{-\frac{1}{2} \Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2},
> \quad \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p
> \tag{2}$$
>
> where:
>
> - $\mathbf{K}= {\mathbf{\Sigma}^{-1}}$ is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{\Sigma}$, as in the [definition of the Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis),
> - $\tau = 2\pi$ is the [number tau](https://morrison-lab.github.io/mds/algebra-trigonometry.html#rem-tau),
> - ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}}$ is the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of $\mathbf{K}/ \tau$, and
> - $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ is the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ with respect to $\mathbf{\Sigma}$, so $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2$ is the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared).

> **NOTE:**
>
> **Example 1 (A bivariate Gaussian density)** Let $p = 2$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, and $\mathbf{\Sigma} = \begin{pmatrix}1 & 0.8 \\ 0.8 & 1\end{pmatrix}$. Then the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of $\mathbf{\Sigma}$ is ${\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}} = 1^2 - 0.8^2 = 0.36$, and the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{\Sigma}$ is $\mathbf{K}= \frac{1}{0.36} \begin{pmatrix}1 & -0.8 \\ -0.8 & 1\end{pmatrix}$, so $\mathbf{K}/ \tau = \frac{1}{0.36 \tau} \begin{pmatrix}1 & -0.8 \\ -0.8 & 1\end{pmatrix}$ and ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}} = \frac{1^2 - 0.8^2}{(0.36 \tau)^2} = \frac{1}{0.36 \tau^2}$. The [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ to the [mean](expectation.llms.md#def-expectation) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ is $0$, so the [density](random-variables.llms.md#def-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ ([multivariate Gaussian](#def-mvn)) at the mean, which is also its peak, is:
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}\right)\mathclose{}}
> &= {\mathopen{}\left(\frac{1}{0.36 \tau^2}\right)\mathclose{}}^{1/2}
> \text{e}^{0}
> && \text{(multivariate Gaussian density)} \\
> &= \frac{1}{0.6 \tau}
> && \text{(simplify)} \\
> &= \frac{1}{0.6 \cdot 2\pi}
> && \text{(} \tau = 2\pi \text{)}
> \end{aligned}
> \tag{3}$$
>
> which is about 0.265. The density is a bell-shaped surface over the $(x_1, x_2)$ plane ([Figure 1](#fig-mvn-bivariate-3d)). Because $\mathbf{\Sigma}_{12} = 0.8 > 0$, the surface is stretched along the line $x_2 = x_1$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` js
> > viewof mbMean1 = Inputs.range([-2, 2], {value: 0, step: 0.1, label: "mean of X1"})
> > viewof mbMean2 = Inputs.range([-2, 2], {value: 0, step: 0.1, label: "mean of X2"})
> > viewof mbVar1 = Inputs.range([0.2, 3], {value: 1, step: 0.05, label: "variance of X1"})
> > viewof mbVar2 = Inputs.range([0.2, 3], {value: 1, step: 0.05, label: "variance of X2"})
> > viewof mbCov = Inputs.range([-3, 3], {value: 0.8, step: 0.05, label: "covariance of X1 and X2"})
> > ```
> >
> > Show code
> >
> > ``` js
> > mbDet = mbVar1 * mbVar2 - mbCov * mbCov
> > mbPeak = mbDet > 0 ? 1 / (2 * Math.PI * Math.sqrt(mbDet)) : NaN
> > mbDet > 0
> >   ? md`Determinant of the variance matrix: ${mbDet.toFixed(3)}. Density at the mean: ${mbPeak.toFixed(3)}.`
> >   : md`Determinant of the variance matrix: ${mbDet.toFixed(3)}. The variance matrix is positive definite only when the covariance is between -${Math.sqrt(mbVar1 * mbVar2).toFixed(3)} and ${Math.sqrt(mbVar1 * mbVar2).toFixed(3)}, the square root of the product of the variances. At this setting it is not, so there is no density to draw.`
> > ```
> >
> > Show code
> >
> > ``` js
> > mbPlotly = require("https://cdn.plot.ly/plotly-2.35.2.min.js")
> > // The grid of x1 and x2 values, from -3 to 3.
> > mbGrid = d3.range(101).map((i) => -3 + 6 * i / 100)
> > ```
> >
> > Show code
> >
> > ``` js
> > // One div that every redraw reuses, so a rotated view stays rotated.
> > mbDiv = html`<div role="img" aria-label="Surface plot of a bivariate Gaussian density over x1 and x2, redrawn for the means, variances and covariance chosen with the sliders. At the starting values it is a single bell-shaped peak of height about 0.265 at the origin, stretched along the line x2 = x1." style="width:100%;height:450px"></div>`
> > ```
> >
> > Show code
> >
> > ``` js
> > {
> >   // With no density to draw (mbDet <= 0), clear the plot and stop.
> >   if (!(mbDet > 0)) {
> >     mbPlotly.purge(mbDiv);
> >     return;
> >   }
> >   // The density over the grid; row j holds x2 = mbGrid[j], as plotly expects.
> >   const z = mbGrid.map((x2) => mbGrid.map((x1) => {
> >     const d1 = x1 - mbMean1;
> >     const d2 = x2 - mbMean2;
> >     const quad = (mbVar2 * d1 * d1 - 2 * mbCov * d1 * d2 + mbVar1 * d2 * d2) / mbDet;
> >     return mbPeak * Math.exp(-quad / 2);
> >   }));
> >   const surface = {
> >     type: "surface", x: mbGrid, y: mbGrid, z: z,
> >     colorscale: [[0, "#CCE0F0"], [1, "#0072B2"]],
> >     showscale: false, opacity: 0.9
> >   };
> >   const layout = {
> >     // A constant uirevision keeps the reader's camera angle across redraws.
> >     uirevision: "keep",
> >     margin: {l: 0, r: 0, t: 0, b: 0},
> >     scene: {
> >       aspectmode: "cube",
> >       xaxis: {title: {text: "x1"}},
> >       yaxis: {title: {text: "x2"}},
> >       zaxis: {title: {text: "density"}},
> >       camera: {eye: {x: 1.6, y: -1.6, z: 0.9}}
> >     }
> >   };
> >   mbPlotly.react(mbDiv, [surface], layout);
> > }
> > ```
> >
> > Figure 1: The [density](random-variables.llms.md#def-pdf) of $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ in the example, with [variances](variance-covariance.llms.md#def-variance) $1$ and [covariance](covariance.llms.md#def-cov) $0.8$. Its horizontal slices are ellipses stretched along $x_2 = x_1$.

> **NOTE:**
>
> *Remark*. A [joint density](joint-conditional.llms.md#def-joint-pdf) of $p$ [random variables](random-variables.llms.md#def-random-variable) is the $p$-variable analogue of a [joint density](joint-conditional.llms.md#def-joint-pdf) of two: a non-negative [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on $\mathbb{R}^p$ whose [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over any region $A \subseteq \mathbb{R}^p$ is $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in A)$.
>
> The [density](random-variables.llms.md#def-pdf) is well defined because $\mathbf{\Sigma}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite):
>
> - $\mathbf{\Sigma}$ has an [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) $\mathbf{K}$, and $\mathbf{K}$ is positive definite ([positive definite matrices have positive definite inverses](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-pd-inverse)), and
> - ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}} > 0$, because $\mathbf{K}/ \tau$ is positive definite when $\tau > 0$ and [positive definite matrices have positive determinants](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#cor-det-pd), so the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}}$ is a positive number.

> **NOTE:**
>
> **Theorem 1 (The multivariate normal density integrates to 1)**
>
> If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ ([Definition 1](#def-mvn)), then the [density](random-variables.llms.md#def-pdf) $\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ in [Definition 1](#def-mvn) [integrates](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) to $1$ over $\mathbb{R}^p$:
>
> $$\int_{\mathbb{R}^p} \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \, d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= 1
> \tag{4}$$

# 2 Mean, variance, and the univariate case

> **NOTE:**
>
> **Theorem 2 (The mean and variance of the multivariate normal distribution)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ ([Definition 1](#def-mvn)), then the [mean vector](expectation.llms.md#def-expectation-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$, and its [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) is $\mathbf{\Sigma}$:
>
> $$\begin{aligned}
> \mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}&= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} \\
> {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} &= \mathbf{\Sigma}
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> *Remark*. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) changes variables in a $p$-dimensional [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral), which these notes do not develop; see [\[1\]](#ref-wikipedia_multivariate_normal_distribution). As with the univariate [normal distribution](random-variables.llms.md#thm-normal-moments), these facts are where the parameters’ names come from. They also show why $\mathbf{\Sigma}$ must at least be [positive semidefinite](covariance-matrix.llms.md#thm-vcov-psd); requiring it to be [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) rules out cases like [a variance matrix that is not positive definite](covariance-matrix.llms.md#exm-vcov-singular), which has no [joint density](joint-conditional.llms.md#def-joint-pdf).

> **NOTE:**
>
> **Example 2 (The univariate normal is the case** $p = 1$)
>
> With $p = 1$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} = (\mu)$, and $\mathbf{\Sigma} = (\sigma^2)$ for $\sigma^2> 0$, the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{\Sigma}$ is $\mathbf{K}= (1/\sigma^2)$, so $\mathbf{K}/ \tau = (1 / (\tau \sigma^2))$ and ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}} = 1 / (\tau \sigma^2)$ ([determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant), $p = 1$). The [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) satisfies $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2 = {\mathopen{}\left(x - \mu\right)\mathclose{}}^2 / \sigma^2$, so the [density](random-variables.llms.md#def-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is:
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= {\mathopen{}\left(\frac{1}{\tau \sigma^2}\right)\mathclose{}}^{1/2}
> \text{e}^{-\frac{1}{2} \cdot\frac{{\mathopen{}\left(x - \mu\right)\mathclose{}}^2}{\sigma^2}}
> && \text{(multivariate Gaussian density)} \\
> &= \frac{1}{\sigma\sqrt{\tau}} \text{e}^{-\frac{{\mathopen{}\left(x - \mu\right)\mathclose{}}^2}{2\sigma^2}}
> && \text{(simplify)} \\
> &= \frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{{\mathopen{}\left(x - \mu\right)\mathclose{}}^2}{2\sigma^2}}
> && \text{(} \tau = 2\pi \text{)}
> \end{aligned}
> \tag{6}$$
>
> which is the [normal density](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$.

# 3 Density contours

> **NOTE:**
>
> **Corollary 1 (The multivariate normal density decreases with Mahalanobis distance)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, then:
>
> $$\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \frac{1}{(2\pi)^{p/2} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{1/2}} \text{e}^{-\frac{\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2}{2}}
> \tag{7}$$
>
> where $\Delta$ is the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ with respect to $\mathbf{\Sigma}$, and $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2$ is the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared). So the [density](random-variables.llms.md#def-pdf) is highest at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$, decreases as $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ increases, and is the same at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with the same $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$.

> **NOTE:**
>
> *Proof*. In [Definition 1](#def-mvn), $\mathbf{K}= {\mathbf{\Sigma}^{-1}}$, so $\mathbf{K}\mathbf{\Sigma}$ is the [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) $\mathbf{I}$. By the [determinant of a product](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-product), ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}} = {\det\mathopen{}\left(\mathbf{I}\right)\mathclose{}} = 1$, so ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} = 1 / {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}$. The normalizing factor in [Definition 1](#def-mvn) then simplifies, using the [determinant of a scalar multiple](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-scalar-multiple) in the first equality:
>
> $$\begin{aligned}
> {\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}}^{1/2}
> &= {\mathopen{}\left(\tau^{-p} {\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}}\right)\mathclose{}}^{1/2}
> && \text{(determinant of a scalar multiple)} \\
> &= {\mathopen{}\left(\frac{1}{\tau^p {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}}\right)\mathclose{}}^{1/2}
> && \text{(} {\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} = 1 / {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}} \text{)} \\
> &= \frac{1}{\tau^{p/2} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{1/2}}
> && \text{(power of a quotient and of a product)} \\
> &= \frac{1}{(2\pi)^{p/2} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{1/2}}
> && \text{(} \tau = 2\pi \text{)}
> \end{aligned}
> \tag{8}$$
>
> Substituting this factor into [Definition 1](#def-mvn) gives the displayed [joint density](joint-conditional.llms.md#def-joint-pdf). The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\delta\mapsto \text{e}^{-\delta^2/2}$ decreases on $\delta\ge 0$, and $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 0$ only at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$, because the [quadratic form under the square root is zero only there](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#lem-mahalanobis-nonneg).

> **NOTE:**
>
> **Example 3 (Elliptical contours of a bivariate normal density)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ with $\mathbf{\Sigma} = \begin{pmatrix}2 & 1 \\ 1 & 2\end{pmatrix}$, which has [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, with [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_1 = \frac{1}{\sqrt{2}}{(1, 1)}^{\top}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_2 = \frac{1}{\sqrt{2}}{(1, -1)}^{\top}$ ([an eigendecomposition example](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#exm-spectral)). By [Corollary 1](#cor-mvn-mahalanobis), the [density](random-variables.llms.md#def-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the same at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with the same $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. For this $\mathbf{\Sigma}$, the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 1$ form an [ellipse](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-ellipse) stretched along ${(1, 1)}^{\top}$, with half-length $\sqrt{3}$, and squeezed along ${(1, -1)}^{\top}$, with half-length $1$ ([elliptical contours of the Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#exm-mahalanobis-eigen)). So the density is [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) on that ellipse, and is higher inside it than outside it. The ellipse leans along ${(1, 1)}^{\top}$: $X_1$ and $X_2$ are often large together, so they are positively correlated ([Figure 2](#fig-mahalanobis-eigen)).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # The covariance matrix of the example and its eigendecomposition.
> > mh_entries <- c(2, 1, 1, 2)
> > mh_covmat <- matrix(mh_entries, nrow = 2)
> > mh_eig <- eigen(mh_covmat)
> > mh_values <- mh_eig$values
> > mh_expected <- c(3, 1)
> > mh_matches <- all.equal(mh_values, mh_expected)
> > stopifnot(mh_matches)
> >
> > # The Mahalanobis distance of each grid point from the mean zero.
> > mh_axis <- seq(-3.5, 3.5, length.out = 200)
> > mh_grid <- tidyr::expand_grid(x1 = mh_axis, x2 = mh_axis)
> > mh_points <- as.matrix(mh_grid)
> > mh_inverse <- solve(mh_covmat)
> > mh_quad <- (mh_points %*% mh_inverse) * mh_points
> > mh_sums <- rowSums(mh_quad)
> > mh_dist <- sqrt(mh_sums)
> > mh_grid <- dplyr::mutate(mh_grid, mahal = mh_dist)
> >
> > # The points of the example: sqrt(3) q1 and q2, each at distance 1.
> > mh_long <- sqrt(3 / 2)
> > mh_short <- 1 / sqrt(2)
> > mh_marks_x1 <- c(mh_long, mh_short)
> > mh_marks_x2 <- c(mh_long, -mh_short)
> > mh_marks <- tibble::tibble(x1 = mh_marks_x1, x2 = mh_marks_x2)
> >
> > mh_contour_aes <- ggplot2::aes(z = mahal, colour = ggplot2::after_stat(level))
> > mh_breaks <- c(1, 2)
> > mh_contours <- ggplot2::geom_contour(mh_contour_aes, breaks = mh_breaks)
> > mh_dots <- ggplot2::geom_point(data = mh_marks, size = 2.5)
> > mh_colours <- ggplot2::scale_colour_viridis_c(
> >   name = "Mahalanobis distance",
> >   end = 0.7,
> >   breaks = mh_breaks,
> >   guide = "legend"
> > )
> > mh_plot <- mh_grid |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x1, x2) +
> >   mh_contours +
> >   mh_dots +
> >   mh_colours +
> >   ggplot2::coord_fixed(expand = FALSE) +
> >   ggplot2::labs(x = "x1", y = "x2") +
> >   ggplot2::theme(legend.position = "bottom")
> >
> > mh_is_html <- knitr::is_html_output()
> > if (mh_is_html) {
> >   mh_legend <- list(
> >     orientation = "h",
> >     x = 0.5,
> >     xanchor = "center",
> >     y = -0.25
> >   )
> >   mh_widget <- plotly::ggplotly(mh_plot) |>
> >     plotly::layout(legend = mh_legend) |>
> >     plotly::config(displaylogo = FALSE, responsive = TRUE)
> >   htmltools::div(
> >     role = "img",
> >     `aria-label` = fig_alt_mahal_eigen,
> >     mh_widget
> >   )
> > } else {
> >   mh_plot
> > }
> > ```
> >
> > Figure 2: The contours of the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) at $1$ and $2$ for [Example 3](#exm-mvn-density-mahalanobis), where the $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ [density](random-variables.llms.md#def-pdf) is [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function). The dots are the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\sqrt{3}\,\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_2$ on the inner [ellipse](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-ellipse). [A 3D surface plot of the same distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#fig-mahalanobis-eigen-3d) is in lads.

# 4 Independence of uncorrelated components

> **NOTE:**
>
> **Theorem 3 (A multivariate normal vector with diagonal variance has independent normal components)**
>
> If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ and $\mathbf{\Sigma}$ is diagonal with diagonal elements $\sigma^2_1, \ldots, \sigma^2_p$, then:
>
> - the [joint density](joint-conditional.llms.md#def-joint-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the product of the [normal densities](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$, $i = 1, \ldots, p$,
> - each $X_i \sim {\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$, and
> - $X_1, \ldots, X_p$ are [independent](independence.llms.md#def-indpt).
>
> In symbols:
>
> $$\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \prod_{i=1}^{p} \mathbb{p}(X_i = x_i),
> \quad X_i \sim {\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}},
> \quad \forall\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p
> \tag{9}$$

> **NOTE:**
>
> *Proof*. By the [determinant of a diagonal matrix](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-diagonal), $\det(\mathbf{\Sigma}) = \prod_{i=1}^p \sigma^2_i$, so $\det(\mathbf{\Sigma})^{1/2} = \prod_{i=1}^p \sigma_i$. Substitute this [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) into [Corollary 1](#cor-mvn-mahalanobis), using the [Mahalanobis distance for a diagonal matrix](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#exm-mahalanobis-special) for the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form):
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \frac{1}{(2\pi)^{p/2} \prod_{i=1}^p \sigma_i}
> \text{e}^{-\frac{1}{2} \sum_{i=1}^p\frac{{\mathopen{}\left(x_i - \mu_i\right)\mathclose{}}^2}{\sigma^2_i}}
> && \text{(substitute)} \\
> &= \prod_{i=1}^p \frac{1}{\sigma_i \sqrt{2\pi}}
> \text{e}^{-\frac{{\mathopen{}\left(x_i - \mu_i\right)\mathclose{}}^2}{2\sigma^2_i}}
> && \text{(} \text{e}^{a + b} = \text{e}^{a}\text{e}^{b} \text{)}
> \end{aligned}
> \tag{10}$$
>
> which is the product of the ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$ [densities](random-variables.llms.md#def-pdf). Integrating out every coordinate except $x_i$, each other factor integrates to 1 ([the normal density integrates to 1](random-variables.llms.md#thm-normal-density)), leaving the ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$ density as the density of $X_i$ ([marginal density from a joint density](joint-conditional.llms.md#thm-marginal-density), with $p$ variables). So the joint density is the product of the marginal densities, and the entries are [independent](independence.llms.md#def-indpt) by [the factorization theorem for densities](independence.llms.md#thm-indpt-density), extended to $p$ variables as its remark describes.

> **NOTE:**
>
> **Corollary 2 (For a multivariate normal vector, uncorrelated components are independent)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ have the [multivariate Gaussian distribution](#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$. Then its entries $X_1, \ldots, X_p$ are [independent](independence.llms.md#def-indpt) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the [covariance](covariance.llms.md#def-cov) ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$ of every two different entries is zero, that is, if and only if $\mathbf{\Sigma}$ is [diagonal](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-diagonal-matrix):
>
> $$\begin{aligned}
> X_1, \ldots, X_p \text{ are independent}
> &\iff {\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}} = 0 \text{ for all } i \ne j \\
> &\iff \mathbf{\Sigma} \text{ is diagonal}
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-mvn-moments), ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \mathbf{\Sigma}$, whose $(i,j)$-th element is ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$ (by the [definition of the variance matrix](covariance-matrix.llms.md#def-cov-vec-x)). If $\mathbf{\Sigma}$ is diagonal, the entries are [independent](independence.llms.md#def-indpt) by [Theorem 3](#thm-mvn-diagonal-indpt). If the entries are independent, then:
>
> - each [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $X_i, X_j$ with $i \neq j$ is independent,
> - each $X_i$ is [continuous](random-variables.llms.md#def-continuous-rv), with the [density](random-variables.llms.md#def-pdf) left after integrating out the other coordinates of the [joint density](joint-conditional.llms.md#def-joint-pdf) ([marginal density from a joint density](joint-conditional.llms.md#thm-marginal-density), with $p$ variables), and
> - ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$, because ${\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}}$, the $(i,i)$-th element of $\mathbf{\Sigma}$, is defined, and a [variance](variance-covariance.llms.md#def-variance) is defined only when ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$.
>
> So $\mathbf{\Sigma}$ is diagonal by [independent components give a diagonal variance matrix](covariance-matrix.llms.md#cor-vcov-indpt-diagonal).

> **NOTE:**
>
> *Remark*. In general, [uncorrelated random variables](covariance.llms.md#def-uncorrelated) need not be [independent](independence.llms.md#def-indpt) ([an example](covariance.llms.md#exm-uncorrelated-not-indpt)). [Corollary 2](#cor-mvn-uncorrelated-indpt) needs the whole [random vector](random-vectors.llms.md#def-random-vector) to be [multivariate Gaussian](#def-mvn): two [random variables](random-variables.llms.md#def-random-variable) that are each [Gaussian](random-variables.llms.md#def-normal) and [uncorrelated](covariance.llms.md#def-uncorrelated) can still be dependent (<https://en.wikipedia.org/wiki/Normally_distributed_and_uncorrelated_does_not_imply_independent>).

# 5 Conditional and marginal distributions

> **NOTE:**
>
> **Theorem 4 (A block of a multivariate Gaussian vector is multivariate Gaussian given the other block)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ have the [multivariate normal distribution](#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, cut into $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{bmatrix} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 \\ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2 \end{bmatrix}$ with $k$ and $m$ elements, and cut $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $\mathbf{\Sigma}$ to match:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} = \begin{bmatrix} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 \\ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 \end{bmatrix},
> \quad
> \mathbf{\Sigma}
> = \begin{bmatrix}
> \mathbf{\Sigma}_{11} & \mathbf{\Sigma}_{12} \\
> \mathbf{\Sigma}_{21} & \mathbf{\Sigma}_{22}
> \end{bmatrix}.
> \tag{12}$$
>
> Let $\mathbf{S} = \mathbf{\Sigma}_{22} - \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}$. Then, given the value of the first [block](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix), the second block has a [multivariate Gaussian distribution](#def-mvn):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2 \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1
> \sim \operatorname{N}_m\mathopen{}\left(
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}},
> \mathbf{S}\right)\mathclose{},
> \quad \forall\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 \in \mathbb{R}^k.
> \tag{13}$$

> **NOTE:**
>
> *Proof*. $\mathbf{\Sigma}$ is positive definite, so by [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse), $\mathbf{S}$ is positive definite, and ${\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$ has [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) $\mathbf{\Omega}_{ij}$ with
>
> $$\mathbf{\Omega}_{22} = {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1},
> \quad
> \mathbf{\Omega}_{21} = -{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.
> \tag{14}$$
>
> Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$. The [conditional density](joint-conditional.llms.md#def-cond-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ is the [joint density](joint-conditional.llms.md#def-joint-pdf) divided by the [marginal density](joint-conditional.llms.md#def-marginal) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$, and the marginal density does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. So as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, the conditional density equals the joint density times a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, and the joint density is a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ times $e$ raised to
>
> $$\begin{aligned}
> -\frac{1}{2}\mathopen{}\left(
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}\mathbf{\Omega}_{11}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{21}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{22}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2\right)\mathclose{}.
> \end{aligned}
> \tag{15}$$
>
> The first summand does not involve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, so its contribution to the joint density is a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$. Substituting $\mathbf{\Omega}_{21}$ and $\mathbf{\Omega}_{22}$ into the other two summands:
>
> $$\begin{aligned}
> &2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top} \mathbf{\Omega}_{21} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top} \mathbf{\Omega}_{22} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top} {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2
> - 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top} {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}
> && \text{(substitute)} \\
> &= {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}
> - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}
> && \text{(complete the square)}
> \end{aligned}
> \tag{16}$$
>
> The last summand does not involve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ either. Since $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}$, the conditional density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2$ equals a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, times
>
> $$\text{e}^{-\frac{1}{2}
> {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}\right)\mathclose{}}},
> \tag{17}$$
>
> which has the form of the $\operatorname{N}_m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}, \mathbf{S}\right)\mathclose{}$ [density](random-variables.llms.md#def-pdf). A conditional density integrates to 1, so the factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ must be the normalizing factor of that density.

> **NOTE:**
>
> **Example 4 (The conditional distribution of one entry of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$, where $\mathopen{}\left|\rho\right|\mathclose{} < 1$. In [Theorem 4](#thm-mvn-conditional), the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) $\mathbf{S}$ then has one entry:
>
> $$\begin{aligned}
> \mathbf{S}
> &= \mathbf{\Sigma}_{22} - \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}
> && \text{(definition of } \mathbf{S} \text{)}
> \\&= [1] - [\rho] [1] [\rho]
> && \text{(blocks of the variance matrix)}
> \\&= [1 - \rho^2]
> && \text{(subtract)}
> \end{aligned}
> \tag{18}$$
>
> So [Theorem 4](#thm-mvn-conditional) gives the [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $X_2$ given the value of $X_1$:
>
> $$X_2 \mid X_1 = x_1 \sim {\operatorname{N}\mathopen{}\left(\rho x_1, 1 - \rho^2\right)\mathclose{}}.
> \tag{19}$$
>
> At $\rho = 0$, the conditional distribution of $X_2$ is ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ for every $x_1$. This [distribution](random-variables.llms.md#def-distribution) is also the [marginal distribution](joint-conditional.llms.md#def-marginal) of $X_2$. The two agree, because $X_1$ and $X_2$ are [independent](independence.llms.md#def-indpt) when $\rho = 0$, as [Theorem 3](#thm-mvn-diagonal-indpt) shows.

> **NOTE:**
>
> **Example 5 (The length of a flower’s sepal, given its width)** R’s `iris` data hold the [sepal widths and lengths](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/iris.html), in centimeters, of 50 flowers of the species *Iris setosa*. This site has a copy of them at [`data/iris-setosa.csv`](data/iris-setosa.csv).
>
> Let $X_1$ be the width of a flower’s sepal, and let $X_2$ be its length. As a model, give $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ a [bivariate Gaussian distribution](#def-mvn). Its [means](expectation.llms.md#def-expectation), [variances](variance-covariance.llms.md#def-variance), and [covariance](covariance.llms.md#def-cov) are those of the 50 flowers:
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> flowers = pd.read_csv("data/iris-setosa.csv")
> means = flowers.mean()
> covariances = flowers.cov()
> print(means.round(3).to_string())
> #> sepal_width     3.428
> #> sepal_length    5.006
> print(covariances.round(4).to_string())
> #>               sepal_width  sepal_length
> #> sepal_width        0.1437        0.0992
> #> sepal_length       0.0992        0.1242
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> flowers <- readr::read_csv(
>   "data/iris-setosa.csv",
>   show_col_types = FALSE
> )
> means <- colMeans(flowers)
> covariances <- cov(flowers)
> round(means, 3)
> #>  sepal_width sepal_length 
> #>        3.428        5.006
> round(covariances, 4)
> #>              sepal_width sepal_length
> #> sepal_width       0.1437       0.0992
> #> sepal_length      0.0992       0.1242
> ```
>
> The [theorem on the conditional distribution](#thm-mvn-conditional) applies with $k = 1$ and $m = 1$. The [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_2$ given $X_1 = x_1$ is
>
> $$\begin{aligned}
> &\mathbf{\Sigma}_{22} - \mathbf{\Sigma}_{21} {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1} \mathbf{\Sigma}_{12} \\
> &= 0.1242 - \frac{0.0992^2}{0.1437}
> && \text{(data)} \\
> &\approx 0.056
> && \text{(compute)}
> \end{aligned}
> \tag{20}$$
>
> and the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) is
>
> $$\begin{aligned}
> &\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathbf{\Sigma}_{21} {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1} {\mathopen{}\left(x_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}} \\
> &= 5.01 + \frac{0.0992}{0.1437} {\mathopen{}\left(x_1 - 3.43\right)\mathclose{}}
> && \text{(data)} \\
> &\approx 5.01 + 0.69 {\mathopen{}\left(x_1 - 3.43\right)\mathclose{}}.
> && \text{(divide)}
> \end{aligned}
> \tag{21}$$
>
> - **Without the width,** the model gives the length a mean of 5.01 cm and a [standard deviation](variance-covariance.llms.md#def-sd) of 0.35 cm.
> - **Given a width of 3 cm,** the mean is 4.71 cm and the standard deviation is 0.24 cm. Six of the flowers have this width, and the mean of their lengths is 4.7 cm.
>
> [Figure 3](#fig-mvn-conditional-iris) shows the conditional mean at every width, with a band that reaches two [conditional](joint-conditional.llms.md#def-cond-distribution) standard deviations to each side. The band holds 49 of the 50 flowers. It has the same height at every width, because the conditional variance does not depend on $x_1$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > shared = covariances.loc["sepal_width", "sepal_length"]
> > width_variance = covariances.loc["sepal_width", "sepal_width"]
> > length_variance = covariances.loc["sepal_length", "sepal_length"]
> > per_width = shared / width_variance
> > given_sd = np.sqrt(length_variance - shared**2 / width_variance)
> >
> > widths = np.array([2.2, 4.5])
> > from_mean = widths - means["sepal_width"]
> > given_mean = means["sepal_length"] + per_width * from_mean
> > band_low = given_mean - 2 * given_sd
> > band_high = given_mean + 2 * given_sd
> >
> > fig, axes = plt.subplots(figsize=(6, 4), layout="constrained")
> > band = axes.fill_between(
> >     widths, band_low, band_high, color="#0072B2", alpha=0.2
> > )
> > line = axes.plot(widths, given_mean, color="#0072B2")
> > dots = axes.plot(
> >     flowers["sepal_width"], flowers["sepal_length"], "o", color="black"
> > )
> > x_label = axes.set_xlabel("Sepal width (cm)")
> > y_label = axes.set_ylabel("Sepal length (cm)")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > shared <- covariances["sepal_width", "sepal_length"]
> > width_variance <- covariances["sepal_width", "sepal_width"]
> > length_variance <- covariances["sepal_length", "sepal_length"]
> > per_width <- shared / width_variance
> > given_sd <- sqrt(length_variance - shared^2 / width_variance)
> >
> > widths <- c(2.2, 4.5)
> > conditional <- tibble::tibble(sepal_width = widths) |>
> >   dplyr::mutate(
> >     from_mean = sepal_width - means[["sepal_width"]],
> >     sepal_length = means[["sepal_length"]] + per_width * from_mean,
> >     low = sepal_length - 2 * given_sd,
> >     high = sepal_length + 2 * given_sd
> >   )
> > width_label <- "Sepal width (cm)"
> > length_label <- "Sepal length (cm)"
> >
> > flowers |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = sepal_width,
> >     y = sepal_length
> >   ) +
> >   ggplot2::geom_ribbon(
> >     data = conditional,
> >     ggplot2::aes(
> >       ymin = low,
> >       ymax = high
> >     ),
> >     fill = "#0072B2",
> >     alpha = 0.2
> >   ) +
> >   ggplot2::geom_line(
> >     data = conditional,
> >     color = "#0072B2"
> >   ) +
> >   ggplot2::geom_point() +
> >   ggplot2::xlab(width_label) +
> >   ggplot2::ylab(length_label) +
> >   ggplot2::theme_bw()
> > ```
> >
> > ## Python
> >
> > [![Fifty dots of sepal length against sepal width, rising to the right. A straight line rises through them, from about 4.2 cm at width 2.2 to about 5.7 cm at width 4.5. A shaded band of constant height follows the line and holds all but one of the dots.](multivariate-gaussian_files/figure-html/unnamed-chunk-10-1.png)](multivariate-gaussian_files/figure-html/unnamed-chunk-10-1.png "Figure 3: The sepals of 50 Iris setosa flowers (dots, some on top of each other). The line is the conditional mean under the Gaussian model. The band reaches 2 \cdot 0.24 cm to each side.")
> >
> > ## R
> >
> > [![Fifty dots of sepal length against sepal width, rising to the right. A straight line rises through them, from about 4.2 cm at width 2.2 to about 5.7 cm at width 4.5. A shaded band of constant height follows the line and holds all but one of the dots.](multivariate-gaussian_files/figure-html/unnamed-chunk-11-3.png)](multivariate-gaussian_files/figure-html/unnamed-chunk-11-3.png "Figure 3: The sepals of 50 Iris setosa flowers (dots, some on top of each other). The line is the conditional mean under the Gaussian model. The band reaches 2 \cdot 0.24 cm to each side.")
> >
> > Figure 3: The sepals of 50 *Iris setosa* flowers (dots, some on top of each other). The line is the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) under the [Gaussian](#def-mvn) model. The band reaches $2 \cdot 0.24$ cm to each side.

> **NOTE:**
>
> **Theorem 5 (The marginal distribution of a subvector of a multivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_J$ be the subvector of $k$ elements of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ whose indices are in $J$. Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_J \sim \operatorname{N}_k\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_J, \mathbf{\Sigma}_{JJ}\right)\mathclose{}$, where $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_J$ holds the elements of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ with indices in $J$, and $\mathbf{\Sigma}_{JJ}$ holds the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) and [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) of $\mathbf{\Sigma}$ with indices in $J$.

> **NOTE:**
>
> *Proof*. Reordering the elements of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ reorders the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) and [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) of $\mathbf{\Sigma}$ in the same way, so we may take $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_J$ to be the first $k$ elements. Cut $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $\mathbf{\Sigma}$ into [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) as in [Theorem 4](#thm-mvn-conditional), with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_J$ and $m = p - k$ elements in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2$, and let $\mathbf{S} = \mathbf{\Sigma}_{22} - \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}$. Write $\mathbf{\Omega} = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$ with blocks $\mathbf{\Omega}_{ij}$. By [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse),
>
> $$\mathbf{\Omega}_{22} = {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1},
> \quad
> \mathbf{\Omega}_{21} = -{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.
> \tag{22}$$
>
> The first block row of $\mathbf{\Sigma}\mathbf{\Omega} = \mathbf{I}$ gives $\mathbf{\Sigma}_{11}\mathbf{\Omega}_{11} + \mathbf{\Sigma}_{12}\mathbf{\Omega}_{21} = \mathbf{I}$, so, using $\mathbf{\Sigma}_{12} = {\mathbf{\Sigma}_{21}}^{\top}$,
>
> $$\mathbf{\Omega}_{11}
> = {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1} - {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}\mathbf{\Omega}_{21}
> = {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1} + {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.
> \tag{23}$$
>
> Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$. The [joint density](joint-conditional.llms.md#def-joint-pdf) in [Definition 1](#def-mvn) is a normalizing factor times $e$ raised to $-1/2$ times
>
> $$\begin{aligned}
> &{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}\mathbf{\Omega}_{11}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{21}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{22}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}
> && \text{(substitute the blocks)} \\
> &\quad - 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top} {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top} {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}.
> && \text{(complete the square)}
> \end{aligned}
> \tag{24}$$
>
> The [marginal density](joint-conditional.llms.md#def-marginal) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1$ is the joint density [integrated](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. The first summand does not involve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, and $\mathbf{S}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), so by [Theorem 1](#thm-mvn-density-integral) integrating the factor from the second summand over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ gives a number that does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$. So the marginal density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1$ equals a factor free of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ times
>
> $$\text{e}^{-\frac{1}{2}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1},
> \tag{25}$$
>
> which has the form of the $\operatorname{N}_k\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{\Sigma}_{11}\right)\mathclose{}$ [density](random-variables.llms.md#def-pdf). A marginal density integrates to 1, so that factor must be the normalizing factor of that density.

> **NOTE:**
>
> **Example 6 (The marginal distribution of the first and last elements of a Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ have the [multivariate Gaussian distribution](#def-mvn) with ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \frac{1}{4} \begin{pmatrix}3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3\end{pmatrix}.$$
>
> Take $J = \{1, 3\}$. By [Theorem 5](#thm-mvn-marginal), keeping the entries in positions 1 and 3,
>
> $${(X_1, X_3)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \frac{1}{4}\begin{pmatrix}3 & 1 \\ 1 & 3\end{pmatrix}\right)\mathclose{}.$$
>
> So $X_1$ and $X_3$ each have [variance](variance-covariance.llms.md#def-variance) $3/4$ and [covariance](covariance.llms.md#def-cov) $1/4$, and they are not [independent](independence.llms.md#def-indpt).

# 6 KL divergence between two Gaussians

> **NOTE:**
>
> **Exercise 1 (KL divergence between two Gaussians with the same variance)**
>
> Let $\mathbb{f}_1$ be the [density](random-variables.llms.md#def-pdf) of the [Gaussian distribution](random-variables.llms.md#def-normal) $\operatorname{N}\mathopen{}\left(\mu_1, \sigma^2\right)\mathclose{}$, and let $\mathbb{f}_2$ be the density of $\operatorname{N}\mathopen{}\left(\mu_2, \sigma^2\right)\mathclose{}$.
>
> Find the [KL divergence](cross-entropy.llms.md#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_1 \,\Vert\, \mathbb{f}_2\right)\mathclose{}}$, in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat).
>
> > **TIP:**
> >
> > Let $X$ have the [density](random-variables.llms.md#def-pdf) $\mathbb{f}_1$. Then $X - \mu_2 = {\mathopen{}\left(X - \mu_1\right)\mathclose{}} + {\mathopen{}\left(\mu_1 - \mu_2\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 1*.
>
> The two [densities](random-variables.llms.md#def-pdf) have the same normalizing factor. At a value $x$, the [log-likelihood ratio](cross-entropy.llms.md#def-log-likelihood-ratio) is:
>
> $$\begin{aligned}
> &\log \frac{\mathbb{f}_1(x)}{\mathbb{f}_2(x)} \\
> &= \log \frac{\text{e}^{-\frac{{\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2}{2\sigma^2}}}{\text{e}^{-\frac{{\mathopen{}\left(x - \mu_2\right)\mathclose{}}^2}{2\sigma^2}}}
> && \text{(divide out the factor)} \\
> &= \log \text{e}^{-\frac{{\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2}{2\sigma^2}} - \log \text{e}^{-\frac{{\mathopen{}\left(x - \mu_2\right)\mathclose{}}^2}{2\sigma^2}}
> && \text{(log of a quotient)} \\
> &= -\frac{{\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2}{2\sigma^2} + \frac{{\mathopen{}\left(x - \mu_2\right)\mathclose{}}^2}{2\sigma^2}
> && \text{(log of an exponential)} \\
> &= \frac{{\mathopen{}\left(x - \mu_2\right)\mathclose{}}^2 - {\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2}{2\sigma^2}
> && \text{(common denominator)}
> \end{aligned}
> \tag{26}$$
>
> Let $d \stackrel{\text{def}}{=}\mu_1 - \mu_2$, so that $x - \mu_2 = {\mathopen{}\left(x - \mu_1\right)\mathclose{}} + d$. Then the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) is:
>
> $$\begin{aligned}
> &{\mathopen{}\left(x - \mu_2\right)\mathclose{}}^2 - {\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2 \\
> &\quad = \mathopen{}\left({\mathopen{}\left(x - \mu_1\right)\mathclose{}} + d\right)\mathclose{}^2 - {\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2
> && \text{(split } x - \mu_2 \text{)} \\
> &\quad = {\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2 + 2 d {\mathopen{}\left(x - \mu_1\right)\mathclose{}} + d^2 - {\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2
> && \text{(square of a sum)} \\
> &\quad = 2 d {\mathopen{}\left(x - \mu_1\right)\mathclose{}} + d^2
> && \text{(subtract } {\mathopen{}\left(x - \mu_1\right)\mathclose{}}^2 \text{)}
> \end{aligned}
> \tag{27}$$
>
> The [KL divergence](cross-entropy.llms.md#def-kl-divergence) is the [expected](expectation.llms.md#def-expectation) log-likelihood ratio when $X$ has density $\mathbb{f}_1$, so $X$ has mean $\mu_1$. By [linearity of expectation](expectation.llms.md#thm-linearity-expectation), with the [means](expectation.llms.md#def-expectation) and the [variance](variance-covariance.llms.md#def-variance) as [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant):
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_1 \,\Vert\, \mathbb{f}_2\right)\mathclose{}}
> &= {\mathbb{E}_{X \sim \mathbb{f}_1}\mathopen{}\left[\log \frac{\mathbb{f}_1(X)}{\mathbb{f}_2(X)}\right]\mathclose{}}
> && \text{(definition of KL divergence)} \\
> &= {\mathbb{E}_{X \sim \mathbb{f}_1}\mathopen{}\left[\frac{2 d {\mathopen{}\left(X - \mu_1\right)\mathclose{}} + d^2}{2\sigma^2}\right]\mathclose{}}
> && \text{(substitute the log ratio)} \\
> &= \frac{2 d \, {\mathbb{E}_{X \sim \mathbb{f}_1}\mathopen{}\left[X - \mu_1\right]\mathclose{}} + d^2}{2\sigma^2}
> && \text{(linearity of expectation)} \\
> &= \frac{2 d \cdot 0 + d^2}{2\sigma^2}
> && \text{(} X \text{ has mean } \mu_1 \text{)} \\
> &= \frac{d^2}{2\sigma^2}
> && \text{(multiply and add)} \\
> &= \frac{{\mathopen{}\left(\mu_1 - \mu_2\right)\mathclose{}}^2}{2\sigma^2}
> && \text{(} d = \mu_1 - \mu_2 \text{)}
> \end{aligned}
> \tag{28}$$

> **NOTE:**
>
> **Lemma 1 (Two squared Mahalanobis distances differ by a linear term and a constant)**
>
> Let $\mathbf{\Sigma}$ be a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) with [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) $\mathbf{K}$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$ be [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) in $\mathbb{R}^p$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$. Then the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of the two [squared Mahalanobis distances](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared) is:
>
> $$\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2 - \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1)^2
> = 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}},
> \quad \forall\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p
> \tag{29}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$, so that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}$. Then:
>
> $$\begin{aligned}
> &\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2 - \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1)^2 \\
> &\quad = {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}})}^{\top} \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}) - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> && \text{(squared distance)} \\
> &\quad = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> && \text{(multiply out)} \\
> &\quad = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(subtract } {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \text{)} \\
> &\quad = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(} \mathbf{K}\text{ is symmetric)} \\
> &\quad = 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(add the two equal terms)} \\
> &\quad = 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 \text{)}
> \end{aligned}
> \tag{30}$$

> **NOTE:**
>
> **Example 7 (Two squared Mahalanobis distances from one point)**
>
> Let $\mathbf{\Sigma} = \begin{pmatrix}2 & 1 \\ 1 & 2\end{pmatrix}$. Its [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) is $\mathbf{K}= \frac{1}{3} \begin{pmatrix}2 & -1 \\ -1 & 2\end{pmatrix}$. Put one mean at the origin, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, and the other at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 = {(1, -1)}^{\top}$. Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 = {(-1, 1)}^{\top}$. The [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(0, 1)}^{\top}$. The two [squared Mahalanobis distances](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared) are $\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1)^2 = 2/3$ and $\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2 = 14/3$, which differ by $4$. [Figure 4](#fig-mahalanobis-squared-difference) shows both. [Lemma 1](#lem-mahalanobis-squared-difference) gives the same [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference):
>
> $$\begin{aligned}
> 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> &= 2 \cdot 1 + 2
> && \text{(multiply the matrices)} \\
> &= 4
> && \text{(multiply and add)}
> \end{aligned}
> \tag{31}$$
>
> Show code
>
> ``` downlit
> # The points at squared Mahalanobis distance 1 from the origin.
> # Both coordinates have variance 2, and their covariance is 1.
> md_angles <- seq(0, 2 * pi, length.out = 200)
> md_outline <- tibble::tibble(angle = md_angles) |>
>   dplyr::mutate(
>     unit_1 = sqrt(2) * cos(angle),
>     unit_2 = cos(angle) / sqrt(2) + sqrt(3 / 2) * sin(angle)
>   )
>
> md_means <- tibble::tribble(
>   ~`Squared distance`, ~mean_1, ~mean_2, ~squared_distance,
>   "2/3", 0, 0, 2 / 3,
>   "14/3", 1, -1, 14 / 3
> )
> md_ellipses <- md_means |>
>   tidyr::expand_grid(md_outline) |>
>   dplyr::mutate(
>     `First coordinate` = mean_1 + sqrt(squared_distance) * unit_1,
>     `Second coordinate` = mean_2 + sqrt(squared_distance) * unit_2
>   )
> md_mean_aes <- ggplot2::aes(x = mean_1, y = mean_2)
>
> md_ellipses |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `First coordinate`,
>     y = `Second coordinate`,
>     color = `Squared distance`
>   ) +
>   ggplot2::geom_path() +
>   ggplot2::geom_point(md_mean_aes, data = md_means, shape = 4, size = 3) +
>   ggplot2::annotate("point", x = 0, y = 1, size = 2.5) +
>   ggplot2::coord_equal()
> ```
>
> > **NOTE:**
> >
> > [![Two ellipses of the same shape, stretched along the line where the coordinates are equal, that meet at the point (0, 1). The small one is centered at (0, 0), with squared Mahalanobis distance 2/3. The large one is centered at (1, -1), with squared Mahalanobis distance 14/3.](multivariate-gaussian_files/figure-html/fig-mahalanobis-squared-difference-1.png)](multivariate-gaussian_files/figure-html/fig-mahalanobis-squared-difference-1.png "Figure 4: One point and two means. Every point of an ellipse has the same squared Mahalanobis distance from the mean at its center, and both ellipses pass through the point.")
> >
> > Figure 4: One point and two means. Every point of an ellipse has the same squared Mahalanobis distance from the mean at its center, and both ellipses pass through the point.

> **NOTE:**
>
> **Theorem 6 (KL divergence between Gaussians with the same variance matrix is half the squared Mahalanobis distance)**
>
> Let $\mathbb{f}_1$ be the [density](random-variables.llms.md#def-pdf) of the [multivariate Gaussian distribution](#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{\Sigma}\right)\mathclose{}$, and let $\mathbb{f}_2$ be the density of $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2, \mathbf{\Sigma}\right)\mathclose{}$, with the same variance parameter $\mathbf{\Sigma}$. The [KL divergence](cross-entropy.llms.md#def-kl-divergence) of $\mathbb{f}_2$ from $\mathbb{f}_1$, in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat), is half the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared) between the two mean parameters:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_1 \,\Vert\, \mathbb{f}_2\right)\mathclose{}} = \frac{1}{2} \, \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2
> \tag{32}$$

> **NOTE:**
>
> *Proof*. Let $\mathbf{K}$ be the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{\Sigma}$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$. By [Definition 1](#def-mvn), the two [densities](random-variables.llms.md#def-pdf) have the same normalizing factor. At a value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, the [log-likelihood ratio](cross-entropy.llms.md#def-log-likelihood-ratio) is as follows, where [Lemma 1](#lem-mahalanobis-squared-difference) gives the last line:
>
> $$\begin{aligned}
> &\log \frac{\mathbb{f}_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}{\mathbb{f}_2(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})} \\
> &= \log \frac{\text{e}^{-\frac{1}{2} \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1)^2}}{\text{e}^{-\frac{1}{2} \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2}}
> && \text{(divide out the factor)} \\
> &= \log \text{e}^{-\frac{1}{2} \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1)^2}
> && \text{(log of a quotient)} \\
> &\quad - \log \text{e}^{-\frac{1}{2} \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2} \\
> &= -\frac{1}{2} \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1)^2 + \frac{1}{2} \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2
> && \text{(log of an exponential)} \\
> &= \frac{1}{2} \mathopen{}\left(\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2 - \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1)^2\right)\mathclose{}
> && \text{(factor out } \tfrac{1}{2} \text{)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}} + \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(difference)}
> \end{aligned}
> \tag{33}$$
>
> The [KL divergence](cross-entropy.llms.md#def-kl-divergence) is the [expected](expectation.llms.md#def-expectation) log-likelihood ratio when $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has density $\mathbb{f}_1$. Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has mean $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$, by [Theorem 2](#thm-mvn-moments). By [linearity of expectation](expectation.llms.md#thm-linearity-expectation), with the [means](expectation.llms.md#def-expectation) and the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) as [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant):
>
> $$\begin{aligned}
> &{{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_1 \,\Vert\, \mathbb{f}_2\right)\mathclose{}} \\
> &= {\mathbb{E}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \mathbb{f}_1}\mathopen{}\left[\log \frac{\mathbb{f}_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}{\mathbb{f}_2(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}\right]\mathclose{}}
> && \text{(KL divergence)} \\
> &= {\mathbb{E}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \mathbb{f}_1}\mathopen{}\left[{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}} + \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}\right]\mathclose{}}
> && \text{(log ratio)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} {\mathbb{E}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \mathbb{f}_1}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right]\mathclose{}} + \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(linearity)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}} + \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(mean)} \\
> &= \frac{1}{2} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}
> && \text{(the first term is } 0 \text{)} \\
> &= \frac{1}{2} \, \Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2)^2
> && \text{(squared distance)}
> \end{aligned}
> \tag{34}$$

> **NOTE:**
>
> **Example 8 (Two shifts of the same length with different KL divergences)**
>
> Let $\mathbf{\Sigma} = \begin{pmatrix}2 & 1 \\ 1 & 2\end{pmatrix}$. Let $\mathbb{f}_0$ be the [density](random-variables.llms.md#def-pdf) of the [multivariate Gaussian distribution](#def-mvn) $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$. Shift the mean from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= {(1, 1)}^{\top}$, or to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= {(1, -1)}^{\top}$. Both shifts cover a [Euclidean distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) $\sqrt{2}$. [Their squared Mahalanobis distances differ](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#exm-mahalanobis): $\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}})^2 = 2/3$ and $\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}})^2 = 2$. Let $\mathbb{f}_1$ be the density of $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}, \mathbf{\Sigma}\right)\mathclose{}$, and let $\mathbb{f}_2$ be the density of $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}, \mathbf{\Sigma}\right)\mathclose{}$. By [Theorem 6](#thm-kl-gaussian-mahalanobis), the [KL divergences](cross-entropy.llms.md#def-kl-divergence), in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat), are:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_0 \,\Vert\, \mathbb{f}_1\right)\mathclose{}}
> &= \frac{1}{2} \cdot\frac{2}{3} \\
> &= \frac{1}{3} \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_0 \,\Vert\, \mathbb{f}_2\right)\mathclose{}}
> &= \frac{1}{2} \cdot 2 \\
> &= 1
> \end{aligned}
> \tag{35}$$
>
> The two coordinates have positive [covariance](covariance.llms.md#def-cov), so $\mathbb{f}_0$ is spread out along the line $x_2 = x_1$. [Figure 5](#fig-kl-gaussian-mahalanobis) shows both shifts. The shift to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is along that line, where the squared Mahalanobis distance is smaller, so its KL divergence is smaller. In the picture, its two [ellipses](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-ellipse) overlap more.
>
> Show code
>
> ``` downlit
> # Half of the probability of a bivariate Gaussian lies within this
> # Mahalanobis distance of its mean.
> kg_radius_squared <- qchisq(0.5, df = 2)
> kg_radius <- sqrt(kg_radius_squared)
> # Both coordinates have variance 2, and their covariance is 1.
> kg_angles <- seq(0, 2 * pi, length.out = 200)
> kg_outline <- tibble::tibble(angle = kg_angles) |>
>   dplyr::mutate(
>     ellipse_1 = kg_radius * sqrt(2) * cos(angle),
>     ellipse_2 = kg_radius * (cos(angle) / sqrt(2) + sqrt(3 / 2) * sin(angle))
>   )
>
> kg_shifts <- tibble::tribble(
>   ~panel_name, ~mean_1, ~mean_2,
>   "KL divergence 1/3", 1, 1,
>   "KL divergence 1", 1, -1
> ) |>
>   dplyr::mutate(panel = factor(panel_name, levels = panel_name))
> kg_versions <- tibble::tribble(
>   ~Distribution, ~is_shifted,
>   "original", 0,
>   "shifted", 1
> )
> kg_points <- kg_shifts |>
>   tidyr::expand_grid(kg_outline) |>
>   tidyr::expand_grid(kg_versions) |>
>   dplyr::mutate(
>     `First coordinate` = ellipse_1 + is_shifted * mean_1,
>     `Second coordinate` = ellipse_2 + is_shifted * mean_2
>   )
>
> kg_ellipse_aes <- ggplot2::aes(fill = Distribution, color = Distribution)
> kg_arrow_aes <- ggplot2::aes(x = 0, y = 0, xend = mean_1, yend = mean_2)
> kg_arrow_size <- ggplot2::unit(0.1, "inches")
> kg_arrow <- ggplot2::arrow(length = kg_arrow_size)
> kg_facets <- ggplot2::vars(panel)
>
> kg_points |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `First coordinate`, y = `Second coordinate`) +
>   ggplot2::geom_polygon(kg_ellipse_aes, alpha = 0.25) +
>   ggplot2::geom_segment(kg_arrow_aes, data = kg_shifts, arrow = kg_arrow) +
>   ggplot2::facet_wrap(kg_facets) +
>   ggplot2::coord_equal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![Two panels, each with two ellipses of the same shape, stretched along the line where the coordinates are equal, and an arrow from the center of one to the center of the other. On the left, KL divergence one third, the arrow points along the long axis and the ellipses share 57 percent of their area. On the right, KL divergence 1, the arrow points across the long axis and the ellipses share 28 percent of their area.](multivariate-gaussian_files/figure-html/fig-kl-gaussian-mahalanobis-1.png)](multivariate-gaussian_files/figure-html/fig-kl-gaussian-mahalanobis-1.png "Figure 5: A bivariate Gaussian distribution, and the same distribution with its mean shifted by the arrow. Each ellipse holds half of the probability of its distribution. Both arrows have length 1.41.")
> >
> > Figure 5: A bivariate Gaussian distribution, and the same distribution with its mean shifted by the arrow. Each ellipse holds half of the probability of its distribution. Both arrows have length 1.41.

> **NOTE:**
>
> **Corollary 3 (KL divergence between two Gaussians grows with the square of the difference between their means)**
>
> Let $\mathbb{f}_1$ be the [density](random-variables.llms.md#def-pdf) of the [Gaussian distribution](random-variables.llms.md#def-normal) $\operatorname{N}\mathopen{}\left(\mu_1, \sigma^2\right)\mathclose{}$, and let $\mathbb{f}_2$ be the density of $\operatorname{N}\mathopen{}\left(\mu_2, \sigma^2\right)\mathclose{}$, with the same [variance](variance-covariance.llms.md#def-variance) $\sigma^2$. The [KL divergence](cross-entropy.llms.md#def-kl-divergence) of $\mathbb{f}_2$ from $\mathbb{f}_1$, in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat), is:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_1 \,\Vert\, \mathbb{f}_2\right)\mathclose{}} = \frac{{\mathopen{}\left(\mu_1 - \mu_2\right)\mathclose{}}^2}{2\sigma^2}
> \tag{36}$$

> **NOTE:**
>
> *Proof*. Take $p = 1$ in [Theorem 6](#thm-kl-gaussian-mahalanobis). The [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) is then the $1 \times 1$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with entry $\sigma^2$, so its [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) has entry $1/\sigma^2$, and the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared) between the [means](expectation.llms.md#def-expectation) is ${\mathopen{}\left(\mu_1 - \mu_2\right)\mathclose{}}^2 / \sigma^2$. Half of it is [Equation 36](#eq-kl-gaussian-univariate-result).

> **NOTE:**
>
> **Example 9 (Doubling the difference between two means)**
>
> Let $\mathbb{f}_0$, $\mathbb{f}_1$, and $\mathbb{f}_2$ be the [densities](random-variables.llms.md#def-pdf) of $\operatorname{N}\mathopen{}\left(0, 9\right)\mathclose{}$, $\operatorname{N}\mathopen{}\left(3, 9\right)\mathclose{}$, and $\operatorname{N}\mathopen{}\left(6, 9\right)\mathclose{}$. Their [standard deviation](variance-covariance.llms.md#def-sd) is $3$, so the [mean](expectation.llms.md#def-expectation) of $\mathbb{f}_1$ is one standard deviation above the mean of $\mathbb{f}_0$, and the mean of $\mathbb{f}_2$ is two above it. By [Corollary 3](#cor-kl-gaussian-univariate), the [KL divergences](cross-entropy.llms.md#def-kl-divergence), in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat), are:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_0 \,\Vert\, \mathbb{f}_1\right)\mathclose{}}
> &= \frac{(0 - 3)^2}{2 \cdot 9} \\
> &= \frac{1}{2} \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(\mathbb{f}_0 \,\Vert\, \mathbb{f}_2\right)\mathclose{}}
> &= \frac{(0 - 6)^2}{2 \cdot 9} \\
> &= 2
> \end{aligned}
> \tag{37}$$
>
> Doubling the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between the [means](expectation.llms.md#def-expectation) multiplies the KL divergence by four. [Figure 6](#fig-kl-gaussian-univariate) shows the three densities.
>
> Show code
>
> ``` downlit
> ku_sd <- 3
> ku_densities <- tibble::tribble(
>   ~Density, ~mean_value,
>   "Mean 0", 0,
>   "Mean 3", 3,
>   "Mean 6", 6
> )
> ku_values <- seq(-10, 16, length.out = 400)
> ku_grid <- tibble::tibble(Value = ku_values)
> ku_curves <- ku_densities |>
>   tidyr::expand_grid(ku_grid) |>
>   dplyr::mutate(`Probability density` = dnorm(Value, mean_value, ku_sd))
> ku_line_aes <- ggplot2::aes(xintercept = mean_value, color = Density)
>
> ku_curves |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = Value, y = `Probability density`, color = Density) +
>   ggplot2::geom_line() +
>   ggplot2::geom_vline(
>     ku_line_aes,
>     data = ku_densities,
>     linetype = "dashed",
>     show.legend = FALSE
>   ) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![Three bell curves of the same width and height, centered at 0, 3, and 6. The curves centered at 0 and 3 overlap more than the curves centered at 0 and 6.](multivariate-gaussian_files/figure-html/fig-kl-gaussian-univariate-1.png)](multivariate-gaussian_files/figure-html/fig-kl-gaussian-univariate-1.png "Figure 6: Three Gaussian densities with standard deviation 3. The dashed lines are at their means.")
> >
> > Figure 6: Three Gaussian densities with standard deviation 3. The dashed lines are at their means.

# Definitions on this page

- [Definition 1 (Multivariate normal distribution (multivariate Gaussian distribution))](#def-mvn)

# References

\[1\]

Wikipedia contributors, “Multivariate normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Multivariate_normal_distribution>

Back to top
