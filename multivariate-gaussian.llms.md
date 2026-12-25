# The multivariate Gaussian distribution

Code

Published

Last modified: 2026-12-24 20:28:46 (PST)

# 1 Definition and density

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
> > Figure 1: The [density](random-variables.llms.md#def-pdf) of $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ in the example, with [variances](variance-covariance.llms.md#def-variance) $1$ and [covariance](variance-covariance.llms.md#def-cov) $0.8$. Its horizontal slices are ellipses stretched along $x_2 = x_1$.

> **NOTE:**
>
> *Remark*. A joint density of $p$ random variables is the $p$-variable analogue of a [joint density](joint-conditional.llms.md#def-joint-pdf) of two: a non-negative function on $\mathbb{R}^p$ whose integral over any region $A \subseteq \mathbb{R}^p$ is $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in A)$.
>
> The density is well defined because $\mathbf{\Sigma}$ is positive definite:
>
> - $\mathbf{\Sigma}$ has an [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) $\mathbf{K}$, and $\mathbf{K}$ is positive definite ([positive definite matrices have positive definite inverses](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-pd-inverse)), and
> - ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}} > 0$, because $\mathbf{K}/ \tau$ is positive definite when $\tau > 0$ and [positive definite matrices have positive determinants](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#cor-det-pd), so the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of ${\det\mathopen{}\left(\mathbf{K}/ \tau\right)\mathclose{}}$ is a positive number.

> **NOTE:**
>
> **Theorem 1 (The multivariate normal density integrates to 1)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ ([Definition 1](#def-mvn)), then the density in [Definition 1](#def-mvn) integrates to 1 over $\mathbb{R}^p$.

# 2 Mean, variance, and the univariate case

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
> && \text{(multivariate Gaussian density)} \\
> &= \frac{1}{\sigma\sqrt{\tau}} \text{e}^{-\frac{(x - \mu)^2}{2\sigma^2}}
> && \text{(simplify)} \\
> &= \frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{(x - \mu)^2}{2\sigma^2}}
> && \text{(} \tau = 2\pi \text{)}
> \end{aligned}
> \tag{4}$$
>
> which is the [normal density](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$.

# 3 Density contours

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
> Substituting this factor into [Definition 1](#def-mvn) gives the displayed [joint density](joint-conditional.llms.md#def-joint-pdf). The function $\delta\mapsto \text{e}^{-\delta^2/2}$ decreases on $\delta\ge 0$, and $\Delta(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = 0$ only at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$, because the [quadratic form under the square root is zero only there](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#lem-mahalanobis-nonneg).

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

# 4 Independence of uncorrelated components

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
> which is the product of the ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$ densities. Integrating out every coordinate except $x_i$, each other factor integrates to 1 ([the normal density integrates to 1](random-variables.llms.md#thm-normal-density)), leaving the ${\operatorname{N}\mathopen{}\left(\mu_i, \sigma^2_i\right)\mathclose{}}$ density as the density of $X_i$ ([marginal density from a joint density](joint-conditional.llms.md#thm-marginal-density), with $p$ variables). So the joint density is the product of the marginal densities, and the components are independent by [the factorization theorem for densities](independence.llms.md#thm-indpt-density), extended to $p$ variables as its remark describes.

> **NOTE:**
>
> **Corollary 2 (For a multivariate normal vector, uncorrelated components are independent)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, then $X_1, \ldots, X_p$ are independent if and only if $\mathbf{\Sigma}$ is diagonal, that is, if and only if ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}} = 0$ for every $i \neq j$.

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-mvn-moments), ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \mathbf{\Sigma}$, whose $(i,j)$-th element is ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$ (by the [definition of the variance matrix](variance-covariance.llms.md#def-cov-vec-x)). If $\mathbf{\Sigma}$ is diagonal, the components are independent by [Theorem 3](#thm-mvn-diagonal-indpt). If the components are independent, then:
>
> - each pair $X_i, X_j$ with $i \neq j$ is independent,
> - each $X_i$ is continuous, with the density left after integrating out the other coordinates of the joint density ([marginal density from a joint density](joint-conditional.llms.md#thm-marginal-density), with $p$ variables), and
> - ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$, because ${\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}}$, the $(i,i)$-th element of $\mathbf{\Sigma}$, is defined, and a [variance](variance-covariance.llms.md#def-variance) is defined only when ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$.
>
> So $\mathbf{\Sigma}$ is diagonal by [independent components give a diagonal variance matrix](variance-covariance.llms.md#cor-vcov-indpt-diagonal).

> **NOTE:**
>
> *Remark*. In general, uncorrelated random variables need not be independent ([an example](variance-covariance.llms.md#exm-uncorrelated-not-indpt)). [Corollary 2](#cor-mvn-uncorrelated-indpt) needs the whole vector to be multivariate normal: two random variables that are each normal and uncorrelated can still be dependent (<https://en.wikipedia.org/wiki/Normally_distributed_and_uncorrelated_does_not_imply_independent>).

# 5 Conditional and marginal distributions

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
> Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$. The [conditional density](joint-conditional.llms.md#def-cond-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ is the [joint density](joint-conditional.llms.md#def-joint-pdf) divided by the [marginal density](joint-conditional.llms.md#def-marginal) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$, and the marginal density does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. So as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, the conditional density equals the joint density times a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, and the joint density is a factor that does not change with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ times $e$ raised to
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
> At $\rho = 0$ the conditional law of $X_2$ is ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ for every $x_1$, which is the [marginal distribution](joint-conditional.llms.md#def-marginal) of $X_2$, as it must be for [independent](independence.llms.md#def-indpt) elements ([Theorem 3](#thm-mvn-diagonal-indpt)).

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
> Write $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_2 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_2$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$. The [joint density](joint-conditional.llms.md#def-joint-pdf) in [Definition 1](#def-mvn) is a normalizing factor times $e$ raised to $-1/2$ times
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
> The [marginal density](joint-conditional.llms.md#def-marginal) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1$ is the joint density [integrated](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$. The first summand does not involve $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$, and $\mathbf{S}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), so by [Theorem 1](#thm-mvn-density-integral) integrating the factor from the second summand over $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_2$ gives a number that does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$. So the marginal density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1$ equals a factor free of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ times
>
> $$\text{e}^{-\frac{1}{2}{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1},$$
>
> which has the form of the $\operatorname{N}_k\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{\Sigma}_{11}\right)\mathclose{}$ [density](random-variables.llms.md#def-pdf). A marginal density integrates to 1, so that factor must be the normalizing factor of that density.

> **NOTE:**
>
> **Example 5 (The marginal distribution of the first and last elements of a Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ have the [multivariate Gaussian distribution](#def-mvn) with ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \frac{1}{4} \begin{pmatrix}3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3\end{pmatrix}.$$
>
> Take $J = \{1, 3\}$. By [Theorem 5](#thm-mvn-marginal), keeping the entries in positions 1 and 3,
>
> $${(X_1, X_3)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \frac{1}{4}\begin{pmatrix}3 & 1 \\ 1 & 3\end{pmatrix}\right)\mathclose{}.$$
>
> So $X_1$ and $X_3$ each have [variance](variance-covariance.llms.md#def-variance) $3/4$ and [covariance](variance-covariance.llms.md#def-cov) $1/4$, and they are not [independent](independence.llms.md#def-indpt).

# Definitions on this page

- [Definition 1 (Multivariate normal distribution (multivariate Gaussian distribution))](#def-mvn)

# References

\[1\]

Wikipedia contributors, “Multivariate normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Multivariate_normal_distribution>

Back to top
