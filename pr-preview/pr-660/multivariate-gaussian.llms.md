# The multivariate Gaussian distribution

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-23 10:14:50 (PST)

> **NOTE:**
>
> *Remark*. On this page, $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ denotes the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) $\Delta_{\mathbf{\Sigma}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ with respect to $\mathbf{\Sigma}$, since $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $\mathbf{\Sigma}$ are fixed in each result that uses it:
>
> $$\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \sqrt{{{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}.
> \tag{1}$$
>
> The [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) is defined because the [quadratic form under it is nonnegative](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#lem-mahalanobis-nonneg).

> **NOTE:**
>
> **Definition 1 (Multivariate normal distribution (multivariate Gaussian distribution))** A $p \times 1$ random vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, \ldots, X_p)}^{\top}$ has the **multivariate normal [distribution](random-variables.llms.md#def-distribution)** (or **multivariate Gaussian distribution**) with mean parameter $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} \in \mathbb{R}^p$ and variance parameter $\mathbf{\Sigma}$, a $p \times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), written $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, if $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has joint density:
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
> && \text{(substitute into the multivariate normal density)} \\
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
> > Figure 1: The [density](random-variables.llms.md#def-pdf) of $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ in the example, with [variances](variance-covariance.llms.md#def-variance) $1$ and [covariance](variance-covariance.llms.md#def-cov) $0.8$. Its horizontal slices are ellipses stretched along $x_2 = x_1$.

> **NOTE:**
>
> *Remark*. A joint density of $p$ random variables is the $p$-variable analogue of a [joint density](random-variables.llms.md#def-joint-pdf) of two: a non-negative function on $\mathbb{R}^p$ whose integral over any region $A \subseteq \mathbb{R}^p$ is $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in A)$.
>
> The density is well defined because $\mathbf{\Sigma}$ is positive definite:
>
> - $\mathbf{\Sigma}$ has an [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) $\mathbf{K}$, and $\mathbf{K}$ is positive definite ([positive definite matrices have positive definite inverses](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-pd-inverse)), and
> - ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}} > 0$, because $\mathbf{K}/ \tau$ is positive definite when $\tau > 0$ and [positive definite matrices have positive determinants](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#cor-det-pd), so the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}}$ is a positive number.

> **NOTE:**
>
> **Theorem 1 (The multivariate normal density integrates to 1)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ ([Definition 1](#def-mvn)), then the density in [Definition 1](#def-mvn) integrates to 1 over $\mathbb{R}^p$.

> **NOTE:**
>
> **Theorem 2 (The mean and variance of the multivariate normal distribution)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ ([Definition 1](#def-mvn)), then $\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ (the [expectation of a random vector](expectation.llms.md#def-expectation-matrix)), and ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \mathbf{\Sigma}$ (the [variance of a random vector](variance-covariance.llms.md#def-cov-vec-x)).

> **NOTE:**
>
> *Remark*. The proof changes variables in a $p$-dimensional integral, which these notes do not develop; see [\[1\]](#ref-wikipedia_multivariate_normal_distribution). As with the univariate [normal distribution](random-variables.llms.md#thm-normal-moments), these facts are where the parameters’ names come from. They also show why $\mathbf{\Sigma}$ must at least be [positive semidefinite](variance-covariance.llms.md#thm-vcov-psd); requiring it to be positive definite rules out cases like [a variance matrix that is not positive definite](variance-covariance.llms.md#exm-vcov-singular), which has no joint density.

> **NOTE:**
>
> **Example 2 (The univariate normal is the case** $p = 1$) With $p = 1$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} = (\mu)$, and $\mathbf{\Sigma} = (\sigma^2)$ for $\sigma^2> 0$, the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{\Sigma}$ is $\mathbf{K}= (1/\sigma^2)$, so $\mathbf{K}/ \tau = (1 / (\tau \sigma^2))$ and ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}} = 1 / (\tau \sigma^2)$ ([determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant), $p = 1$). The [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) satisfies $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2 = (x - \mu)^2 / \sigma^2$, so the [density](random-variables.llms.md#def-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is:
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= {\mathopen{}\left(\frac{1}{\tau \sigma^2}\right)\mathclose{}}^{1/2}
> \text{e}^{-\frac{1}{2} \cdot\frac{(x - \mu)^2}{\sigma^2}}
> && \text{(substitute into the multivariate normal density)} \\
> &= \frac{1}{\sigma\sqrt{\tau}} \text{e}^{-\frac{(x - \mu)^2}{2\sigma^2}}
> && \text{(simplify)} \\
> &= \frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{(x - \mu)^2}{2\sigma^2}}
> && \text{(} \tau = 2\pi \text{)}
> \end{aligned}
> \tag{4}$$
>
> which is the [normal density](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$.

> **NOTE:**
>
> **Corollary 1 (The multivariate normal density decreases with Mahalanobis distance)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, then:
>
> $$\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \frac{1}{(2\pi)^{p/2} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{1/2}} \text{e}^{-\frac{\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2}{2}}
> \tag{5}$$
>
> where $\Delta$ is the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ with respect to $\mathbf{\Sigma}$, and $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})^2$ is the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared). So the density is highest at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$, decreases as $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ increases, and is the same at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with the same $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$.

> **NOTE:**
>
> *Proof*. In [Definition 1](#def-mvn), $\mathbf{K}= {\mathbf{\Sigma}^{-1}}$, so $\mathbf{K}\mathbf{\Sigma}$ is the [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) $\mathbf{I}$. By the [determinant of a product](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-product), ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}} = {\det\mathopen{}\left(\mathbf{I}\right)\mathclose{}} = 1$, so ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} = 1 / {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}$. The normalizing factor in [Definition 1](#def-mvn) then simplifies, using the [determinant of a scalar multiple](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-scalar-multiple) in the first step:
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
> \tag{6}$$
>
> Substituting this factor into [Definition 1](#def-mvn) gives the displayed [joint density](random-variables.llms.md#def-joint-pdf). The function $\delta\mapsto \text{e}^{-\delta^2/2}$ decreases on $\delta\ge 0$, and $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 0$ only at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$, because the [quadratic form under the square root is zero only there](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#lem-mahalanobis-nonneg).

> **NOTE:**
>
> **Example 3 (Elliptical contours of a bivariate normal density)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ with $\mathbf{\Sigma} = \begin{pmatrix}2 & 1 \\ 1 & 2\end{pmatrix}$, which has [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) $3$ and $1$, with [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_1 = \frac{1}{\sqrt{2}}{(1, 1)}^{\top}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_2 = \frac{1}{\sqrt{2}}{(1, -1)}^{\top}$ ([an eigendecomposition example](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#exm-spectral)). By [Corollary 1](#cor-mvn-mahalanobis), the [density](random-variables.llms.md#def-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the same at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with the same $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. For this $\mathbf{\Sigma}$, the [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 1$ form an [ellipse](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-ellipse) stretched along ${(1, 1)}^{\top}$, with half-length $\sqrt{3}$, and squeezed along ${(1, -1)}^{\top}$, with half-length $1$ ([elliptical contours of the Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#exm-mahalanobis-eigen)). So the density is [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) on that ellipse, and is higher inside it than outside it. The ellipse leans along ${(1, 1)}^{\top}$: $X_1$ and $X_2$ tend to be large together, so they are positively correlated ([Figure 2](#fig-mahalanobis-eigen)).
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

> **NOTE:**
>
> **Theorem 3 (A multivariate normal vector with diagonal variance has independent normal components)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ and $\mathbf{\Sigma}$ is diagonal with diagonal elements $\sigma^2_1, \ldots, \sigma^2_p$, then:
>
> - the joint density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the product of the [normal densities](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$, $i = 1, \ldots, p$,
> - each $X_i \sim {\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$, and
> - $X_1, \ldots, X_p$ are [independent](independence.llms.md#def-indpt).

> **NOTE:**
>
> *Proof*. By the [determinant of a diagonal matrix](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-diagonal), $\det(\mathbf{\Sigma}) = \prod_{i=1}^p \sigma^2_i$, so $\det(\mathbf{\Sigma})^{1/2} = \prod_{i=1}^p \sigma_i$. Substitute this [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) into [Corollary 1](#cor-mvn-mahalanobis), using the [Mahalanobis distance for a diagonal matrix](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#exm-mahalanobis-special) for the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form):
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \frac{1}{(2\pi)^{p/2} \prod_{i=1}^p \sigma_i}
> \text{e}^{-\frac{1}{2} \sum_{i=1}^p\frac{(x_i - \mu_i)^2}{\sigma^2_i}}
> && \text{(substitute)} \\
> &= \prod_{i=1}^p \frac{1}{\sigma_i \sqrt{2\pi}}
> \text{e}^{-\frac{(x_i - \mu_i)^2}{2\sigma^2_i}}
> && \text{(} \text{e}^{a + b} = \text{e}^{a}\text{e}^{b} \text{)}
> \end{aligned}$$
>
> which is the product of the ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$ densities. Integrating out every coordinate except $x_i$, each other factor integrates to 1 ([the normal density integrates to 1](random-variables.llms.md#thm-normal-density)), leaving the ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$ density as the density of $X_i$ ([marginal density from a joint density](random-variables.llms.md#thm-marginal-density), with $p$ variables). So the joint density is the product of the marginal densities, and the components are independent by [the factorization theorem for densities](independence.llms.md#thm-indpt-density), extended to $p$ variables as its remark describes.

> **NOTE:**
>
> **Corollary 2 (For a multivariate normal vector, uncorrelated components are independent)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, then $X_1, \ldots, X_p$ are independent if and only if $\mathbf{\Sigma}$ is diagonal, that is, if and only if ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}} = 0$ for every $i \neq j$.

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-mvn-moments), ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \mathbf{\Sigma}$, whose $(i,j)$-th element is ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$ (by the [definition of the variance matrix](variance-covariance.llms.md#def-cov-vec-x)). If $\mathbf{\Sigma}$ is diagonal, the components are independent by [Theorem 3](#thm-mvn-diagonal-indpt). If the components are independent, then:
>
> - each pair $X_i, X_j$ with $i \neq j$ is independent,
> - each $X_i$ is continuous, with the density left after integrating out the other coordinates of the joint density ([marginal density from a joint density](random-variables.llms.md#thm-marginal-density), with $p$ variables), and
> - ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$, because ${\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}}$, the $(i,i)$-th element of $\mathbf{\Sigma}$, is defined, and a [variance](variance-covariance.llms.md#def-variance) is defined only when ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$.
>
> So $\mathbf{\Sigma}$ is diagonal by [independent components give a diagonal variance matrix](variance-covariance.llms.md#cor-vcov-indpt-diagonal).

> **NOTE:**
>
> *Remark*. In general, uncorrelated random variables need not be independent ([an example](variance-covariance.llms.md#exm-uncorrelated-not-indpt)). [Corollary 2](#cor-mvn-uncorrelated-indpt) needs the whole vector to be multivariate normal: two random variables that are each normal and uncorrelated can still be dependent (<https://en.wikipedia.org/wiki/Normally_distributed_and_uncorrelated_does_not_imply_independent>).

> **NOTE:**
>
> **Theorem 4 (The conditional distribution of a block of a multivariate Gaussian vector)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ have the [multivariate normal distribution](#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, cut into $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{bmatrix} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 \\ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2 \end{bmatrix}$ with $k$ and $m$ elements, and cut $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $\mathbf{\Sigma}$ to match:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}} = \begin{bmatrix} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1 \\ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 \end{bmatrix},
> \quad
> \mathbf{\Sigma}
> = \begin{bmatrix}
> \mathbf{\Sigma}_{11} & \mathbf{\Sigma}_{12} \\
> \mathbf{\Sigma}_{21} & \mathbf{\Sigma}_{22}
> \end{bmatrix}.$$
>
> Let $\mathbf{S} = \mathbf{\Sigma}_{22} - \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}$. Then, given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$,
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2 \mid \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1
> \sim \operatorname{N}_m\mathopen{}\left(
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1),
> \mathbf{S}\right)\mathclose{}.$$

> **NOTE:**
>
> *Proof*. $\mathbf{\Sigma}$ is positive definite, so by [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse), $\mathbf{S}$ is positive definite, and ${\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$ has [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) $\mathbf{\Omega}_{ij}$ with
>
> $$\mathbf{\Omega}_{22} = {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1},
> \quad
> \mathbf{\Omega}_{21} = -{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.$$
>
> Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$. The [conditional density](random-variables.llms.md#def-cond-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ is the [joint density](random-variables.llms.md#def-joint-pdf) divided by the [marginal density](random-variables.llms.md#def-marginal) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$, and the marginal density does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. So as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, the conditional density equals the joint density times a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, and the joint density is a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ times $e$ raised to
>
> $$\begin{aligned}
> -\frac{1}{2}\mathopen{}\left(
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}\mathbf{\Omega}_{11}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{21}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{22}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2\right)\mathclose{}.
> \end{aligned}$$
>
> The first summand does not involve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, so its contribution to the joint density is a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. Substituting $\mathbf{\Omega}_{21}$ and $\mathbf{\Omega}_{22}$ into the other two summands:
>
> $$\begin{aligned}
> 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{21}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{22}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2
> - 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> && \text{(substitute)} \\
> &= {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}
> - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}
> && \text{(complete the square, with } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 \text{)}
> \end{aligned}$$
>
> The last summand does not involve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ either. Since $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}$, the conditional density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2$ equals a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, times
>
> $$\text{e}^{-\frac{1}{2}
> {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}\right)\mathclose{}}^{\top}
> {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}
> \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}\right)\mathclose{}},$$
>
> which has the form of the $\operatorname{N}_m\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}, \mathbf{S}\right)\mathclose{}$ [density](random-variables.llms.md#def-pdf). A conditional density integrates to 1, so the factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ must be the normalizing factor of that density.

> **NOTE:**
>
> **Example 4 (The conditional distribution of one element of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. Here $\mathbf{\Sigma}_{11} = [1]$, $\mathbf{\Sigma}_{21} = [\rho]$ and $\mathbf{\Sigma}_{22} = [1]$, so $\mathbf{S} = [1 - \rho^2]$. By [Theorem 4](#thm-mvn-conditional):
>
> $$X_2 \mid X_1 = x_1 \sim {\operatorname{N}\mathopen{}\left(\rho x_1, 1 - \rho^2\right)\mathclose{}}.$$
>
> At $\rho = 0$ the conditional law of $X_2$ is ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ for every $x_1$, which is the [marginal distribution](random-variables.llms.md#def-marginal) of $X_2$, as it must be for [independent](independence.llms.md#def-indpt) elements ([Theorem 3](#thm-mvn-diagonal-indpt)).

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
> \mathbf{\Omega}_{21} = -{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.$$
>
> The first block row of $\mathbf{\Sigma}\mathbf{\Omega} = \mathbf{I}$ gives $\mathbf{\Sigma}_{11}\mathbf{\Omega}_{11} + \mathbf{\Sigma}_{12}\mathbf{\Omega}_{21} = \mathbf{I}$, so, using $\mathbf{\Sigma}_{12} = {\mathbf{\Sigma}_{21}}^{\top}$,
>
> $$\mathbf{\Omega}_{11}
> = {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1} - {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}\mathbf{\Omega}_{21}
> = {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1} + {\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.$$
>
> Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$. The [joint density](random-variables.llms.md#def-joint-pdf) in [Definition 1](#def-mvn) is a normalizing factor times $e$ raised to $-1/2$ times
>
> $$\begin{aligned}
> &{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}\mathbf{\Omega}_{11}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{21}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}\mathbf{\Omega}_{22}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}
> - 2{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}
> + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2
> && \text{(substitute } \mathbf{\Omega}_{11}\text{, } \mathbf{\Omega}_{21}\text{, } \mathbf{\Omega}_{22} \text{)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1
> + {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}^{\top}{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}.
> && \text{(complete the square)}
> \end{aligned}$$
>
> The [marginal density](random-variables.llms.md#def-marginal) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1$ is the joint density [integrated](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. The first summand does not involve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, and $\mathbf{S}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), so by [Theorem 1](#thm-mvn-density-integral) integrating the factor from the second summand over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ gives a number that does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$. So the marginal density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1$ equals a factor free of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ times
>
> $$\text{e}^{-\frac{1}{2}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1},$$
>
> which has the form of the $\operatorname{N}_k\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{\Sigma}_{11}\right)\mathclose{}$ [density](random-variables.llms.md#def-pdf). A marginal density integrates to 1, so that factor must be the normalizing factor of that density.

> **NOTE:**
>
> **Example 5 (The marginal distribution of the two end elements of a chain of three Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be the [Gaussian](random-variables.llms.md#def-normal) vector of [Example 12](#exm-precision-zero-cind), with ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \frac{1}{4} \begin{pmatrix}3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3\end{pmatrix}.$$
>
> Take $J = \{1, 3\}$. By [Theorem 5](#thm-mvn-marginal), keeping the entries in positions 1 and 3,
>
> $${(X_1, X_3)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \frac{1}{4}\begin{pmatrix}3 & 1 \\ 1 & 3\end{pmatrix}\right)\mathclose{}.$$
>
> So $X_1$ and $X_3$ each have [variance](variance-covariance.llms.md#def-variance) $3/4$ and [covariance](variance-covariance.llms.md#def-cov) $1/4$, and they are not [independent](independence.llms.md#def-indpt), although they are [conditionally independent given](independence.llms.md#def-cind-continuous) $X_2$.

> **NOTE:**
>
> **Definition 2 (Conditional precision)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a $p \times 1$ [multivariate Gaussian](#def-mvn) vector, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th element. The **conditional precision** of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$ is the [precision](variance-covariance.llms.md#def-precision) computed from the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$:
>
> $$\kappa\mathopen{}\left(X_i \mid \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}
> \stackrel{\text{def}}{=}{\mathopen{}\left({{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}}}\right)\mathclose{}}^{-1}.$$

> **NOTE:**
>
> **Example 6 (The conditional precision of one element of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. By [Example 4](#exm-mvn-conditional), $X_1$ given $X_2 = x_2$ has [variance](variance-covariance.llms.md#def-variance) $1 - \rho^2$, so the [conditional precision](#def-conditional-precision) of $X_1$ given $X_2 = x_2$ is
>
> $$\frac{1}{1 - \rho^2}.$$

> **NOTE:**
>
> **Definition 3 (Coprecision)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a $p \times 1$ [multivariate Gaussian](#def-mvn) vector with $p \ge 2$, let $i \ne j$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th and $j$th elements. The **coprecision** of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$ is defined through their [conditional covariance](variance-covariance.llms.md#def-cond-cov) and their [conditional variances](variance-covariance.llms.md#def-cond-variance) as
>
> $$\frac{-{{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}}
> {{{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}{{\operatorname{Var}\mathopen{}\left(X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> - \mathopen{}\left({{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}\right)\mathclose{}^2}.$$

> **NOTE:**
>
> **Example 7 (The coprecision of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. With no other elements to condition on, the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_1$ and $X_2$ are both 1 and their [conditional covariance](variance-covariance.llms.md#def-cond-cov) is $\rho$, so the [coprecision](#def-coprecision) of $X_1$ and $X_2$ is
>
> $$\frac{-\rho}{1 \cdot 1 - \rho^2}
> = \frac{-\rho}{1 - \rho^2}.$$

> **NOTE:**
>
> **Theorem 6 (A Gaussian vector’s concentration matrix is the inverse of its variance parameter)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has the [multivariate normal distribution](#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, then the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{\Sigma}$:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}.
> \tag{7}$$

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-mvn-moments), the [variance matrix](variance-covariance.llms.md#def-cov-vec-x) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \mathbf{\Sigma}$, which [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) by [Definition 1](#def-mvn). So by the [definition of the concentration matrix](variance-covariance.llms.md#def-precision-matrix), $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left({\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}\right)\mathclose{}}^{-1} = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$.

> **NOTE:**
>
> **Example 8 (The concentration matrix of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. By [Theorem 6](#thm-precision-matrix-inverse), the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}$, which [an example on the variance page](variance-covariance.llms.md#exm-precision-matrix) computes:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \frac{1}{1 - \rho^2} \begin{pmatrix}1 & -\rho \\ -\rho & 1\end{pmatrix}.
> \tag{8}$$

> **NOTE:**
>
> **Theorem 7 (A Gaussian vector’s concentration matrix holds its conditional precisions and coprecisions)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has the [multivariate Gaussian distribution](#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, then the $i$th [diagonal](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) element of its [concentration matrix](variance-covariance.llms.md#def-precision-matrix) $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [conditional precision](#def-conditional-precision) of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$,
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii} = \kappa\mathopen{}\left(X_i \mid \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{},
> \tag{9}$$
>
> and, for $i \ne j$, its $(i, j)$ element is the [coprecision](#def-coprecision) of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} =
> \frac{-{{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}}
> {{{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}{{\operatorname{Var}\mathopen{}\left(X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> - \mathopen{}\left({{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}\right)\mathclose{}^2}.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. Let $\mathbf{\Omega} = \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$, which is ${\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$ by [Theorem 6](#thm-precision-matrix-inverse). Reordering the elements of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ reorders the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) and [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) of $\mathbf{\Sigma}$ and of $\mathbf{\Omega}$ in the same way, so for each $i$ and $j$ we may take $X_i$ and $X_j$ to be the last two elements.
>
> Cut $\mathbf{\Sigma}$ into [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) with the first $p - 2$ elements in the first block. By [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse), the last $2 \times 2$ block of $\mathbf{\Omega}$ is ${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}$, where $\mathbf{S}$ is the [Schur complement](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-schur-complement) of the first block of $\mathbf{\Sigma}$. By [Theorem 4](#thm-mvn-conditional), $\mathbf{S}$ is the [variance matrix](variance-covariance.llms.md#def-cov-vec-x) of ${(X_i, X_j)}^{\top}$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, so the [diagonal](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) elements $v_i$ and $v_j$ of $\mathbf{S}$ are the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_i$ and $X_j$, and its off-diagonal element $c_{ij}$ is their [conditional covariance](variance-covariance.llms.md#def-cond-cov). The [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of a $2 \times 2$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) gives the off-diagonal element of $\mathbf{\Omega}$:
>
> $$\begin{aligned}
> \mathbf{\Omega}_{ij}
> &= \mathopen{}\left({\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\right)\mathclose{}_{12}
> && \text{(last block of } \mathbf{\Omega} \text{)} \\
> &= \frac{-c_{ij}}{v_i v_j - c_{ij}^2}
> && \text{(inverse of a } 2 \times 2 \text{ matrix)}
> \end{aligned}$$
>
> which is the [coprecision](#def-coprecision) of $X_i$ and $X_j$.
>
> Taking $X_i$ alone as the last element, the last $1 \times 1$ block of $\mathbf{\Omega}$ is ${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}$, where by [Theorem 4](#thm-mvn-conditional) $\mathbf{S}$ is the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$. So $\mathbf{\Omega}_{ii}$ is the inverse of that conditional variance, which is the [conditional precision](#def-conditional-precision) of $X_i$.

> **NOTE:**
>
> **Example 9 (The entries of a bivariate Gaussian concentration matrix)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. By [Example 8](#exm-precision-matrix-inverse), the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) $1 / (1 - \rho^2)$ and [off-diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-off-diagonal-entry) $-\rho / (1 - \rho^2)$. These match [Theorem 7](#thm-precision-matrix-entries): by [Example 6](#exm-conditional-precision), the [conditional precision](#def-conditional-precision) of each element given the other is $1 / (1 - \rho^2)$, and by [Example 7](#exm-coprecision), the [coprecision](#def-coprecision) of $X_1$ and $X_2$ is $-\rho / (1 - \rho^2)$.

> **NOTE:**
>
> **Theorem 8 (The concentration matrix gives the multivariate Gaussian density without a matrix inverse)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has the [multivariate Gaussian distribution](#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$, or $\mathbf{K}$ for short, is its [concentration matrix](variance-covariance.llms.md#def-precision-matrix), then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has [joint density](random-variables.llms.md#def-joint-pdf):
>
> $$\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) =
> \frac{{\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}}^{1/2}}{(2\pi)^{p/2}}
> \text{e}^{-\frac{1}{2} {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})}^{\top} \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})},
> \quad \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. By [Theorem 6](#thm-precision-matrix-inverse), $\mathbf{K}= {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$, so ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} = 1 / {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}$ (the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of an [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the determinant). Substituting both into the [joint density](random-variables.llms.md#def-joint-pdf) of [Corollary 1](#cor-mvn-mahalanobis), with the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) written out by [Equation 1](#eq-mahalanobis-shorthand):
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \frac{1}{(2\pi)^{p/2} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{1/2}}
> \text{e}^{-\frac{1}{2} {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})}^{\top} {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})}
> && \text{(the multivariate Gaussian density)} \\
> &= \frac{{\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}}^{1/2}}{(2\pi)^{p/2}}
> \text{e}^{-\frac{1}{2} {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})}^{\top} \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}})}
> && \text{(substitute } {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1} = \mathbf{K}\text{ and } 1 / {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}} = {\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} \text{)}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Example 10 (A bivariate Gaussian density from its concentration matrix)** Take the [Gaussian](#def-mvn) vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ of [Example 1](#exm-mvn-bivariate), with $\mathbf{\Sigma} = \begin{pmatrix}1 & 0.8 \\ 0.8 & 1\end{pmatrix}$. By [Example 8](#exm-precision-matrix-inverse) with $\rho = 0.8$, its [concentration matrix](variance-covariance.llms.md#def-precision-matrix) is
>
> $$\mathbf{K}= \frac{1}{0.36} \begin{pmatrix}1 & -0.8 \\ -0.8 & 1\end{pmatrix},
> \tag{13}$$
>
> so ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} = (1 - 0.8^2) / 0.36^2 = 1 / 0.36$. At $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$, the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) is
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}
> &= \frac{1}{0.36} (1 - 0.8 - 0.8 + 1)
> && \text{(multiply out)} \\
> &= \frac{0.4}{0.36} = \frac{10}{9}
> && \text{(simplify)}
> \end{aligned}
> \tag{14}$$
>
> so by [Theorem 8](#thm-mvn-density-precision) the [density](random-variables.llms.md#def-pdf) there is
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> &= \frac{(1 / 0.36)^{1/2}}{2\pi} \text{e}^{-\frac{1}{2} \cdot\frac{10}{9}}
> && \text{(substitute into the concentration-matrix form)} \\
> &= \frac{1}{0.6 \cdot 2\pi} \text{e}^{-\frac{5}{9}}
> && \text{(simplify)}
> \end{aligned}
> \tag{15}$$
>
> which is about 0.152. At $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ the [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is $0$, and the density is $1 / (0.6 \cdot 2\pi)$, the peak value that [Example 1](#exm-mvn-bivariate) found from $\mathbf{\Sigma}$. Written with the concentration matrix, the density needs no [matrix inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse), because $\mathbf{K}$ appears in the density as it is.
>
> [Figure 3](#fig-mvn-density-precision) draws this density in two ways. [Figure 3 (a)](#fig-mvn-density-precision-contour) marks $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$ on contours of this density. [Figure 3 (b)](#fig-mvn-density-precision-surface) shows the density as a surface.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > mdp_grid_values <- seq(-3, 3, length.out = 121)
> > mdp_density_grid <-
> >   tidyr::expand_grid(x1 = mdp_grid_values, x2 = mdp_grid_values) |>
> >   dplyr::mutate(
> >     quad_form = (x1^2 - 1.6 * x1 * x2 + x2^2) / 0.36,
> >     exponent = -quad_form / 2,
> >     density = exp(exponent) / (0.6 * 2 * pi)
> >   )
> > mdp_points_used <- dplyr::tribble(
> >   ~x1, ~x2,
> >   0, 0,
> >   1, 1
> > )
> >
> > mdp_density_grid |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_contour(mapping = ggplot2::aes(z = density)) +
> >   ggplot2::geom_point(data = mdp_points_used, size = 3, color = "#D55E00") +
> >   ggplot2::coord_equal()
> > ```
> >
> > [![Elliptical contours stretched along a rising diagonal, with one point marked at the center and another at (1, 1).](multivariate-gaussian_files/figure-html/mvn-density-precision-contour-plot-1.png)](multivariate-gaussian_files/figure-html/mvn-density-precision-contour-plot-1.png "Figure 3 (a): Contours, with both marks")
> >
> > \(a\) Contours, with both marks
> >
> > Show code
> >
> > ``` downlit
> > mdp_x2_count <- length(mdp_grid_values)
> > mdp_axis_names <- names(mdp_density_grid)
> > # expand_grid() varies x2 fastest, so each matrix row holds one x1 value
> > mdp_density_matrix <- matrix(
> >   mdp_density_grid$density, ncol = mdp_x2_count, byrow = TRUE
> > )
> > mdp_kept <- seq(1, mdp_x2_count, by = 3)
> > mdp_axis <- mdp_grid_values[mdp_kept]
> > mdp_heights <- mdp_density_matrix[mdp_kept, mdp_kept]
> > mdp_height_name <- mdp_axis_names[mdp_axis_names == "density"]
> > persp(
> >   mdp_axis, mdp_axis, mdp_heights,
> >   theta = -45, phi = 25,
> >   col = "#9CC3E4", border = "#0072B2",
> >   xlab = mdp_axis_names[[1]], ylab = mdp_axis_names[[2]],
> >   zlab = mdp_height_name,
> >   ticktype = "detailed"
> > )
> > ```
> >
> > [![Surface plot of the density: a single bell-shaped peak of height about 0.265 at the center, stretched along the rising diagonal.](multivariate-gaussian_files/figure-html/mvn-density-precision-surface-plot-1.png)](multivariate-gaussian_files/figure-html/mvn-density-precision-surface-plot-1.png "Figure 3 (b): Surface")
> >
> > \(b\) Surface
> >
> > Figure 3: Contours and surface of the [density](random-variables.llms.md#def-pdf)

> **NOTE:**
>
> **Corollary 3 (The Gaussian density in terms of the precision)** If $X$ has the [Gaussian distribution](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$, and $\kappa= 1 / \sigma^2$, then $\kappa$ is the [precision](variance-covariance.llms.md#def-precision) of $X$, and $X$ has [density](random-variables.llms.md#def-pdf):
>
> $$\mathbb{p}(X = x) = \sqrt{\frac{\kappa}{2\pi}} \text{e}^{-\frac{\kappa}{2} (x - \mu)^2}, \quad x \in \mathbb{R}.$$

> **NOTE:**
>
> *Proof*. By [Example 2](#exm-mvn-univariate), $X$ is the case $p = 1$ of the [multivariate Gaussian distribution](#def-mvn), with $\mathbf{\Sigma} = (\sigma^2)$. By [the mean and variance of the Gaussian distribution](random-variables.llms.md#thm-normal-moments), ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \sigma^2$, so the [precision](variance-covariance.llms.md#def-precision) of $X$ is $1 / \sigma^2= \kappa$. By [Theorem 6](#thm-precision-matrix-inverse), the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) of $X$ is the $1 \times 1$ [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $(\sigma^2)$, which is $\mathbf{K}= (\kappa)$, so by [Theorem 8](#thm-mvn-density-precision) with $p = 1$:
>
> $$\begin{aligned}
> \mathbb{p}(X = x)
> &= \frac{\kappa^{1/2}}{(2\pi)^{1/2}} \text{e}^{-\frac{1}{2} (x - \mu) \kappa(x - \mu)}
> && \text{(substitute into the concentration-matrix form)} \\
> &= \sqrt{\frac{\kappa}{2\pi}} \text{e}^{-\frac{\kappa}{2} (x - \mu)^2}
> && \text{(simplify)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Example 11 (A Gaussian density with precision 4)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(0, 1/4\right)\mathclose{}}$, the [Gaussian distribution](random-variables.llms.md#def-normal) with [variance](variance-covariance.llms.md#def-variance) $1/4$, so its [precision](variance-covariance.llms.md#def-precision) is $\kappa= 4$. By [Corollary 3](#cor-normal-density-precision), its [density](random-variables.llms.md#def-pdf) at $x = 1$ is
>
> $$\begin{aligned}
> \mathbb{p}(X = 1)
> &= \sqrt{\frac{4}{2\pi}} \text{e}^{-\frac{4}{2} (1 - 0)^2}
> && \text{(substitute into the precision form)} \\
> &= \sqrt{\frac{2}{\pi}} \text{e}^{-2}
> && \text{(simplify)}
> \end{aligned}$$
>
> which is about 0.108. The variance form of the [Gaussian density](random-variables.llms.md#def-normal) gives the same value, since $\sigma= 1/2$ makes $\frac{1}{\sigma\sqrt{2\pi}} = \frac{2}{\sqrt{2\pi}} = \sqrt{\frac{2}{\pi}}$ and $\frac{(1 - 0)^2}{2 \cdot(1/4)} = 2$. R’s [`dnorm()`](https://rdrr.io/r/stats/Normal.html) takes the [standard deviation](variance-covariance.llms.md#def-sd), $1/\sqrt{\kappa} = 1/2$: `dnorm(1, mean = 0, sd = 1 / 2)` is 0.108.

> **NOTE:**
>
> **Theorem 9 (An off-diagonal element of the concentration matrix is zero exactly when two elements are conditionally independent)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ be a [Gaussian](#def-mvn) vector with at least two elements ($p \ge 2$), and let $i$ and $j$ be two different indices ($i \ne j$). The $(i, j)$ element of the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is zero [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $X_i$ and $X_j$ are [conditionally independent given the continuous random vector](independence.llms.md#def-cind-continuous) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$, that is, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th and $j$th elements:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} = 0
> \iff
> X_i \perp\!\!\!\perp X_j \mid \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. By [Theorem 7](#thm-precision-matrix-entries), the $(i, j)$ element of $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [coprecision](#def-coprecision) of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$. Write $v_i$ and $v_j$ for the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, and $c_{ij}$ for their [conditional covariance](variance-covariance.llms.md#def-cond-cov). By [Theorem 4](#thm-mvn-conditional), given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, ${(X_i, X_j)}^{\top}$ has a bivariate [Gaussian distribution](random-variables.llms.md#def-normal) whose [variance matrix](variance-covariance.llms.md#def-cov-vec-x) $\mathbf{S}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), with diagonal elements $v_i$ and $v_j$ and off-diagonal element $c_{ij}$, and $\mathbf{S}$ does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$. A [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) has a positive [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant), so $v_i v_j - c_{ij}^2 > 0$, and the coprecision $-c_{ij} / (v_i v_j - c_{ij}^2)$ is zero exactly when $c_{ij} = 0$.
>
> If $c_{ij} = 0$, then $\mathbf{S}$ is diagonal, so by [Corollary 2](#cor-mvn-uncorrelated-indpt) $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt) given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$. That is, the [conditional density](random-variables.llms.md#def-cond-pdf) of ${(X_i, X_j)}^{\top}$ equals the conditional density of $X_i$ times the conditional density of $X_j$, which is the factorization in the definition of [conditional independence](independence.llms.md#def-cind-continuous). Conversely, if $X_i$ and $X_j$ are [conditionally independent](independence.llms.md#def-cind-continuous), then they are independent given each $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, so by [Corollary 2](#cor-mvn-uncorrelated-indpt) $c_{ij} = 0$.

> **NOTE:**
>
> **Example 12 (A chain of three Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ have ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and [concentration matrix](variance-covariance.llms.md#def-precision-matrix)
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{pmatrix}.
> \tag{18}$$
>
> By [Theorem 6](#thm-precision-matrix-inverse), the [variance matrix](variance-covariance.llms.md#def-cov-vec-x) is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of this [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix),
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \frac{1}{4} \begin{pmatrix}3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3\end{pmatrix},$$
>
> which one can check by multiplying the two matrices to get $\mathbf{I}_3$. So ${\operatorname{Cov}\mathopen{}\left(X_1, X_3\right)\mathclose{}} = 1/4 \ne 0$, and $X_1$ and $X_3$ are not [independent](independence.llms.md#def-indpt). But the $(1, 3)$ element of the concentration matrix is 0, so by [Theorem 9](#thm-precision-zero-cind), $X_1$ and $X_3$ are [conditionally independent given](independence.llms.md#def-cind-continuous) $X_2$: once $X_2$ is known, $X_1$ carries no further information about $X_3$.

> **NOTE:**
>
> **Theorem 10 (A zero off-diagonal element of the variance matrix means independence)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ with $p \ge 2$, and let $i \ne j$. The $(i, j)$ element of $\mathbf{\Sigma}$ is zero [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt).

> **NOTE:**
>
> *Proof*. By [Theorem 5](#thm-mvn-marginal), ${(X_i, X_j)}^{\top}$ has a bivariate [Gaussian distribution](random-variables.llms.md#def-normal), whose [variance matrix](variance-covariance.llms.md#def-cov-vec-x) has off-diagonal element ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$, which by the [definition of the variance matrix](variance-covariance.llms.md#def-cov-vec-x) is the $(i, j)$ element of $\mathbf{\Sigma}$. By [Corollary 2](#cor-mvn-uncorrelated-indpt) with $p = 2$, $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) this element is zero.

> **NOTE:**
>
> **Example 13 (Independent but not conditionally independent Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be a [Gaussian](random-variables.llms.md#def-normal) vector with ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \begin{pmatrix}1 & 0 & 1/2 \\ 0 & 1 & 1/2 \\ 1/2 & 1/2 & 1\end{pmatrix}.$$
>
> The $(1, 2)$ element is 0, so by [Theorem 10](#thm-vcov-zero-indpt), $X_1$ and $X_2$ are [independent](independence.llms.md#def-indpt). By [Theorem 6](#thm-precision-matrix-inverse), the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of this [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix),
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}3/2 & 1/2 & -1 \\ 1/2 & 3/2 & -1 \\ -1 & -1 & 2\end{pmatrix},
> \tag{19}$$
>
> which one can check by multiplying the two matrices to get $\mathbf{I}_3$. Its $(1, 2)$ element is $1/2 \ne 0$, so by [Theorem 9](#thm-precision-zero-cind), $X_1$ and $X_2$ are not [conditionally independent given](independence.llms.md#def-cind-continuous) $X_3$. So a zero in the [variance matrix](variance-covariance.llms.md#def-cov-vec-x) does not give a zero in the concentration matrix. [Example 12](#exm-precision-zero-cind) shows the reverse case: a zero in the concentration matrix, with a nonzero [covariance](variance-covariance.llms.md#def-cov).

> **NOTE:**
>
> **Definition 4 (Partial correlation)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a $p \times 1$ [multivariate Gaussian](#def-mvn) vector with $p \ge 2$, let $i \ne j$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th and $j$th elements. The **partial correlation** of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ is their [conditional covariance](variance-covariance.llms.md#def-cond-cov) given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$ for a fixed value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, divided by the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$ times that of $X_j$:
>
> $$\frac{{{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}}
> {\sqrt{{{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}{{\operatorname{Var}\mathopen{}\left(X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}}}.$$

> **NOTE:**
>
> **Theorem 11 (The partial correlation is a scaled off-diagonal element of the concentration matrix)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ be a [Gaussian](#def-mvn) vector with at least two elements ($p \ge 2$), and let $i$ and $j$ be two different indices ($i \ne j$). Then the [partial correlation](#def-partial-correlation) of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ is
>
> $$\frac{-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\sqrt{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{jj}}},
> \tag{20}$$
>
> where $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$.

> **NOTE:**
>
> *Proof*. Reordering the elements of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ reorders the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) and [columns of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) both $\mathbf{\Sigma}$ and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ in the same way, so we may take $X_i$ and $X_j$ to be the last two elements. Cut $\mathbf{\Sigma}$ into [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) with the first $p - 2$ elements in the first block. By [Theorem 6](#thm-precision-matrix-inverse), $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$, and by [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse), the last $2 \times 2$ block of $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is ${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}$, where $\mathbf{S}$ is the [Schur complement](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-schur-complement) of the first block of $\mathbf{\Sigma}$. By [Theorem 4](#thm-mvn-conditional), $\mathbf{S}$ is the [variance matrix](variance-covariance.llms.md#def-cov-vec-x) of ${(X_i, X_j)}^{\top}$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, so its diagonal elements $v_i$ and $v_j$ are the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_i$ and $X_j$, and its off-diagonal element $c_{ij}$ is their [conditional covariance](variance-covariance.llms.md#def-cond-cov). Let $d = v_i v_j - c_{ij}^2$, the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of $\mathbf{S}$. The [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of a $2 \times 2$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) gives
>
> $${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1} = \frac{1}{d}\begin{pmatrix}v_j & -c_{ij} \\ -c_{ij} & v_i\end{pmatrix},$$
>
> so $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii} = v_j / d$, $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{jj} = v_i / d$ and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} = -c_{ij} / d$. Since $\mathbf{S}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), $d > 0$, so
>
> $$\begin{aligned}
> \frac{-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\sqrt{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{jj}}}
> &= \frac{c_{ij} / d}{\sqrt{v_i v_j} / d}
> && \text{(substitute)} \\
> &= \frac{c_{ij}}{\sqrt{v_i v_j}},
> && \text{(cancel } d > 0 \text{)}
> \end{aligned}
> \tag{21}$$
>
> which is the [partial correlation](#def-partial-correlation) of $X_i$ and $X_j$.

> **NOTE:**
>
> **Example 14 (The partial correlations of a chain of three Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be the [Gaussian](random-variables.llms.md#def-normal) vector of [Example 12](#exm-precision-zero-cind), with
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{pmatrix}.
> \tag{22}$$
>
> By [Theorem 11](#thm-partial-correlation-precision), the [partial correlation](#def-partial-correlation) of $X_1$ and $X_2$ given $X_3$ is
>
> $$\frac{-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{12}}{\sqrt{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{11}\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{22}}}
> = \frac{1}{\sqrt{2 \cdot 2}}
> = \frac{1}{2},
> \tag{23}$$
>
> and the partial correlation of $X_1$ and $X_3$ given $X_2$ is $-0 / \sqrt{2 \cdot 2} = 0$, as [Theorem 9](#thm-precision-zero-cind) says for a zero element, although their [correlation](variance-covariance.llms.md#def-correlation) is not zero.

> **NOTE:**
>
> **Theorem 12 (The conditional mean of one element is linear in the others, with coefficients from the concentration matrix)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ be a [Gaussian](#def-mvn) vector with at least two elements ($p \ge 2$), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th element, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$ be a fixed value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$. Then
>
> $${{\mathbb{E}\mathopen{}\left[X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right]\mathclose{}}}
> = \mu_i - \sum_{j \ne i} \frac{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}} {\mathopen{}\left(x_j - \mu_j\right)\mathclose{}},
> \tag{24}$$
>
> and ${{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}}} = 1 / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}$, where $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [concentration matrix](variance-covariance.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$.

> **NOTE:**
>
> *Proof*. Reordering the elements of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ reorders the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) and [columns of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) both $\mathbf{\Sigma}$ and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ in the same way, so we may take $X_i$ to be the last element. Cut $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $\mathbf{\Sigma}$ into [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ first and $X_i$ last, as in [Theorem 4](#thm-mvn-conditional) with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2 = X_i$, and let $\mathbf{S} = \mathbf{\Sigma}_{22} - \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}$. By [Theorem 4](#thm-mvn-conditional), the [conditional mean](expectation.llms.md#def-cond-expectation-function) and [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$ are
>
> $$\mu_i + \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{-i}\right)\mathclose{}
> \quad \text{and} \quad
> \mathbf{S}.$$
>
> By [Theorem 6](#thm-precision-matrix-inverse), $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$, and by [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse), its blocks $\mathbf{\Omega}_{21}$ and $\mathbf{\Omega}_{22}$ satisfy
>
> $$\mathbf{\Omega}_{22} = {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1},
> \quad
> \mathbf{\Omega}_{21} = -{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.$$
>
> Here $\mathbf{\Omega}_{22} = \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}$ is a [scalar](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-scalar), so the conditional variance is $\mathbf{S} = 1 / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}$, and multiplying the second equation by $\mathbf{S}$ gives
>
> $$\begin{aligned}
> \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}
> &= -\mathbf{S}\mathbf{\Omega}_{21}
> && \text{(multiply by } \mathbf{S} \text{)} \\
> &= -\frac{\mathbf{\Omega}_{21}}{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}}.
> && \text{(} \mathbf{S} = 1 / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii} \text{)}
> \end{aligned}
> \tag{25}$$
>
> The elements of $\mathbf{\Omega}_{21}$ are $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}$ for $j \ne i$, so the conditional mean is
>
> $$\mu_i - \sum_{j \ne i} \frac{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}} {\mathopen{}\left(x_j - \mu_j\right)\mathclose{}}.
> \tag{26}$$

> **NOTE:**
>
> **Example 15 (The conditional mean and variance of the middle element of a chain of three Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be the [Gaussian](random-variables.llms.md#def-normal) vector of [Example 12](#exm-precision-zero-cind), with ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{pmatrix}.
> \tag{27}$$
>
> By [Theorem 12](#thm-conditional-mean-precision) with $i = 2$, using the second row of the [concentration matrix](variance-covariance.llms.md#def-precision-matrix),
>
> $${{\mathbb{E}\mathopen{}\left[X_2 \mid X_1 = x_1, X_3 = x_3\right]\mathclose{}}}
> = -\frac{-1}{2}x_1 - \frac{-1}{2}x_3
> = \frac{x_1 + x_3}{2},$$
>
> and ${{\operatorname{Var}\mathopen{}\left(X_2 \mid X_1 = x_1, X_3 = x_3\right)\mathclose{}}} = 1 / 2$. So the [conditional mean](expectation.llms.md#def-cond-expectation-function) of $X_2$ is the midpoint of its two neighbors’ values. The coefficient of $x_1$ is $-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{21} / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{22} = 1/2$, and the coefficient of a neighbor with a zero off-diagonal element would be zero, as [Theorem 9](#thm-precision-zero-cind) says.

> **NOTE:**
>
> **Definition 5 (Matrix Gaussian distribution, matrix normal distribution )** An $n\times p$ [random matrix](random-vectors.llms.md#def-random-matrix) $\mathbf{X}$ has the **matrix Gaussian [distribution](random-variables.llms.md#def-distribution)** (or **matrix normal distribution**) with mean parameter $\mathbf{M}\in \mathbb{R}^{n\times p}$, row covariance parameter $\mathbf{U}$, an $n\times n$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and column covariance parameter $\mathbf{V}$, a $p\times p$ positive definite matrix, denoted $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \mathbf{V}\right)\mathclose{}}$, if the $np$ entries of $\mathbf{X}$ have the [joint density](random-variables.llms.md#def-joint-pdf) $\mathbb{p}(\mathbf{X}= \mathbf{x})$ [\[2\]](#ref-wikipedia_matrix_gaussian_distribution):
>
> $$\mathbb{p}(\mathbf{X}= \mathbf{x}) \stackrel{\text{def}}{=}
> \frac{
> \text{e}^{-\frac{1}{2} {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{p/ 2}
> },
> \quad \mathbf{x}\in \mathbb{R}^{n\times p}
> \tag{28}$$
>
> where:
>
> - $\operatorname{tr}$ is the [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace),
> - ${\mathbf{V}^{-1}}$ and ${\mathbf{U}^{-1}}$ are the [inverses](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{V}$ and $\mathbf{U}$, and
> - ${\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}$ and ${\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}$ are their [determinants](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant).
>
> Source: [Wikipedia, “Matrix normal distribution”](https://en.wikipedia.org/wiki/Matrix_normal_distribution).

> **NOTE:**
>
> **Example 16 (A matrix Gaussian matrix with one column is a multivariate Gaussian vector)** Let $p= 1$, so $\mathbf{X}$, $\mathbf{x}$, and $\mathbf{M}$ are $n\times 1$ [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), that is, [column vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector), and let $\mathbf{V}= \begin{pmatrix}1\end{pmatrix}$, the $1 \times 1$ [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix). Then ${\mathbf{V}^{-1}} = \begin{pmatrix}1\end{pmatrix}$ and ${\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}} = 1$. The [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) ${{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}$ is a $1 \times 1$ matrix. The [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace) of a $1 \times 1$ matrix is its one entry. That entry is the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared) $\Delta(\mathbf{x})^2$ from $\mathbf{x}$ to $\mathbf{M}$ with respect to $\mathbf{U}$. So [Equation 28](#eq-matrix-gaussian-density) becomes:
>
> $$\begin{aligned}
> \mathbb{p}(\mathbf{X}= \mathbf{x})
> &= \frac{
> \text{e}^{-\frac{1}{2} {\operatorname{tr}\mathopen{}\left(\begin{pmatrix}1\end{pmatrix} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} \cdot 1^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(substitute)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {\operatorname{tr}\mathopen{}\left({{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} \cdot 1^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(identity matrix)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} \cdot 1^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(trace of a } 1 \times 1 \text{ matrix)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(} 1^{n/ 2} = 1 \text{)} \\
> &= \frac{1}{{\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}}
> \text{e}^{-\frac{\Delta(\mathbf{x})^2}{2}}
> && \text{(squared Mahalanobis distance)}
> \end{aligned}
> \tag{29}$$
>
> which is the [multivariate Gaussian density](#def-mvn) of [Equation 5](#eq-mvn-density-expanded) with $n$ entries, mean $\mathbf{M}$, and [variance](variance-covariance.llms.md#def-cov-vec-x) $\mathbf{U}$. So $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \begin{pmatrix}1\end{pmatrix}\right)\mathclose{}}$ exactly when $\mathbf{X}$ has the [multivariate Gaussian distribution](#def-mvn) $\operatorname{N}_{n}\mathopen{}\left(\mathbf{M}, \mathbf{U}\right)\mathclose{}$.
>
> For instance, take two [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row), mean zero, and a [row covariance](#def-matrix-gaussian) with unequal variances:
>
> $$\begin{aligned}
> n&= 2 \\
> \mathbf{M}&= \begin{pmatrix}0 \\ 0\end{pmatrix} \\
> \mathbf{U}&= \begin{pmatrix}1 & 0.5 \\ 0.5 & 2\end{pmatrix}
> \end{aligned}
> \tag{30}$$
>
> Each draw of $\mathbf{X}$ is then a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) in the plane. [Figure 4](#fig-matrix-gaussian-one-column) plots 500 draws. The cloud is centered at the origin, spreads more along the vertical axis, where the variance is 2, than along the horizontal axis, where it is 1, and tilts upward, because the [covariance](variance-covariance.llms.md#def-cov) $0.5$ of the two entries is positive.
>
> Show code
>
> ``` downlit
> row_cov_entries <- c(1, 0.5, 0.5, 2)
> row_cov <- matrix(row_cov_entries, nrow = 2)
> row_cov_factor <- chol(row_cov)
>
> n_draws <- 500
> set.seed(232)
> std_normals <- rnorm(2 * n_draws)
> std_draws <- matrix(std_normals, ncol = 2)
> draws <- std_draws %*% row_cov_factor
> colnames(draws) <- c("first entry", "second entry")
>
> draw_plot <-
>   draws |>
>   tibble::as_tibble() |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `first entry`, y = `second entry`) +
>   ggplot2::geom_point(alpha = 0.4) +
>   ggplot2::coord_equal()
>
> print(draw_plot)
> ```
>
> > **NOTE:**
> >
> > [![A scatter plot of 500 points centered at the origin, taller than wide, and tilted so that points with a larger first entry tend to have a larger second entry.](multivariate-gaussian_files/figure-html/fig-matrix-gaussian-one-column-1.png)](multivariate-gaussian_files/figure-html/fig-matrix-gaussian-one-column-1.png "Figure 4: 500 draws of a 2 by 1 matrix Gaussian matrix with one column")
> >
> > Figure 4: 500 draws of a 2 by 1 matrix Gaussian matrix with one column

> **NOTE:**
>
> **Exercise 1 (The trace in the matrix Gaussian density splits by rows)** Let $\mathbf{x}$ and $\mathbf{M}$ be $n\times p$ [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), let ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}$ be the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) of $\mathbf{x}- \mathbf{M}$, and let $\mathbf{V}$ be a $p\times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Take the [row covariance](#def-matrix-gaussian) to be the $n\times n$ [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) $\mathbb{I}_{n}$, so that the [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace) in [Equation 28](#eq-matrix-gaussian-density) is ${\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}$.
>
> Show that this trace equals ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 + \cdots + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}$, the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of one [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) for each row.
>
> > **TIP:**
> >
> > Write ${{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}$ as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of [outer products](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-outer-product) of the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row).

> **NOTE:**
>
> *Solution 1*. By [the cross-product matrix as a sum of outer products of the rows](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#thm-cross-product-sum-outer), applied to $\mathbf{x}- \mathbf{M}$ with itself:
>
> $${{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}
> = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} + \cdots + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}
> \tag{31}$$
>
> Substituting [Equation 31](#eq-matrix-gaussian-cross-product-rows) in the first step:
>
> $$\begin{aligned}
> {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} + \cdots + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}\right)\mathclose{}\right)\mathclose{}}
> && \text{(substitute)} \\
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} + \cdots + {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}\right)\mathclose{}}
> && \text{(distribute)} \\
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}\right)\mathclose{}} + \cdots + {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}\right)\mathclose{}}
> && \text{(trace of a sum)} \\
> &= \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1\right)\mathclose{} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 + \cdots + \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}\right)\mathclose{} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}
> && \text{(trace of an outer product)} \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 \cdot \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1\right)\mathclose{} + \cdots + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} \cdot \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}\right)\mathclose{}
> && \text{(symmetry)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 + \cdots + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}
> && \text{(quadratic form)}
> \end{aligned}
> \tag{32}$$
>
> The step marked “distribute” [distributes](https://morrison-lab.github.io/mds/algebra-sums.html#def-distributive) the [matrix product](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-matrix-mult) over the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation). The step marked “trace of a sum” rests on the entries: each [diagonal entry](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) of a sum of [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) is the sum of their diagonal entries. So the sum of the diagonal entries of a sum is the sum of the [traces](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace). The step marked “trace of an outer product” applies [the trace of an outer product](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#thm-outer-product-trace) to the outer product of ${\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$, and likewise for each other row. The step marked “symmetry” swaps the two [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of each [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product). The step marked “quadratic form” writes each dot product as a [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form).

> **NOTE:**
>
> **Theorem 13 (A matrix Gaussian matrix with identity row covariance has independent multivariate Gaussian rows)** Let $\mathbf{X}$ be an $n\times p$ [random matrix](random-vectors.llms.md#def-random-matrix) with [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n}}^{\top}$, let $\mathbf{M}$ be an $n\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with rows ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{n}}^{\top}$, and let $\mathbf{V}$ be a $p\times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Then $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{n}, \mathbf{V}\right)\mathclose{}}$ exactly when $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n}$ are [independent](independence.llms.md#def-indpt) and each row has a [multivariate Gaussian distribution](#def-mvn), with the parameters below:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 \sim \operatorname{N}_{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{V}\right)\mathclose{},
> \quad \ldots, \quad
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n} \sim \operatorname{N}_{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{n}, \mathbf{V}\right)\mathclose{}
> \tag{33}$$

> **NOTE:**
>
> *Proof*. Let $\mathbf{x}$ be an $n\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n}}^{\top}$. Then the rows of $\mathbf{x}- \mathbf{M}$ are the [transposes](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-transpose) of ${\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}}, \ldots, {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{n}\right)\mathclose{}}$. For each row, let $\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1), \ldots, \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})$ be the [Mahalanobis distances](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$, and so on, with respect to $\mathbf{V}$. Then $\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2 = {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}}}^{\top} {\mathbf{V}^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}}$, and so on.
>
> The [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) is diagonal with [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) 1. So [the determinant of a diagonal matrix](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-diagonal) gives ${\det\mathopen{}\left(\mathbb{I}_{n}\right)\mathclose{}} = 1$, and ${\mathbb{I}_{n}^{-1}} = \mathbb{I}_{n}$. Substitute the determinant and the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) into [Equation 28](#eq-matrix-gaussian-density) with $\mathbf{U}= \mathbb{I}_{n}$. Substitute also the [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace) that [Exercise 1](#exr-matrix-gaussian-rows) computes in [Equation 32](#eq-matrix-gaussian-trace-rows). The step marked “power of a power” writes each [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) with [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) $n/ 2$ or $np/ 2$ as $n$ equal factors: ${\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} = {\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} \cdots {\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2}$, and likewise for ${\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2}$. The step marked “product of fractions” matches each factor of the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) with one of the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator):
>
> $$\begin{aligned}
> \mathbb{p}(\mathbf{X}= \mathbf{x})
> &= \frac{
> \text{e}^{-\frac{1}{2} \mathopen{}\left(\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2 + \cdots + \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2\right)\mathclose{}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2} \cdot 1^{p/ 2}
> }
> && \text{(substitute)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} \mathopen{}\left(\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2 + \cdots + \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2\right)\mathclose{}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2}
> }
> && \text{(} 1^{p/ 2} = 1 \text{)} \\
> &= \frac{\text{e}^{-\frac{1}{2} \Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2} \cdots \text{e}^{-\frac{1}{2} \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2}}
> {{\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2}}
> && \text{(exponential of a sum)} \\
> &= \frac{\text{e}^{-\frac{1}{2} \Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2} \cdots \text{e}^{-\frac{1}{2} \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2}}
> {{\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2} \cdots {\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2}}
> && \text{(power of a power)} \\
> &= \frac{\text{e}^{-\frac{1}{2} \Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2}}{{\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2}}
> \cdots
> \frac{\text{e}^{-\frac{1}{2} \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2}}{{\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2}}
> && \text{(product of fractions)}
> \end{aligned}
> \tag{34}$$
>
> By [Equation 5](#eq-mvn-density-expanded), the first factor is the [density](random-variables.llms.md#def-pdf) of $\operatorname{N}_{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{V}\right)\mathclose{}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$, and so on for each row. So the density of ${\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{n}, \mathbf{V}\right)\mathclose{}}$ is the product of the densities in [Equation 33](#eq-matrix-gaussian-indpt-rows).
>
> Suppose $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{n}, \mathbf{V}\right)\mathclose{}}$. Then the [joint density](random-variables.llms.md#def-joint-pdf) of the rows factors into those densities. Apply [the factorization theorem for densities](independence.llms.md#thm-indpt-density) to the $n$ rows as [random vectors](random-vectors.llms.md#def-random-vector). It shows that the rows are [independent](independence.llms.md#def-indpt) with the [distributions](random-variables.llms.md#def-distribution) in [Equation 33](#eq-matrix-gaussian-indpt-rows).
>
> Conversely, suppose the rows are independent with those distributions. By the same theorem, their joint density is the product of their densities. By [Equation 34](#eq-matrix-gaussian-product-of-rows), that product is the [matrix Gaussian density](#def-matrix-gaussian).

> **NOTE:**
>
> **Example 17 (One draw of a matrix Gaussian matrix with identity row covariance)** Take 300 [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row), two [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column), a mean [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) of zeros, and a [column covariance](#def-matrix-gaussian) with a negative off-diagonal entry:
>
> $$\begin{aligned}
> n&= 300 \\
> p&= 2 \\
> \mathbf{M}&= \mathbf{0}_{300 \times 2} \\
> \mathbf{V}&= \begin{pmatrix}1 & -0.6 \\ -0.6 & 1\end{pmatrix}
> \end{aligned}
> \tag{35}$$
>
> By [Theorem 13](#thm-matrix-gaussian-indpt-rows), one draw of $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{300}, \mathbf{V}\right)\mathclose{}}$ is 300 [independent](independence.llms.md#def-indpt) rows, each from $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{V}\right)\mathclose{}$. [Figure 5](#fig-matrix-gaussian-indpt-rows) plots the rows of one draw, one [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) per row. Unlike [Figure 4](#fig-matrix-gaussian-one-column), where each point is a whole draw of a matrix, here the whole cloud is one draw. The cloud tilts downward, because the [covariance](variance-covariance.llms.md#def-cov) $-0.6$ of the two columns is negative.
>
> Show code
>
> ``` downlit
> col_cov_entries <- c(1, -0.6, -0.6, 1)
> col_cov <- matrix(col_cov_entries, nrow = 2)
> col_cov_factor <- chol(col_cov)
>
> n_rows <- 300
> set.seed(2320)
> std_normals <- rnorm(2 * n_rows)
> std_rows <- matrix(std_normals, ncol = 2)
> matrix_draw <- std_rows %*% col_cov_factor
> colnames(matrix_draw) <- c("first column", "second column")
>
> row_plot <-
>   matrix_draw |>
>   tibble::as_tibble() |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `first column`, y = `second column`) +
>   ggplot2::geom_point(alpha = 0.5) +
>   ggplot2::coord_equal()
>
> print(row_plot)
> ```
>
> > **NOTE:**
> >
> > [![A scatter plot of 300 points centered at the origin, about as tall as wide, and tilted so that points with a larger first column entry tend to have a smaller second column entry.](multivariate-gaussian_files/figure-html/fig-matrix-gaussian-indpt-rows-1.png)](multivariate-gaussian_files/figure-html/fig-matrix-gaussian-indpt-rows-1.png "Figure 5: The 300 rows of one draw of a 300 by 2 matrix Gaussian matrix with identity row covariance")
> >
> > Figure 5: The 300 rows of one draw of a 300 by 2 matrix Gaussian matrix with identity row covariance
>
> [Multivariate linear regression](https://morrison-lab.github.io/lds/chapters/multivariate-regression.html#def-multivariate-regression) assumes this [distribution](random-variables.llms.md#def-distribution), with [identity](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) [row covariance](#def-matrix-gaussian), for the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) matrix, one row per [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation).

# Definitions on this page

- [Definition 1 (Multivariate normal distribution (multivariate Gaussian distribution))](#def-mvn)
- [Definition 2 (Conditional precision)](#def-conditional-precision)
- [Definition 3 (Coprecision)](#def-coprecision)
- [Definition 4 (Partial correlation)](#def-partial-correlation)
- [Definition 5 (Matrix Gaussian distribution, matrix normal distribution )](#def-matrix-gaussian)

# References

\[1\]

Wikipedia contributors, “Multivariate normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Multivariate_normal_distribution>

\[2\]

Wikipedia contributors, “Matrix normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Matrix_Gaussian_distribution>

Back to top
