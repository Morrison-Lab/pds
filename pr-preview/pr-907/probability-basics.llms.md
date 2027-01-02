# Probability basics

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-02 02:14:15 (PST)

# 1 Defining probabilities

> **NOTE:**
>
> **Definition 1 (Instruction)** An **[instruction](https://en.wiktionary.org/wiki/instruction)** is a command to carry out one action.

> **NOTE:**
>
> **Example 1 (Rolling a die as an instruction)** “Roll a six-sided die once” is an [instruction](#def-instruction): it commands one action, rolling the die.

> **NOTE:**
>
> **Example 2 (A die roll’s result is not an instruction)** “The die shows a 4” is not an [instruction](#def-instruction): it reports what happened, and it commands no action.

> **NOTE:**
>
> **Definition 2 (Step)** A **step** is the carrying out of one [instruction](#def-instruction).

> **NOTE:**
>
> **Example 3 (Steps of a die roll)** Carrying out the [instruction](#def-instruction) “roll a six-sided die once” is one [step](#def-step). Carrying out the instruction “read the number facing up” is another step.

> **NOTE:**
>
> **Definition 3 (Procedure)** A **procedure** is a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of [instructions](#def-instruction) that can be followed, one [step](#def-step) at a time, until they are finished.

> **NOTE:**
>
> **Example 4 (Rolling a die once)** The [instructions](#def-instruction) “roll a six-sided die once, then read the number facing up” comprise a [procedure](#def-procedure). Following the procedure takes the two [steps](#def-step) in [Example 3](#exm-step), and then it is finished.

> **NOTE:**
>
> **Definition 4 (Outcome)**
>
> An **[outcome](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-outcome)** is a single, fully specified way that a [procedure](#def-procedure) can end, recorded as one value [\[1\]](#ref-wiktionary_outcome).

> **NOTE:**
>
> **Example 5 (Outcomes of a die roll)** The [procedure](#def-procedure) in [Example 4](#exm-procedure) ends with one number facing up. Each of the numbers 1, 2, 3, 4, 5 and 6 is an [outcome](#def-experiment-outcome), and one roll ends in exactly one of them.

> **NOTE:**
>
> **Definition 5 (Random experiment)** A **random experiment** is a [procedure](#def-procedure) that ends in exactly one [outcome](#def-experiment-outcome) that we have not determined in advance [\[2\]](#ref-wikipedia_experiment_probability_theory).

> **NOTE:**
>
> *Remark*. The possible [outcomes](#def-experiment-outcome) are collected in the [sample space](#def-sample-space). Physical [procedures](#def-procedure), such as rolling a die, and sampling procedures, such as picking a unit from a data set without looking, are both [random experiments](#def-random-experiment).

> **NOTE:**
>
> **Example 6 (Rolling a die as a random experiment)** The [procedure](#def-procedure) in [Example 4](#exm-procedure) is a [random experiment](#def-random-experiment): it ends in exactly one of the [outcomes](#def-experiment-outcome) 1, 2, 3, 4, 5 or 6 ([Example 5](#exm-experiment-outcome)), and we do not determine in advance which outcome the procedure will produce.

> **NOTE:**
>
> **Example 7 (Picking a car model from the Auto data)**
>
> The Auto data record the number of engine cylinders and the fuel economy (miles per gallon) of 392 car models sold between 1970 and 1982. They come from the StatLib library at Carnegie Mellon University and ship with the book *An Introduction to Statistical Learning* and the R package [`ISLR2`](https://cran.r-project.org/package=ISLR2) (`ISLR2::Auto`). This site has a copy at [`data/auto.csv`](data/auto.csv).
>
> Pick one car model from the data without looking, and record its number of cylinders. Which model comes up is not determined in advance, so this [procedure](#def-procedure) is a [random experiment](#def-random-experiment). Its possible [outcomes](#def-experiment-outcome) are the cylinder counts that appear in the data:
>
> ``` downlit
> # read the local copy of the Auto data (one row per car model):
> auto <- read.csv("data/auto.csv")
>
> # the possible outcomes are the distinct cylinder counts in the data:
> sort(unique(auto$cylinders))
> #> [1] 3 4 5 6 8
> ```

> **NOTE:**
>
> **Definition 6 (Sample space)**
>
> The **[sample space](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-sample-space)** of a [random experiment](#def-random-experiment), [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\Omega$, is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of all of its possible [outcomes](#def-experiment-outcome) [\[3\]](#ref-wikipedia_sample_space), [\[4\]](#ref-wiktionary_sample_space):
>
> $$\Omega\stackrel{\text{def}}{=}{{\mathopen{}\left\{\omega : \omega\text{ is a possible outcome of the experiment}\right\}\mathclose{}}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 8 (Sample space of a die roll)** Rolling a six-sided die once has [sample space](#def-sample-space) $\Omega= {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$.

> **NOTE:**
>
> **Definition 7 (Event)**
>
> An **[event](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-event)** is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of the [sample space](#def-sample-space) $\Omega$ [\[5\]](#ref-wikipedia_event_probability_theory), [\[6\]](#ref-wiktionary_event): a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ of [outcomes](#def-experiment-outcome), with
>
> $$A \subseteq \Omega.
> \tag{2}$$

> **NOTE:**
>
> *Remark*. When $\Omega$ is uncountable, such as an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), only the [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) in a designated $\sigma$-algebra $\mathcal{S}$ on $\Omega$ count as [events](#def-event) (some sources call a $\sigma$-algebra a **Borel field** [\[7\]](#ref-CaseBerg01), Def. 1.2.1); every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) that arises in these notes is in $\mathcal{S}$. When $\Omega$ is [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) or [countably infinite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countably-infinite), every [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $\Omega$ can be an event, because the [collection](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-collection) of all subsets of $\Omega$ is a $\sigma$-algebra ([all subsets form a](https://morrison-lab.github.io/mds/measures-sigma-algebras.html#thm-power-set-sigma-algebra) $\sigma$-algebra), as in $\sigma$-algebras for die rolls.

> **NOTE:**
>
> **Example 9 (Rolling an even number)** In [Example 8](#exm-sample-space), the [event](#def-event) “the roll is even” is $A = {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$.

> **NOTE:**
>
> **Lemma 1 (The sample space is an event)** The [sample space](#def-sample-space) $\Omega$ is an [event](#def-event): it is a [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) itself:
>
> $$\Omega\subseteq \Omega
> \tag{3}$$

> **NOTE:**
>
> *Proof*. The [sample space](#def-sample-space) is a [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) itself, $\Omega\subseteq \Omega$. When every subset of $\Omega$ can be an [event](#def-event), that is enough. Otherwise the events are the [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) in a $\sigma$-algebra $\mathcal{S}$ on $\Omega$, and by its [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) $\mathcal{S}$ contains $\Omega$ itself.

> **NOTE:**
>
> **Example 10 (The die roll’s sample space as an event)** In [Example 8](#exm-sample-space), every [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $\Omega= {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$ can be an [event](#def-event), including $\Omega$ itself: the event “the roll is any of 1 through 6”, which always occurs.

> **NOTE:**
>
> **Definition 8 (Occurrence of an event)** An [event](#def-event) $A$ **occurs** when the [outcome](#def-experiment-outcome) $\omega$ of the experiment is in $A$, and does not occur when $\omega$ is not in $A$:
>
> $$A \text{ occurs} \quad \Longleftrightarrow \quad \omega\in A.
> \tag{4}$$

> **NOTE:**
>
> **Example 11 (Rolling a 4)** In [Example 9](#exm-event), if the die shows 4, the [event](#def-event) “the roll is even”, ${\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$, [occurs](#def-occurs), because $4 \in {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$, and the event “the roll is at most 2”, ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, does not occur.

> **NOTE:**
>
> **Definition 9 (Complement of an event)**
>
> The **[complement](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-complement)** of an [event](#def-event) $A$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\neg A$, is the event that $A$ does not [occur](#def-occurs): the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $\omega$ of the [sample space](#def-sample-space) $\Omega$ that are not in $A$:
>
> $$\neg A \stackrel{\text{def}}{=}{{\mathopen{}\left\{\omega \in \Omega : \omega \notin A\right\}\mathclose{}}}$$

> **NOTE:**
>
> *Remark*. Other sources write $A^c$ or $\bar{A}$.

> **NOTE:**
>
> **Example 12 (Rolling an odd number)** In [Example 9](#exm-event), the [complement](#def-complement) of the [event](#def-event) “the roll is even”, $A = {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$, is the event “the roll is [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd)”, $\neg A = {\mathopen{}\left\{1, 3, 5\right\}\mathclose{}}$.

> **NOTE:**
>
> **Proposition 1 (The complement of an event is a set difference)** For any [event](#def-event) $A$, its [complement](#def-complement) $\neg A$ is the [set difference](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-set-difference) ${\Omega \setminus A}$:
>
> $$\neg A = {\Omega \setminus A}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \neg A
> &= {{\mathopen{}\left\{\omega \in \Omega : \omega \notin A\right\}\mathclose{}}}
> && \text{(definition of the complement)} \\
> &= {\Omega \setminus A}
> && \text{(definition of the set difference)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 13 (A complement as a set difference)** For the fair die in [Example 8](#exm-sample-space), the [sample space](#def-sample-space) is $\Omega= {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$. For the [event](#def-event) $A = {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$ in [Example 9](#exm-event), the [set difference](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-set-difference) is ${\Omega \setminus A} = {\mathopen{}\left\{1, 3, 5\right\}\mathclose{}}$, which is the [complement](#def-complement) $\neg A$ in [Example 12](#exm-complement).

> **NOTE:**
>
> **Definition 10 (Mutually exclusive events (disjoint, pairwise disjoint, mutually disjoint))**
>
> Finitely or [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A_1, A_2, \ldots$, such as [events](#def-event), are **mutually exclusive** (also called **[disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets)**, **[pairwise disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-pairwise-disjoint)**, or **mutually disjoint**) when no two of them share an [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) [\[8\]](#ref-wiktionary_pairwise_disjoint):
>
> $$A_i \cap A_j = \emptyset \quad \text{for all } i \neq j$$

> **NOTE:**
>
> *Remark*. The math notes define the same property for [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) in general, as [pairwise disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-pairwise-disjoint).

> **NOTE:**
>
> **Example 14 (Low and high rolls)**
>
> In [Example 8](#exm-sample-space), the [events](#def-event) “the roll is at most 2”, ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, and “the roll is at least 5”, ${\mathopen{}\left\{5, 6\right\}\mathclose{}}$, are [mutually exclusive](#def-mutually-exclusive): no roll is in both. The events “the roll is even”, ${\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$, and “the roll is at most 2”, ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, are not mutually exclusive: a roll of 2 is in both.

> **NOTE:**
>
> **Definition 11 (Partition of an event)**
>
> A **partition** of an [event](#def-event) $A$ is a [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) or [countably infinite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countably-infinite) [collection](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-collection) of events $A_1, A_2, \ldots$ that are [mutually exclusive](#def-mutually-exclusive) and whose [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $A$:
>
> $$A_i \cap A_j = \emptyset \text{ for all } i \ne j,
> \quad \text{and} \quad
> \bigcup_{i} A_i = A.
> \tag{5}$$

> **NOTE:**
>
> *Remark 1* (A partition of the sample space). A [partition of](#def-partition) the [sample space](#def-sample-space) is the case $A = \Omega$, which is allowed because $\Omega$ is an [event](#def-event) ([Lemma 1](#lem-sample-space-event)).

> **NOTE:**
>
> *Remark*. Some sources also require each piece $A_i$ to contain at least one [outcome](#def-experiment-outcome).

> **NOTE:**
>
> **Example 15 (Partitioning the die roll)**
>
> In [Example 8](#exm-sample-space), the [events](#def-event) “the roll is even”, ${\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$, and “the roll is [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd)”, ${\mathopen{}\left\{1, 3, 5\right\}\mathclose{}}$, are [mutually exclusive](#def-mutually-exclusive), and their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $\Omega$, so they [partition](#def-partition) the [sample space](#def-sample-space). So do the six single-outcome events ${\mathopen{}\left\{1\right\}\mathclose{}}, {\mathopen{}\left\{2\right\}\mathclose{}}, \ldots, {\mathopen{}\left\{6\right\}\mathclose{}}$. The events ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$ and ${\mathopen{}\left\{5, 6\right\}\mathclose{}}$ from [Example 14](#exm-mutually-exclusive) do not partition $\Omega$: their union leaves out 3 and 4.

> **NOTE:**
>
> **Proposition 2 (An event and its complement partition the sample space)**
>
> For any [event](#def-event) $A$, the event $A$ and its [complement](#def-complement) $\neg A$ are a [partition of](#def-partition) the [sample space](#def-sample-space) $\Omega$: they share no [outcome](#def-experiment-outcome), and together they hold every outcome.
>
> $$\begin{aligned}
> A \cap \neg A &= \emptyset \\
> A \cup \neg A &= \Omega
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. The [sample space](#def-sample-space) $\Omega$ is an [event](#def-event) ([Lemma 1](#lem-sample-space-event)), so a [partition of](#def-partition) it is defined. By [Proposition 1](#prp-complement-set-difference), the [complement](#def-complement) $\neg A$ is the [set difference](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-set-difference) ${\Omega \setminus A}$, which is an event because the events are [closed under](https://morrison-lab.github.io/mcs/chapters/functions.html#def-closed-under) complements in $\Omega$, by the complement requirement of a $\sigma$-algebra. The events $A$ and $\neg A$ are [mutually exclusive](#def-mutually-exclusive), because $\neg A$ contains only [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) not in $A$. Their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $\Omega$, because each element of $\Omega$ is either in $A$ or not in $A$.

> **NOTE:**
>
> **Example 16 (Even and odd rolls)** In [Example 9](#exm-event) and [Example 12](#exm-complement), the [event](#def-event) $A = {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$ and its [complement](#def-complement) $\neg A = {\mathopen{}\left\{1, 3, 5\right\}\mathclose{}}$ are [mutually exclusive](#def-mutually-exclusive), and their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $\Omega= {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$, so they [partition](#def-partition) $\Omega$.

> **NOTE:**
>
> **Definition 12 (Probability measure (probability function))**
>
> A **[probability measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-probability-measure)** (also called a **probability function** [\[7\]](#ref-CaseBerg01), Definition 1.2.4) on a [sample space](#def-sample-space) $\Omega$, often [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\Pr()$ or $\mathbb{P}()$, is a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on the [events](#def-event) of $\Omega$ that gives the whole sample space probability 1 [\[9\]](#ref-wikipedia_probability_space):
>
> $$\Pr(\Omega) = 1$$

> **NOTE:**
>
> *Remark 2* (The probability space). The [sample space](#def-sample-space), its [events](#def-event) and the [probability measure](#def-probability) together form a [probability space](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-probability-space).

> **NOTE:**
>
> **Example 17 (Probability measure for a fair die)** For the die roll in [Example 8](#exm-sample-space), define $\Pr(A) \stackrel{\text{def}}{=}\mathopen{}\left|A\right|\mathclose{} / 6$, where $\mathopen{}\left|A\right|\mathclose{}$ is the number of [outcomes](#def-experiment-outcome) in $A$. This [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is $1/6$ times the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) $\mu(A) = \mathopen{}\left|A\right|\mathclose{}$ on the die rolls ([counting elements is a measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#exm-measure)), so it is a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on the [events](#def-event) of $\Omega$, and it gives
>
> $$\begin{aligned}
> \Pr(\Omega) &= 6/6 \\
> &= 1.
> \end{aligned}$$
>
> The event “the roll is even” from [Example 9](#exm-event) has [probability](#def-probability)
>
> $$\begin{aligned}
> \Pr({\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}) &= 3/6 \\
> &= 1/2.
> \end{aligned}$$

> **NOTE:**
>
> **Corollary 1 (Probability measures are finitely additive)** Every [probability measure](#def-probability) is [finitely additive](https://morrison-lab.github.io/mds/measures-additivity.html#def-finite-additivity): for any [mutually exclusive](#def-mutually-exclusive) [events](#def-event) $A_1, \ldots, A_n$,
>
> $$\Pr(A_1 \cup \cdots \cup A_n) = \sum_{i=1}^n\Pr(A_i)$$

> **NOTE:**
>
> *Proof*. A [probability measure](#def-probability) is a measure ([Definition 12](#def-probability)), so [measures are finitely additive](https://morrison-lab.github.io/mds/measures-measure-spaces.html#cor-measure-finitely-additive) applies to it.

> **NOTE:**
>
> **Theorem 1 (Continuity of probability)**
>
> If the [events](#def-event) $A_1 \supseteq A_2 \supseteq \cdots$ have an empty [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection), $\bigcap_{i=1}^{\infty} A_i = \emptyset$, then their [probabilities](#def-probability) [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) zero:
>
> $$\lim_{n \to \infty} \Pr(A_n) = 0$$

> **NOTE:**
>
> *Proof*. For each $i$, let $B_i \stackrel{\text{def}}{=}A_i \setminus A_{i+1}$, the [outcomes](#def-experiment-outcome) in $A_i$ but not in $A_{i+1}$. Each $B_i = A_i \cap (\Omega\setminus A_{i+1})$ is an [event](#def-event), by [closure properties of a](https://morrison-lab.github.io/mds/measures-sigma-algebras.html#thm-sigma-algebra-closure) $\sigma$-algebra.
>
> *The* $B_i$ are [pairwise disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-pairwise-disjoint). For $i < j$, $B_j \subseteq A_j \subseteq A_{i+1}$, while $B_i$ has no outcomes in $A_{i+1}$, so $B_i \cap B_j = \emptyset$.
>
> $A_n = \bigcup_{i=n}^{\infty} B_i$ for each $n$. For $i \ge n$, $B_i \subseteq A_i \subseteq A_n$, so the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is contained in $A_n$. Conversely, let $\omega\in A_n$. Since $\bigcap_{i} A_i = \emptyset$, $\omega$ is not in every $A_i$; since the $A_i$ are nested, the [indices](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-index-set) $i$ with $\omega\in A_i$ are $1, \ldots, m$ for some $m \ge n$. Then $\omega\in A_m$ and $\omega\notin A_{m+1}$, so $\omega\in B_m$.
>
> $\Pr(A_1)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The events $A_1$ and $\Omega\setminus A_1$ are [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) with union $\Omega$, so [Corollary 1](#cor-probability-finitely-additive) applies to them:
>
> $$\begin{aligned}
> \Pr(A_1)
> &\le \Pr(A_1) + \Pr(\Omega\setminus A_1)
> && \text{(} \Pr(\Omega\setminus A_1) \ge 0 \text{)} \\
> &= \Pr(\Omega)
> && \text{(finite additivity of } \Pr \text{)} \\
> &= 1
> && \text{(definition of a probability measure)}
> \end{aligned}$$
>
> *The [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit).* For each $n$:
>
> $$\begin{aligned}
> \Pr(A_n)
> &= {\Pr\mathopen{}\left(\bigcup_{i=n}^{\infty} B_i\right)\mathclose{}}
> && \text{(} A_n = \bigcup_{i=n}^{\infty} B_i \text{)} \\
> &= \sum_{i=n}^{\infty} \Pr(B_i)
> && \text{(countable additivity; the } B_i \text{ are pairwise disjoint)}
> \end{aligned}$$
>
> With $n = 1$, this says the [series](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) $\sum_{i=1}^{\infty} \Pr(B_i)$ has the finite total $\Pr(A_1)$. So, for $n \ge 2$:
>
> $$\begin{aligned}
> \Pr(A_n)
> &= \sum_{i=1}^{\infty} \Pr(B_i) - \sum_{i=1}^{n-1} \Pr(B_i)
> && \text{(split off the first } n - 1 \text{ terms; the total is finite)} \\
> &= \Pr(A_1) - \sum_{i=1}^{n-1} \Pr(B_i)
> && \text{(the case } n = 1 \text{)}
> \end{aligned}$$
>
> As $n \to \infty$, the [partial sums](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-partial-sum) $\sum_{i=1}^{n-1} \Pr(B_i)$ [converge](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) to the total $\Pr(A_1)$, so $\Pr(A_n) \to \Pr(A_1) - \Pr(A_1) = 0$.

> **NOTE:**
>
> *Remark*. Requiring [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity), not just [finite additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-finite-additivity), enables [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) such as [Theorem 1](#thm-continuity-probability), and it is what makes [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over [countably infinite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countably-infinite) [partitions](#def-partition) valid.

> **NOTE:**
>
> **Theorem 2 (Kolmogorov axioms)** A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\Pr$ that assigns a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\Pr(A)$ to each [event](#def-event) $A$ of a [sample space](#def-sample-space) $\Omega$ is a [probability measure](#def-probability) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) it satisfies:
>
> 1.  For any event $A$, $\Pr(A) \ge 0$.
> 2.  The [probability](#def-probability) of the whole sample space is 1: $$\Pr(\Omega) = 1$$
> 3.  $\Pr$ is [countably additive](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity): for any [mutually exclusive](#def-mutually-exclusive) events $A_1, A_2, \ldots$, $${\Pr\mathopen{}\left(\bigcup_{i=1}^{\infty} A_i\right)\mathclose{}} = \sum_{i=1}^{\infty} \Pr(A_i)$$

> **NOTE:**
>
> *Proof*. Suppose $\Pr$ is a [probability measure](#def-probability). It is a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure), so its values lie in the [extended non-negative reals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-extended-nonneg-reals) $[0, \infty]$, which gives [axiom](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-axiom) 1, and it is [countably additive](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity), which is axiom 3. Axiom 2 is the [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) $\Pr(\Omega) = 1$ in [Definition 12](#def-probability).
>
> Conversely, suppose $\Pr$ satisfies the three axioms. By axiom 1, $\Pr$ takes values in $[0, \infty]$, so axiom 3 says $\Pr$ is countably additive in the sense of the [definition of countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity). Then, by [countable additivity and the empty set](https://morrison-lab.github.io/mds/measures-additivity.html#lem-countable-additivity-empty), $\Pr(\emptyset)$ is 0 or $\infty$; $\Pr(\emptyset)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), so $\Pr(\emptyset) = 0$. So $\Pr$ satisfies both conditions of the [definition of a measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) ($\Pr(\emptyset) = 0$ and countable additivity) and is a measure on the [events](#def-event) of $\Omega$. With axiom 2, $\Pr$ is a probability measure ([Definition 12](#def-probability)).

> **NOTE:**
>
> *Remark*. Many sources define a [probability measure](#def-probability) by these three [axioms](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-axiom) instead; the [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) shows that the two [definitions](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) agree. The axioms are named for Kolmogorov, who introduced them in 1933 [\[10\]](#ref-wikipedia_probability_axioms). The axiom form does not list $\Pr(\emptyset) = 0$; the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) above derives it.

> **NOTE:**
>
> **Theorem 3 (Probability of a subset’s intersection)**
>
> If $A$ and $B$ are [events](#def-event) and $A\subseteq B$, then the [probability](#def-probability) $\Pr(A \cap B)$ of their [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) is the probability $\Pr(A)$ of $A$:
>
> $$\Pr(A \cap B) = \Pr(A) \tag{7}$$

> **NOTE:**
>
> *Proof*. Since $A \subseteq B$, every [outcome](#def-experiment-outcome) in $A$ is also in $B$, so $A \cap B = A$, and therefore $\Pr(A \cap B) = \Pr(A)$.

> **NOTE:**
>
> **Theorem 4 (An event and its complement sum to 1)**
>
> For any [event](#def-event) $A$, the [probability](#def-probability) of $A$ plus the probability of its [complement](#def-complement) $\neg A$ is one:
>
> $$\Pr(A) + \Pr(\neg A) = 1
> \tag{8}$$

> **NOTE:**
>
> *Proof*. By [Proposition 2](#prp-complement-partition), the [events](#def-event) $A$ and $\neg A$ are a [partition](#def-partition) of $\Omega$, so they are [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets), and their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $\Omega$.
>
> $$\begin{aligned}
> \Pr(A) + \Pr(\neg A)
> &= \Pr(A \cup \neg A)
> && \text{(additivity of probability for disjoint events)} \\
> &= \Pr(\Omega)
> && \text{(} A \cup \neg A = \Omega\text{)} \\
> &= 1
> && \text{(probability of the sample space is 1)}
> \end{aligned}$$

> **NOTE:**
>
> **Corollary 2 (Complement rule)**
>
> For any [event](#def-event) $A$, the [probability](#def-probability) of its [complement](#def-complement) $\neg A$ is one minus the probability of $A$:
>
> $$\Pr(\neg A) = 1 - \Pr(A)
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Subtract $\Pr(A)$ from both sides of [Theorem 4](#thm-total-prob-1).

> **NOTE:**
>
> **Corollary 3 (Complement rule in probability (**$\pi$) notation) If the [probability](#def-probability) of an [event](#def-event) $A$ is $\Pr(A)=\pi$, then the probability that $A$ does not [occur](#def-occurs) is:
>
> $$\Pr(\neg A)= 1 - \pi$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \Pr(\neg A) &= 1 - \Pr(A)
> && \text{(complement rule)} \\
> &= 1 - \pi
> && \text{(substitute } \Pr(A) = \pi\text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 18 (Probability of not rolling a six)** For a fair die, the [event](#def-event) “the roll is a six” has [probability](#def-probability) $\pi= 1/6$, so by [Corollary 3](#cor-p-neg) the probability of not rolling a six is $1 - 1/6 = 5/6$.

> **NOTE:**
>
> **Exercise 1 (Compare one statement about Linda with two statements about her)** Linda is outspoken, and she studied philosophy. As a student, she cared deeply about social justice. Two descriptions of her present life are:
>
> - Linda is a bank teller.
> - Linda is a bank teller and is active in the feminist movement.
>
> Most people who were asked picked the second description as the more [probable](#def-probability) one [\[11\]](#ref-wikipedia_conjunction_fallacy).
>
> Can they be right?

> **NOTE:**
>
> *Solution 1*.
>
> No, they cannot be right. Let $T$ be the [event](#def-event) that Linda is a bank teller, and let $F$ be the event that she is active in the feminist movement. If the second description is true, then the first is true as well. The first also allows that Linda is a bank teller who is not active in the movement. The [events](#def-event) $T \cap F$ and $T \cap \neg F$ are [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets), and their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $T$. The [finite additivity of probability](#cor-probability-finitely-additive) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(T\right)\mathclose{}}
> &= {\Pr\mathopen{}\left((T \cap F) \cup (T \cap \neg F)\right)\mathclose{}}
> && \text{(split } T \text{)} \\
> &= {\Pr\mathopen{}\left(T \cap F\right)\mathclose{}} + {\Pr\mathopen{}\left(T \cap \neg F\right)\mathclose{}}
> && \text{(finite additivity)} \\
> &\ge {\Pr\mathopen{}\left(T \cap F\right)\mathclose{}}
> && \text{(no probability is negative)}
> \end{aligned}
> \tag{10}$$
>
> The second description fits Linda better, but its [probability](#def-probability) is no larger.

> **NOTE:**
>
> **Theorem 5 (An event has at least the probability of every event inside it)**
>
> Let $A$ and $B$ be [events](#def-event), and let $A$ be a [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $B$. The [probability](#def-probability) ${\Pr\mathopen{}\left(B\right)\mathclose{}}$ of the larger event is at least the probability ${\Pr\mathopen{}\left(A\right)\mathclose{}}$ of the smaller one [\[10\]](#ref-wikipedia_probability_axioms):
>
> $${\Pr\mathopen{}\left(B\right)\mathclose{}} \ge {\Pr\mathopen{}\left(A\right)\mathclose{}}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. The [set difference](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-set-difference) $B \setminus A$ holds the [outcomes](#def-experiment-outcome) in $B$ that are not in $A$. It is the [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) $B \cap \neg A$ of two [events](#def-event), so [it is an event too](https://morrison-lab.github.io/mds/measures-sigma-algebras.html#thm-sigma-algebra-closure). It is [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) from $A$, and its [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) with $A$ is $B$. The [finite additivity of probability](#cor-probability-finitely-additive) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(B\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(A \cup (B \setminus A)\right)\mathclose{}}
> && \text{(split } B \text{)} \\
> &= {\Pr\mathopen{}\left(A\right)\mathclose{}} + {\Pr\mathopen{}\left(B \setminus A\right)\mathclose{}}
> && \text{(finite additivity)} \\
> &\ge {\Pr\mathopen{}\left(A\right)\mathclose{}}
> && \text{(no probability is negative)}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Example 19 (A roll above 2 is at least as probable as a roll above 4)**
>
> Roll the fair die of [Example 17](#exm-probability). Let $A \stackrel{\text{def}}{=}{\mathopen{}\left\{5, 6\right\}\mathclose{}}$ be the [event](#def-event) that the roll is above $4$, and let $B \stackrel{\text{def}}{=}{\mathopen{}\left\{3, 4, 5, 6\right\}\mathclose{}}$ be the event that it is above $2$. Every roll above $4$ is also above $2$, so $A$ is a [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $B$.
>
> The [probabilities](#def-probability) are ${\Pr\mathopen{}\left(A\right)\mathclose{}} = \tfrac{2}{6}$ and ${\Pr\mathopen{}\left(B\right)\mathclose{}} = \tfrac{4}{6}$, in the order that [Theorem 5](#thm-prob-monotone) gives. The gap between them is the probability $\tfrac{2}{6}$ of $B \setminus A = {\mathopen{}\left\{3, 4\right\}\mathclose{}}$.

> **NOTE:**
>
> **Exercise 2 (Count the rolls that are even or above 3)** Roll the fair die of [Example 17](#exm-probability).
>
> What is the [probability](#def-probability) that the roll is even, or above $3$, or both?

> **NOTE:**
>
> *Solution 2*.
>
> Let $A \stackrel{\text{def}}{=}{\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$ be the [event](#def-event) that the roll is even, and let $B \stackrel{\text{def}}{=}{\mathopen{}\left\{4, 5, 6\right\}\mathclose{}}$ be the event that it is above $3$. At least one of them happens for the four rolls in ${\mathopen{}\left\{2, 4, 5, 6\right\}\mathclose{}}$, so the [probability](#def-probability) is $\tfrac{4}{6}$.
>
> The two probabilities add up to $\tfrac{3}{6} + \tfrac{3}{6} = 1$, which is too much. The rolls $4$ and $6$ are in both events, so that [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) counts them twice. Taking them away once gives the right answer:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(A\right)\mathclose{}} + {\Pr\mathopen{}\left(B\right)\mathclose{}} - {\Pr\mathopen{}\left({\mathopen{}\left\{4, 6\right\}\mathclose{}}\right)\mathclose{}}
> &= \tfrac{3}{6} + \tfrac{3}{6} - \tfrac{2}{6}
> && \text{(count the rolls)} \\
> &= \tfrac{4}{6}
> && \text{(subtract)}
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Theorem 6 (The addition rule: the probability of at least one of two events is the sum of their probabilities minus the probability of both)**
>
> Let $A$ and $B$ be [events](#def-event). The [probability](#def-probability) ${\Pr\mathopen{}\left(A \cup B\right)\mathclose{}}$ that at least one of them happens is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of their probabilities minus the probability ${\Pr\mathopen{}\left(A \cap B\right)\mathclose{}}$ that both happen [\[10\]](#ref-wikipedia_probability_axioms):
>
> $${\Pr\mathopen{}\left(A \cup B\right)\mathclose{}} = {\Pr\mathopen{}\left(A\right)\mathclose{}} + {\Pr\mathopen{}\left(B\right)\mathclose{}} - {\Pr\mathopen{}\left(A \cap B\right)\mathclose{}}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. The [set difference](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-set-difference) $B \setminus A$ holds the [outcomes](#def-experiment-outcome) in $B$ that are not in $A$. It is the [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) $B \cap \neg A$ of two [events](#def-event), so [it is an event too](https://morrison-lab.github.io/mds/measures-sigma-algebras.html#thm-sigma-algebra-closure). For the same reason, $A \cap B$ is an event. The event $B \setminus A$ is [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) from $A$ and from $A \cap B$. The [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of $B \setminus A$ with $A \cap B$ is $B$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(B\right)\mathclose{}}
> &= {\Pr\mathopen{}\left((A \cap B) \cup (B \setminus A)\right)\mathclose{}}
> && \text{(split } B \text{)} \\
> &= {\Pr\mathopen{}\left(A \cap B\right)\mathclose{}} + {\Pr\mathopen{}\left(B \setminus A\right)\mathclose{}}
> && \text{(finite additivity)}
> \end{aligned}
> \tag{15}$$
>
> The union of $B \setminus A$ with $A$ is $A \cup B$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(A \cup B\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(A \cup (B \setminus A)\right)\mathclose{}}
> && \text{(split } A \cup B \text{)} \\
> &= {\Pr\mathopen{}\left(A\right)\mathclose{}} + {\Pr\mathopen{}\left(B \setminus A\right)\mathclose{}}
> && \text{(finite additivity)} \\
> &= {\Pr\mathopen{}\left(A\right)\mathclose{}} + {\Pr\mathopen{}\left(B\right)\mathclose{}} - {\Pr\mathopen{}\left(A \cap B\right)\mathclose{}}
> && \text{(}\href{#eq-prf-prob-union-split}{\text{Equation~15}}\text{)}
> \end{aligned}
> \tag{16}$$
>
> Both displays use the [finite additivity of probability](#cor-probability-finitely-additive).

> **NOTE:**
>
> **Example 20 (Rolling at least one six with two dice)**
>
> Roll two fair dice. The $36$ [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of rolls are equally [probable](#def-probability). Let $A$ be the [event](#def-event) that the first die shows a six, and let $B$ be the event that the second die does. [Figure 1](#fig-prob-union) shows the pairs in each event. By [Theorem 6](#thm-prob-union):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(A \cup B\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(A\right)\mathclose{}} + {\Pr\mathopen{}\left(B\right)\mathclose{}} - {\Pr\mathopen{}\left(A \cap B\right)\mathclose{}}
> && \text{(addition rule)} \\
> &= \tfrac{6}{36} + \tfrac{6}{36} - \tfrac{1}{36}
> && \text{(count the pairs)} \\
> &= \tfrac{11}{36}
> && \text{(subtract)}
> \end{aligned}
> \tag{17}$$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > die_faces <- as.character(1:6)
> >
> > six_groups <- c(
> >   "first die only",
> >   "second die only",
> >   "both dice",
> >   "neither die"
> > )
> >
> > die_pairs <-
> >   tidyr::expand_grid(
> >     first = die_faces,
> >     second = die_faces
> >   ) |>
> >   dplyr::mutate(
> >     sixes = dplyr::case_when(
> >       first == "6" & second == "6" ~ "both dice",
> >       first == "6" ~ "first die only",
> >       second == "6" ~ "second die only",
> >       .default = "neither die"
> >     ),
> >     sixes = factor(
> >       sixes,
> >       levels = six_groups
> >     )
> >   )
> >
> > six_colors <- c(
> >   "skyblue3",
> >   "orange",
> >   "seagreen3",
> >   "grey90"
> > )
> > first_label <- "First die"
> > second_label <- "Second die"
> > six_label <- "Dice that show six"
> >
> > die_plot <-
> >   die_pairs |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second,
> >     fill = sixes
> >   ) +
> >   ggplot2::geom_tile(
> >     color = "white",
> >     linewidth = 1
> >   ) +
> >   ggplot2::scale_fill_manual(values = six_colors) +
> >   ggplot2::labs(
> >     x = first_label,
> >     y = second_label,
> >     fill = six_label
> >   ) +
> >   ggplot2::theme(legend.position = "bottom")
> >
> > print(die_plot)
> > ```
> >
> > [![A grid of six columns for the first die and six rows for the second die. The column of first-die sixes and the row of second-die sixes are colored, with five cells each outside their shared cell. The shared cell, where both dice show six, has a third color. The other 25 cells are grey.](probability-basics_files/figure-html/unnamed-chunk-2-1.png)](probability-basics_files/figure-html/unnamed-chunk-2-1.png "Figure 1: The 36 pairs of rolls. The pair with two sixes is in both events, so adding the two probabilities counts it twice.")
> >
> > Figure 1: The 36 [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of rolls. The pair with two sixes is in both [events](#def-event), so adding the two [probabilities](#def-probability) counts it twice.

> **NOTE:**
>
> **Definition 13 (Choosing at random)** Let $S$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) with a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) $\mu$ such that $\mu(S) \in (0, \infty)$. To **choose an [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of** $S$ at random is to run a [random experiment](#def-random-experiment) whose [sample space](#def-sample-space) is $S$ and whose [probability measure](#def-probability) is the [uniform distribution](random-variables.llms.md#def-uniform-set) on $S$:
>
> $${\Pr\mathopen{}\left(\text{the chosen element is in } A\right)\mathclose{}} = \frac{\mu(A)}{\mu(S)}, \quad A \subseteq S.
> \tag{18}$$

> **NOTE:**
>
> **Example 21 (Choosing at random from a finite set and from an interval)** For a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) $S$, let $\mu(A) = \mathopen{}\left|A\right|\mathclose{}$ be the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#exm-measure). Then $\Pr(A) = \mathopen{}\left|A\right|\mathclose{} / \mathopen{}\left|S\right|\mathclose{}$, so every [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $S$ has the same [probability](#def-probability) $1/\mathopen{}\left|S\right|\mathclose{}$.
>
> For the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $S = [0, 1]$, let $\mu(A)$ be the length of $A$. Then $\Pr(A)$ is the length of $A$, so the probability that the chosen number lies in $[0.2, 0.5]$ is $0.3$. The chosen number has the $\text{Uniform}(0, 1)$ distribution.
>
> The [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) have infinite counting measure, so they have no choice [at random](#def-random-choice) in this sense.

> **NOTE:**
>
> **Example 22 (Choosing a car at random from the Auto data)** The Auto data of [Example 7](#exm-random-experiment) have 392 car models. Let $S$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of car models in the data. Choosing a car [at random](#def-random-choice) from $S$ ([Definition 13](#def-random-choice)), with the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure), gives each car [probability](#def-probability) $1/\mathopen{}\left|S\right|\mathclose{}$, so the probability that the car has four cylinders is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of cars with four cylinders:
>
> ``` downlit
> # read the local copy of the Auto data (one row per car model):
> auto <- read.csv("data/auto.csv")
>
> # the event "four cylinders" is the set of rows where cylinders == 4;
> # the mean of the logical vector is |A| / |S|, the probability in
> # the definition of choosing at random:
> mean(auto$cylinders == 4)
> #> [1] 0.5076531
> ```

# 2 Odds

> **NOTE:**
>
> **Definition 14 (Odds)** Let $A$ be an [event](#def-event) with [probability](#def-probability) $\mathbb{P}(A) \in (0, 1)$. The **odds** of $A$ are [\[12\]](#ref-wikipedia_odds)
>
> $$\omega\stackrel{\text{def}}{=}\frac{\mathbb{P}(A)}{1 - \mathbb{P}(A)} \in (0, \infty).$$

> **NOTE:**
>
> **Example 23 (Odds that a car in the Auto data is American)** In the Auto data of [Example 7](#exm-random-experiment), let $A$ be the [event](#def-event) that a car [chosen at random](#def-random-choice) is American, which the data code as `origin == 1`. Its [probability](#def-probability) is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of American cars, as in [Example 22](#exm-random-choice-auto), and its [odds](#def-odds) follow from [Definition 14](#def-odds):
>
> ``` downlit
> auto <- read.csv("data/auto.csv")
> p_american <- mean(auto$origin == 1)
> c(probability = p_american, odds = p_american / (1 - p_american))
> #> probability        odds 
> #>    0.625000    1.666667
> ```
>
> The odds 1.67 say that an American car is about 1.7 times as likely as a car of non-American origin.

> **NOTE:**
>
> **Lemma 2 (One over one plus the odds is the complement probability)** Let $A$ be an [event](#def-event) with [probability](#def-probability) $\mathbb{P}(A) \in (0, 1)$ and [odds](#def-odds) $\omega$. One over one plus the odds of $A$ is the probability that $A$ does not happen:
>
> $$\frac{1}{1 + \omega} = 1 - \mathbb{P}(A).$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \frac{1}{1 + \omega}
> &= \frac{1}{1 + \frac{\mathbb{P}(A)}{1 - \mathbb{P}(A)}}
> && \text{(definition of the odds)}
> \\&= \frac{1}{\frac{1 - \mathbb{P}(A)}{1 - \mathbb{P}(A)} + \frac{\mathbb{P}(A)}{1 - \mathbb{P}(A)}}
> && \text{(} 1 = \tfrac{1 - \mathbb{P}(A)}{1 - \mathbb{P}(A)} \text{)}
> \\&= \frac{1}{\frac{1 - \mathbb{P}(A) + \mathbb{P}(A)}{1 - \mathbb{P}(A)}}
> && \text{(add fractions with a common denominator)}
> \\&= \frac{1}{\frac{1}{1 - \mathbb{P}(A)}}
> && \text{(} {-\mathbb{P}(A)} + \mathbb{P}(A) = 0 \text{)}
> \\&= 1 - \mathbb{P}(A)
> && \text{(the reciprocal of a reciprocal)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 24 (The probability that a car in the Auto data is not American, from the odds)**
>
> For the [event](#def-event) $A$ of [Example 23](#exm-odds-auto), [Lemma 2](#lem-complement-from-odds) says that one over one plus the [odds](#def-odds) is the [probability](#def-probability) that the car is not American:
>
> ``` downlit
> odds_american <- p_american / (1 - p_american)
> c(from_odds = 1 / (1 + odds_american), complement = 1 - p_american)
> #>  from_odds complement 
> #>      0.375      0.375
> ```
>
> Both ways give 0.375.

> **NOTE:**
>
> **Lemma 3 (The odds over one plus the odds is the probability)** Let $A$ be an [event](#def-event) with [probability](#def-probability) $\mathbb{P}(A) \in (0, 1)$ and [odds](#def-odds) $\omega$. The odds of $A$ over one plus the odds of $A$ is the probability of $A$:
>
> $$\frac{\omega}{1 + \omega} = \mathbb{P}(A).$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \frac{\omega}{1 + \omega}
> &= \omega\cdot \frac{1}{1 + \omega}
> && \text{(} \tfrac{a}{b} = a \cdot \tfrac{1}{b} \text{)}
> \\&= \omega\cdot (1 - \mathbb{P}(A))
> && \text{(one over one plus the odds)}
> \\&= \frac{\mathbb{P}(A)}{1 - \mathbb{P}(A)} \cdot (1 - \mathbb{P}(A))
> && \text{(definition of the odds)}
> \\&= \mathbb{P}(A)
> && \text{(} \tfrac{a}{b} \cdot b = a \text{)}
> \end{aligned}$$
>
> The second equality applies [Lemma 2](#lem-complement-from-odds).

> **NOTE:**
>
> **Example 25 (The probability that a car in the Auto data is American, from the odds)**
>
> For the [event](#def-event) $A$ of [Example 23](#exm-odds-auto), [Lemma 3](#lem-prob-from-odds) says that the [odds](#def-odds) over one plus the odds is the [probability](#def-probability) that the car is American:
>
> ``` downlit
> odds_american <- p_american / (1 - p_american)
> c(from_odds = odds_american / (1 + odds_american), probability = p_american)
> #>   from_odds probability 
> #>       0.625       0.625
> ```
>
> Both ways give 0.625.

> **NOTE:**
>
> **Definition 15 (Log-odds (also called the logit))** The **log-odds**, also called the **logit**, of an [event](#def-event) $A$ with [probability](#def-probability) $\mathbb{P}(A) \in (0, 1)$ are the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) of its [odds](#def-odds) [\[13\]](#ref-wikipedia_logit):
>
> $$\eta\stackrel{\text{def}}{=}{\operatorname{log}\mathopen{}\left\{\omega\right\}\mathclose{}} = {\operatorname{log}\mathopen{}\left\{\frac{\mathbb{P}(A)}{1 - \mathbb{P}(A)}\right\}\mathclose{}} \in \mathbb{R}.$$

> **NOTE:**
>
> **Example 26 (Log-odds that a car in the Auto data is American)** For the [event](#def-event) $A$ of [Example 23](#exm-odds-auto), the [log-odds](#def-log-odds) of [Definition 15](#def-log-odds) are:
>
> ``` downlit
> log(p_american / (1 - p_american))
> #> [1] 0.5108256
> ```
>
> The log-odds are positive because the [odds](#def-odds) exceed 1: an American car is more likely than not.

> **NOTE:**
>
> **Lemma 4 (The exponential of minus the log-odds is one over the odds)** Let $A$ be an [event](#def-event) with [probability](#def-probability) $\mathbb{P}(A) \in (0, 1)$, [odds](#def-odds) $\omega$ and [log-odds](#def-log-odds) $\eta$. The [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of minus the log-odds of $A$ is one over its odds:
>
> $$\text{e}^{-\eta} = \frac{1}{\omega}.$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \text{e}^{-\eta}
> &= \text{e}^{-{\operatorname{log}\mathopen{}\left\{\omega\right\}\mathclose{}}}
> && \text{(definition of the log-odds)}
> \\&= \frac{1}{\text{e}^{{\operatorname{log}\mathopen{}\left\{\omega\right\}\mathclose{}}}}
> && \text{(} \text{e}^{-x} = 1 / \text{e}^{x} \text{)}
> \\&= \frac{1}{\omega}
> && \text{(the exponential undoes the natural logarithm)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 27 (The exponential of minus the log-odds that a car in the Auto data is American)**
>
> For the [event](#def-event) $A$ of [Example 23](#exm-odds-auto), [Lemma 4](#lem-exp-neg-log-odds) says that the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of minus the [log-odds](#def-log-odds) is one over the [odds](#def-odds):
>
> ``` downlit
> odds_american <- p_american / (1 - p_american)
> log_odds_american <- log(odds_american)
> exp_neg_log_odds <- exp(-log_odds_american)
> c(exp_neg_log_odds = exp_neg_log_odds, one_over_odds = 1 / odds_american)
> #> exp_neg_log_odds    one_over_odds 
> #>              0.6              0.6
> ```
>
> Both ways give 0.6.

[Figure 2](#fig-prob-odds-log-odds) shows these conversions together. Its bottom left arrow is [Lemma 3](#lem-prob-from-odds), and its bottom right arrow undoes the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) in [Definition 15](#def-log-odds).

> **NOTE:**
>
> $$\pi
> \overbrace{
> \underbrace{
> \underset{\xleftarrow[\frac{\omega}{1 + \omega}]{}}{\xrightarrow{\frac{\pi}{1 - \pi}}}
> \omega
> \underset{\xleftarrow[{\operatorname{exp}\mathopen{}\left\{\eta\right\}\mathclose{}}]{}}{\xrightarrow{{\operatorname{log}\mathopen{}\left\{\omega\right\}\mathclose{}}}}
> }_{{\operatorname{expit}\mathopen{}\left\{\eta\right\}\mathclose{}}}
> }^{{\operatorname{logit}\mathopen{}\left\{\pi\right\}\mathclose{}}}
> \eta$$
>
> Figure 2: The [probability](#def-probability) $\pi= \mathbb{P}(A)$, [odds](#def-odds) $\omega$, and [log-odds](#def-log-odds) $\eta$ of an [event](#def-event) $A$. The upper arrows convert each quantity into the next, and the bottom arrows convert back. Composing the two upper arrows gives the [logit function](#def-log-odds), which takes $\pi$ to $\eta$. Composing the two bottom arrows gives the [expit](https://morrison-lab.github.io/mcs/chapters/functions.html#def-logistic-function), also called the [logistic function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-logistic-function), which takes $\eta$ back to $\pi$.

# 3 Conditional probability

> **NOTE:**
>
> **Definition 16 (Conditional probability)**
>
> Let $A$ and $B$ be [events](#def-event), where $B$ has a positive [probability](#def-probability). The **conditional probability** of $A$ given $B$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) ${{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}}$, is the probability of the [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) of $A$ and $B$ divided by the probability of $B$ [\[14\]](#ref-wiktionary_conditional_probability), [\[15\]](#ref-wikipedia_conditional_probability):
>
> $${{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} \stackrel{\text{def}}{=}\frac{\Pr(A \cap B)}{\Pr(B)} \tag{19}$$

> **NOTE:**
>
> *Remark*.
>
> Geometrically and computationally, [conditioning](#def-conditional-prob) on an [event](#def-event) $B$ can be viewed as *slicing* the [sample space](#def-sample-space) to retain only the [outcomes](#def-experiment-outcome) compatible with $B$, and then *renormalizing* the remaining [probabilities](#def-probability) (dividing by $\Pr(B)$) so that they [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to 1 [\[16, Sec. 2.7.4\]](#ref-ross-probsim).

> **NOTE:**
>
> **Example 28 (Rolling a six, given an even roll)**
>
> Roll the fair die of [Example 17](#exm-probability). Let $A = {\mathopen{}\left\{6\right\}\mathclose{}}$ be the [event](#def-event) of a six, and let $B = {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}$ be the event of an even roll. Their [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) is $A \cap B = {\mathopen{}\left\{6\right\}\mathclose{}}$, so the [conditional probability](#def-conditional-prob) of a six given an even roll is:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}}
> &= \frac{\Pr(A \cap B)}{\Pr(B)}
> && \text{(definition of conditional probability)} \\
> &= \frac{1/6}{3/6}
> && \text{(substitute the probabilities)} \\
> &= \frac{1}{3}
> && \text{(simplify)}
> \end{aligned}
> \tag{20}$$
>
> [Figure 3](#fig-conditional-prob-die) shows the [probability](#def-probability) of each number, for any roll and given an even roll.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > roll <- 1:6
> > is_even <- roll %in% c(2, 4, 6)
> > roll_label <- factor(roll)
> > any_roll <- tibble::tibble(
> >   Roll = roll_label,
> >   Probability = 1 / 6,
> >   Condition = "Any roll"
> > )
> > even_roll <- tibble::tibble(
> >   Roll = roll_label,
> >   Probability = is_even / 3,
> >   Condition = "Given an even roll"
> > )
> > die_probs <- dplyr::bind_rows(any_roll, even_roll)
> > die_probs |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = Roll,
> >     y = Probability
> >   ) +
> >   ggplot2::geom_col() +
> >   ggplot2::facet_wrap(~Condition) +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![Two bar charts of probability against the roll, from 1 to 6. For any roll, all six bars have height 1/6. Given an even roll, the bars at 2, 4 and 6 have height 1/3, and the odd rolls have probability 0.](probability-basics_files/figure-html/unnamed-chunk-9-1.png)](probability-basics_files/figure-html/unnamed-chunk-9-1.png "Figure 3: Probability of each roll of a fair die, for any roll and given an even roll. Given an even roll, the odd numbers have probability 0, and the probability of each even number grows from 1/6 to 1/3.")
> >
> > Figure 3: [Probability](#def-probability) of each roll of a fair die, for any roll and given an even roll. Given an even roll, the [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd) numbers have probability $0$, and the probability of each even number grows from $1/6$ to $1/3$.

> **NOTE:**
>
> **Theorem 7 (Law of conditional probability: the probability of an intersection is a conditional probability times a probability)**
>
> Let $A$ and $B$ be [events](#def-event), where $B$ has a positive [probability](#def-probability). The probability of their [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) is the [conditional probability](#def-conditional-prob) of $A$ given $B$, times the probability of $B$:
>
> $$\Pr(A \cap B) = {{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} \cdot\Pr(B) \tag{21}$$
>
> This law is also called the probability chain rule and the general product rule.

> **NOTE:**
>
> *Proof*. Multiply both sides of [Definition 16](#def-conditional-prob) by $\Pr(B)$:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} &= \frac{\Pr(A \cap B)}{\Pr(B)} && \text{(definition of conditional probability)}
> \\ \Pr(A \cap B) &= {{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} \cdot\Pr(B) && \text{(multiply both sides by } \Pr(B) \text{)}
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> **Example 29 (Applying the law of conditional probability)**
>
> Suppose 30% of adults exercise regularly, and 60% of the adults who exercise regularly have low blood pressure. Choose an adult [at random](#def-random-choice). Let $E$ be the [event](#def-event) that this adult exercises regularly, and let $L$ be the event that this adult has low blood pressure. The two given [probabilities](#def-probability) are:
>
> $$\Pr(E) = 0.30, \qquad {{\Pr\mathopen{}\left(L \mid E\right)\mathclose{}}} = 0.60 \tag{23}$$
>
> [The probability of an intersection is a conditional probability times a probability](#thm-law-conditional-prob), so the probability that this adult both exercises regularly and has low blood pressure is:
>
> $$\begin{aligned}
> \Pr(L \cap E) &= {{\Pr\mathopen{}\left(L \mid E\right)\mathclose{}}} \cdot\Pr(E)
> && \text{(law of conditional probability)} \\
> &= 0.60 \cdot 0.30
> && \text{(substitute)} \\
> &= 0.18
> && \text{(multiply)}
> \end{aligned}
> \tag{24}$$
>
> [Figure 4](#fig-law-conditional-prob) draws this product as an area.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > prob_exercise <- 0.30
> > prob_low_given_exercise <- 0.60
> > adults <- tibble::tribble(
> >   ~Adults, ~width, ~height,
> >   "All", 1, 1,
> >   "Exercise regularly", prob_exercise, 1,
> >   "Exercise and low blood pressure", prob_exercise, prob_low_given_exercise
> > )
> > adults <- dplyr::mutate(
> >   adults,
> >   Adults = factor(Adults, levels = Adults),
> >   `Fraction of all adults` = width / 2,
> >   `Fraction of the people in the strip` = height / 2
> > )
> > adults |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Fraction of all adults`,
> >     y = `Fraction of the people in the strip`,
> >     width = width,
> >     height = height,
> >     fill = Adults
> >   ) +
> >   ggplot2::geom_tile(color = "black") +
> >   ggplot2::scale_fill_grey(
> >     start = 0.95,
> >     end = 0.4
> >   ) +
> >   ggplot2::coord_equal() +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![A unit square that stands for all adults. A strip on the left, 0.3 wide and as high as the square, stands for the adults who exercise regularly. The lower 0.6 of this strip, with area 0.18, stands for those who also have low blood pressure.](probability-basics_files/figure-html/unnamed-chunk-10-1.png)](probability-basics_files/figure-html/unnamed-chunk-10-1.png "Figure 4: All adults together have area 1. The medium and dark parts together are the adults who exercise regularly. The dark rectangle is 0.30 wide and 0.60 high, so its area is the probability 0.18 of both events.")
> >
> > Figure 4: All adults together have area 1. The medium and dark parts together are the adults who exercise regularly. The dark rectangle is $0.30$ wide and $0.60$ high, so its area is the [probability](#def-probability) $0.18$ of both [events](#def-event).

> **NOTE:**
>
> **Theorem 8 (Chain rule for several events: the probability of an intersection is a product of conditional probabilities)**
>
> Let $A_1, \dots, A_n$ be [events](#def-event) for which $A_1 \cap \dots \cap A_{n-1}$ has a positive [probability](#def-probability). The probability $\Pr(A_1 \cap \dots \cap A_n)$ that all $n$ events [occur](#def-occurs) is the probability of the first event, times the [conditional probability](#def-conditional-prob) of each later event given all the events before it:
>
> $$\Pr(A_1 \cap \dots \cap A_n)
> = \Pr(A_1) \prod_{i=2}^{n} {{\Pr\mathopen{}\left(A_i \mid A_1 \cap \dots \cap A_{i-1}\right)\mathclose{}}}
> \tag{25}$$

> **NOTE:**
>
> *Proof*. For $n = 2$, the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is [Theorem 7](#thm-law-conditional-prob). Suppose it holds for $n - 1$ [events](#def-event), and let $B = A_1 \cap \dots \cap A_{n-1}$. Then $\Pr(B) > 0$, so [Theorem 7](#thm-law-conditional-prob) applies to $A_n$ and $B$:
>
> $$\begin{aligned}
> \Pr(A_1 \cap \dots \cap A_n)
> &= \Pr(A_n \cap B)
> && \text{(definition of } B \text{)}
> \\ &= {{\Pr\mathopen{}\left(A_n \mid B\right)\mathclose{}}} \cdot\Pr(B)
> && \text{(law of conditional probability)}
> \end{aligned}
> \tag{26}$$
>
> Each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A_1 \cap \dots \cap A_{i-1}$ with $i \le n - 1$ contains $B$, so its [probability](#def-probability) is at least $\Pr(B) > 0$, and the statement for $n - 1$ events expands $\Pr(B)$.

> **NOTE:**
>
> **Example 30 (Three hearts in a row)**
>
> Deal three cards, without replacement, from a shuffled standard deck of 52 cards, 13 of which are hearts. Let $A_i$ be the [event](#def-event) that card $i$ is a heart. After $i - 1$ hearts have been dealt, $13 - (i - 1)$ of the remaining $52 - (i - 1)$ cards are hearts, so by [Theorem 8](#thm-chain-rule-events):
>
> $$\begin{aligned}
> &\Pr(A_1 \cap A_2 \cap A_3) \\
> &= \Pr(A_1) \cdot{{\Pr\mathopen{}\left(A_2 \mid A_1\right)\mathclose{}}} \cdot{{\Pr\mathopen{}\left(A_3 \mid A_1 \cap A_2\right)\mathclose{}}}
> && \text{(chain rule)}
> \\ &= \frac{13}{52} \cdot\frac{12}{51} \cdot\frac{11}{50}
> && \text{(count the hearts)}
> \\ &= \frac{1716}{132600}
> && \text{(multiply)}
> \\ &\approx 0.0129
> && \text{(divide)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> **Theorem 9 (Law of total probability)**
>
> If $B_1, B_2, \ldots$ is a [partition](#def-partition) of the [sample space](#def-sample-space), then the [probability](#def-probability) $\Pr(A)$ of any [event](#def-event) $A$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the probabilities $\Pr(A \cap B_i)$ [\[17\]](#ref-wikipedia_law_of_total_probability):
>
> $$\Pr(A) = \sum_{i=1}^{\infty} \Pr(A \cap B_i) \tag{28}$$

> **NOTE:**
>
> *Proof*. Since $B_1, B_2, \ldots$ [partition](#def-partition) the [sample space](#def-sample-space), the [events](#def-event) $A \cap B_1, A \cap B_2, \ldots$ are [mutually exclusive](#def-mutually-exclusive) and their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $A$. By [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity):
>
> $$\begin{aligned}
> \Pr(A)
> &= {\Pr\mathopen{}\left(\bigcup_{i=1}^{\infty} (A \cap B_i)\right)\mathclose{}} && \text{(the union is } A \text{)}
> \\&= \sum_{i=1}^{\infty} \Pr(A \cap B_i) && \text{(countable additivity)}
> \end{aligned}
> \tag{29}$$

> **NOTE:**
>
> **Theorem 10 (Law of total probability: the probability of an event is a weighted sum of conditional probabilities)**
>
> Let $A$ be an [event](#def-event), and let $B_1, B_2, \ldots$ be a [partition of](#def-partition) the [sample space](#def-sample-space), with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) or infinitely many parts, whose events each have a positive [probability](#def-probability). The probability of $A$ is the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of its [conditional probabilities](#def-conditional-prob) given the parts, each times the probability of its part:
>
> $$\Pr(A) = \sum_{i} {{\Pr\mathopen{}\left(A \mid B_i\right)\mathclose{}}} \cdot\Pr(B_i) \tag{30}$$

> **NOTE:**
>
> *Proof*. [Theorem 9](#thm-total-prob) needs infinitely many parts. If there are only [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set), follow them with empty [events](#def-event). Each empty event adds $\Pr(A \cap \emptyset) = 0$, so the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) below runs over the given parts only. Every given part $B_i$ has a positive [probability](#def-probability), so [Theorem 7](#thm-law-conditional-prob) applies to its summand:
>
> $$\begin{aligned}
> \Pr(A)
> &= \sum_{i} \Pr(A \cap B_i) && \text{(law of total probability)}
> \\&= \sum_{i} {{\Pr\mathopen{}\left(A \mid B_i\right)\mathclose{}}} \cdot\Pr(B_i) && \text{(law of conditional probability)}
> \end{aligned}
> \tag{31}$$

> **NOTE:**
>
> **Theorem 11 (Bayes’ theorem: reversing a conditional probability multiplies it by a ratio of probabilities)**
>
> Let $A$ and $B$ be [events](#def-event) that both have a positive [probability](#def-probability). The [conditional probability](#def-conditional-prob) of $A$ given $B$ is the conditional probability of $B$ given $A$, times the probability of $A$, divided by the probability of $B$ [\[18\]](#ref-wikipedia_bayes_theorem):
>
> $${{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} = \frac{{{\Pr\mathopen{}\left(B \mid A\right)\mathclose{}}} \cdot\Pr(A)}{\Pr(B)} \tag{32}$$

> **NOTE:**
>
> *Proof*. Start from [Definition 16](#def-conditional-prob), and apply [Theorem 7](#thm-law-conditional-prob) to the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator):
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}}
> &= \frac{\Pr(A \cap B)}{\Pr(B)}
> && \text{(definition of conditional probability)} \\
> &= \frac{\Pr(B \cap A)}{\Pr(B)}
> && \text{(intersection is commutative)} \\
> &= \frac{{{\Pr\mathopen{}\left(B \mid A\right)\mathclose{}}} \cdot\Pr(A)}{\Pr(B)}
> && \text{(law of conditional probability)}
> \end{aligned}
> \tag{33}$$

> **NOTE:**
>
> **Example 31 (Positive predictive value of a medical test)**
>
> A test for a disease is positive for 99% of the people who have the disease (its sensitivity), and negative for 99% of the people who do not (its specificity). Of all people, 7% have the disease (its prevalence).
>
> Choose a person [at random](#def-random-choice). Let $D$ be the [event](#def-event) that the person has the disease, let ${+}$ be the event that the test is positive, and let ${-}= \neg {+}$ be the event that the test is negative. The given [probabilities](#def-probability) are:
>
> $${{\Pr\mathopen{}\left({+} \mid D\right)\mathclose{}}} = 0.99, \qquad {{\Pr\mathopen{}\left({-} \mid\neg D\right)\mathclose{}}} = 0.99, \qquad \Pr(D) = 0.07 \tag{34}$$
>
> Every test is either positive or negative, so the [conditional probabilities](#def-conditional-prob) of ${+}$ and ${-}$ given $\neg D$ add to 1. The conditional probability of a positive test given no disease is therefore:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left({+} \mid\neg D\right)\mathclose{}}}
> &= 1 - {{\Pr\mathopen{}\left({-} \mid\neg D\right)\mathclose{}}}
> && \text{(the two add to 1)} \\
> &= 1 - 0.99
> && \text{(substitute)} \\
> &= 0.01
> && \text{(subtract)}
> \end{aligned}
> \tag{35}$$
>
> [Theorem 10](#thm-total-prob-conditional) gives the probability of a positive test, because $D$ and $\neg D$ are a [partition of](#def-partition) the [sample space](#def-sample-space):
>
> $$\begin{aligned}
> &\Pr({+}) \\
> &= {{\Pr\mathopen{}\left({+} \mid D\right)\mathclose{}}} \cdot\Pr(D) + {{\Pr\mathopen{}\left({+} \mid\neg D\right)\mathclose{}}} \cdot\Pr(\neg D)
> && \text{(total probability)} \\
> &= 0.99 \cdot 0.07 + 0.01 \cdot 0.93
> && \text{(substitute)} \\
> &= 0.0693 + 0.0093
> && \text{(multiply)} \\
> &= 0.0786
> && \text{(add)}
> \end{aligned}
> \tag{36}$$
>
> [Theorem 11](#thm-bayes) then gives the conditional probability of the disease given a positive test:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(D \mid{+}\right)\mathclose{}}}
> &= \frac{{{\Pr\mathopen{}\left({+} \mid D\right)\mathclose{}}} \cdot\Pr(D)}{\Pr({+})}
> && \text{(Bayes' theorem)} \\
> &= \frac{0.99 \cdot 0.07}{0.0786}
> && \text{(substitute)} \\
> &= \frac{0.0693}{0.0786}
> && \text{(multiply)} \\
> &\approx 0.88
> && \text{(divide)}
> \end{aligned}
> \tag{37}$$
>
> The test is right for 99% of the people in each group, but only about 88% of the people who test positive have the disease, because few people have it. [Figure 5](#fig-exm-bayes) shows the same numbers as counts.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > people <- 10000
> > percent_sick <- 7
> > people_sick <- people * percent_sick / 100
> > people_healthy <- people - people_sick
> > true_positives <- people_sick * 0.99
> > false_positives <- people_healthy * 0.01
> > positive_tests <- tibble::tribble(
> >   ~Person, ~`Positive tests`,
> >   "Has the disease", true_positives,
> >   "Does not have the disease", false_positives
> > )
> > positive_tests |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Positive tests`,
> >     y = Person,
> >     label = `Positive tests`
> >   ) +
> >   ggplot2::geom_col() +
> >   ggplot2::geom_text(hjust = -0.3) +
> >   ggplot2::xlim(0, 800) +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![Bar chart of the number of positive tests among 10,000 people, by disease status. The bar for people with the disease reaches 693, and the bar for people without it reaches 93.](probability-basics_files/figure-html/unnamed-chunk-11-1.png)](probability-basics_files/figure-html/unnamed-chunk-11-1.png "Figure 5: Positive tests among 10,000 people, when every percentage of the example holds exactly. The people with the disease are 693 of the 786 who test positive, which is about 88%.")
> >
> > Figure 5: Positive tests among 10,000 people, when every percentage of the example holds exactly. The people with the disease are $693$ of the $786$ who test positive, which is about 88%.

> **NOTE:**
>
> **Definition 17 (Prior probability)**
>
> Let $A$ and $B$ be [events](#def-event), where $B$ is evidence about whether $A$ [occurs](#def-occurs). The **prior probability** of $A$, or **prior**, is the [probability](#def-probability) of $A$ before the evidence is taken into account [\[19\]](#ref-wiktionary_prior_probability), [\[20\]](#ref-wikipedia_prior_probability):
>
> $$\text{prior probability of } A \stackrel{\text{def}}{=}\Pr(A) \tag{38}$$

> **NOTE:**
>
> **Definition 18 (Posterior probability)**
>
> Let $A$ and $B$ be [events](#def-event), where $B$ is evidence about whether $A$ [occurs](#def-occurs) and has a positive [probability](#def-probability). The **posterior probability** of $A$, or **posterior**, is the [conditional probability](#def-conditional-prob) of $A$ given the evidence [\[21\]](#ref-wiktionary_posterior_probability), [\[22\]](#ref-wikipedia_posterior_probability):
>
> $$\text{posterior probability of } A \stackrel{\text{def}}{=}{{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} \tag{39}$$

> **NOTE:**
>
> **Example 32 (The probability of disease before and after a test)**
>
> In [Example 31](#exm-bayes), the [event](#def-event) $D$ is that a person has the disease, and a positive or a negative test is the evidence. The [prior probability](#def-prior-probability) of the disease is its prevalence, $\Pr(D) = 0.07$. The [posterior probability](#def-posterior-probability) depends on the test. After a positive test, it is ${{\Pr\mathopen{}\left(D \mid{+}\right)\mathclose{}}} \approx 0.88$. After a negative test, it is:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(D \mid{-}\right)\mathclose{}}}
> &= \frac{{{\Pr\mathopen{}\left({-} \mid D\right)\mathclose{}}} \cdot\Pr(D)}{\Pr({-})}
> && \text{(Bayes' theorem)} \\
> &= \frac{\mathopen{}\left(1 - 0.99\right)\mathclose{} \cdot 0.07}{1 - 0.0786}
> && \text{(substitute)} \\
> &= \frac{0.0007}{0.9214}
> && \text{(simplify)} \\
> &\approx 0.0008
> && \text{(divide)}
> \end{aligned}
> \tag{40}$$
>
> A positive test raises the [probability](#def-probability) of the disease from 7% to about 88%, and a negative test reduces it to less than 0.1%. [Figure 6](#fig-prior-posterior) compares the three probabilities.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > sick_positive <- 0.99 * 0.07
> > sick_negative <- 0.01 * 0.07
> > healthy_positive <- 0.01 * 0.93
> > healthy_negative <- 0.99 * 0.93
> > after_positive <- sick_positive / (sick_positive + healthy_positive)
> > after_negative <- sick_negative / (sick_negative + healthy_negative)
> > disease_probs <- tibble::tribble(
> >   ~Evidence, ~`Probability of the disease`,
> >   "None (prior)", 0.07,
> >   "Positive test (posterior)", after_positive,
> >   "Negative test (posterior)", after_negative
> > )
> > disease_probs <- dplyr::mutate(
> >   disease_probs,
> >   Evidence = factor(Evidence, levels = Evidence),
> >   label = signif(`Probability of the disease`, 2)
> > )
> > disease_probs |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = Evidence,
> >     y = `Probability of the disease`,
> >     label = label
> >   ) +
> >   ggplot2::geom_col() +
> >   ggplot2::geom_text(vjust = -0.5) +
> >   ggplot2::ylim(0, 1) +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![Bar chart of the probability of the disease. The bar before the test reaches 0.07, the bar after a positive test reaches 0.88, and the bar after a negative test is too short to see, at 0.0008.](probability-basics_files/figure-html/unnamed-chunk-12-1.png)](probability-basics_files/figure-html/unnamed-chunk-12-1.png "Figure 6: Prior probability and posterior probabilities of the disease in Example 31.")
> >
> > Figure 6: [Prior probability](#def-prior-probability) and [posterior probabilities](#def-posterior-probability) of the disease in [Example 31](#exm-bayes).

> **NOTE:**
>
> **Exercise 3 (Turn a conditional around)**
>
> Let $A$ and $B$ be [events](#def-event) that both have a positive [probability](#def-probability). [Definition 16](#def-conditional-prob) writes ${{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}}$ with the probability $\Pr(A \cap B)$. The [conditional probability](#def-conditional-prob) ${{\Pr\mathopen{}\left(B \mid A\right)\mathclose{}}}$ contains it too.
>
> Express ${{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}}$ with only ${{\Pr\mathopen{}\left(B \mid A\right)\mathclose{}}}$, $\Pr(A)$, and $\Pr(B)$.

> **NOTE:**
>
> *Solution 3*.
>
> Multiply both sides of [Definition 16](#def-conditional-prob) by $\Pr(B)$, and do the same with $A$ and $B$ swapped:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} \cdot\Pr(B)
> &= \Pr(A \cap B)
> && \text{(definition, times } \Pr(B) \text{)} \\
> &= \Pr(B \cap A)
> && \text{(intersection is commutative)} \\
> &= {{\Pr\mathopen{}\left(B \mid A\right)\mathclose{}}} \cdot\Pr(A)
> && \text{(definition, times } \Pr(A) \text{)}
> \end{aligned}
> \tag{41}$$
>
> Dividing both sides by $\Pr(B)$ gives [Bayes’ theorem](#thm-bayes):
>
> $${{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}} = \frac{{{\Pr\mathopen{}\left(B \mid A\right)\mathclose{}}} \cdot\Pr(A)}{\Pr(B)} \tag{42}$$
>
> The two [conditional probabilities](#def-conditional-prob) exist because $\Pr(A)$ and $\Pr(B)$ are positive, and the solution uses no other assumption.
>
> When $B$ is evidence about $A$, each factor has a name [\[23\]](#ref-hutchinson2024data471):
>
> - ${{\Pr\mathopen{}\left(A \mid B\right)\mathclose{}}}$ is the [posterior probability](#def-posterior-probability) of $A$.
> - ${{\Pr\mathopen{}\left(B \mid A\right)\mathclose{}}}$ is called the likelihood of the evidence $B$ given $A$.
> - $\Pr(A)$ is the [prior probability](#def-prior-probability) of $A$.
> - $\Pr(B)$ is the [probability](#def-probability) of the evidence.
>
> [Equation 42](#eq-bayes) also shows how the [posterior](#def-posterior-probability) changes when one factor changes and the others stay fixed. A larger [prior](#def-prior-probability) or a larger likelihood raises the posterior, and a larger probability of the evidence reduces it.

> **NOTE:**
>
> **Exercise 4 (A test that is right 99% of the time)** A screening test for a disease is positive for $99\%$ of people who have it and negative for $99\%$ of people who do not. One person in a thousand has the disease.
>
> A randomly screened person tests positive. What is the [probability](#def-probability) that they have the disease? Guess first, then compute it with [Equation 42](#eq-bayes).

> **NOTE:**
>
> *Solution 4*.
>
> Let $S$ be the [event](#def-event) that the person has the disease, and let ${+}$ be the event that the test is positive. The three given numbers are:
>
> $${{\Pr\mathopen{}\left({+} \mid S\right)\mathclose{}}} = 0.99, \qquad {{\Pr\mathopen{}\left({+} \mid\neg S\right)\mathclose{}}} = 0.01, \qquad \Pr(S) = 0.001 \tag{43}$$
>
> [Equation 42](#eq-bayes) needs the [probability](#def-probability) $\Pr({+})$ of a positive test. [Theorem 10](#thm-total-prob-conditional) gives it, with one part for the people who have the disease and one for the people who do not:
>
> $$\begin{aligned}
> &\Pr({+})
> \\&= {{\Pr\mathopen{}\left({+} \mid S\right)\mathclose{}}} \cdot\Pr(S)
> && \text{(law of total probability)} \\
> &\quad + {{\Pr\mathopen{}\left({+} \mid\neg S\right)\mathclose{}}} \cdot\Pr(\neg S) \\
> &= 0.99 \cdot 0.001 + 0.01 \cdot 0.999
> && \text{(substitute the given numbers)} \\
> &= 0.00099 + 0.00999
> && \text{(multiply)} \\
> &= 0.01098
> && \text{(add)}
> \end{aligned}
> \tag{44}$$
>
> The [conditional probability](#def-conditional-prob) of the disease given a positive test is then:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(S \mid{+}\right)\mathclose{}}}
> &= \frac{{{\Pr\mathopen{}\left({+} \mid S\right)\mathclose{}}} \cdot\Pr(S)}{\Pr({+})}
> && \text{(Bayes' theorem)} \\
> &= \frac{0.00099}{0.01098}
> && \text{(substitute)} \\
> &\approx 0.0902
> && \text{(divide)}
> \end{aligned}
> \tag{45}$$
>
> About **9%**, not the 99% most people guess.
>
> The reason is the **base rate** [\[24\]](#ref-wikipedia_base_rate_fallacy). Out of $100{,}000$ people screened, about $100$ have the disease and $99$ of them test positive, while $99{,}900$ do not have it and about $999$ of them test positive anyway. The false positives outnumber the true positives ten to one, because there are a thousand times more people available to produce them.
>
> The base rate is fundamental to evaluating screening tests and binary classifiers, and it illustrates why raw accuracy can be misleading on rare events.

Show code

``` js
brPost = (prev) => brSens * prev / (brSens * prev + (1 - brSpec) * (1 - prev))
// The same people as counts, out of 100,000 screened.
brN = 100000
brSick = brN * brPrev
brTP = brSick * brSens
brFP = (brN - brSick) * (1 - brSpec)
```

> **NOTE:**
>
> Show code
>
> ``` js
> viewof brSens = Inputs.range([0.5, 1], {value: 0.99, step: 0.001, label: "P(+ | S), sensitivity"})
> viewof brSpec = Inputs.range([0.5, 1], {value: 0.99, step: 0.001, label: "P(\u2212 | not S), specificity"})
> viewof brPrev = Inputs.range([0.0001, 0.5], {value: 0.001, transform: Math.log, format: d3.format(".4~f"), label: "P(S), prevalence"})
> ```
>
> Show code
>
> ``` js
> {
>   const n = (v) => Math.round(v).toLocaleString("en-US");
>   return md`Out of ${n(brN)} people screened, ${n(brSick)} have the disease and ${n(brTP)} of them test positive;
> of the ${n(brN - brSick)} who do not, ${n(brFP)} test positive anyway.
> So of the ${n(brTP + brFP)} positives, ${n(brTP)} are sick:
> P(S | +) = **${(100 * brPost(brPrev)).toFixed(1)}%**.`;
> }
> ```
>
> Show code
>
> ``` js
> Plot.plot({
>   ariaLabel: 'Of 100,000 people screened, ' +
>     'the ones who test positive, ' +
>     'as one bar split into the sick, ' +
>     'in orange, ' +
>     'and the healthy, ' +
>     'in blue.',
>   width: 380, height: 120, marginLeft: 10, marginRight: 20,
>   x: {label: "people who test positive, out of 100,000 screened"},
>   color: {domain: ["sick", "not sick"], range: ["#ff7f0e", "#1f77b4"], legend: true},
>   marks: [
>     Plot.barX([{who: "sick", n: brTP}, {who: "not sick", n: brFP}],
>               {x: "n", fill: "who", insetTop: 10, insetBottom: 10}),
>     Plot.ruleX([0])
>   ]
> })
> ```
>
> Show code
>
> ``` js
> Plot.plot({
>   ariaLabel: 'The chance of disease after a positive test, ' +
>     'plotted against the prevalence on a log scale, ' +
>     'for the chosen sensitivity and specificity, ' +
>     'with the chosen prevalence marked.',
>   width: 380, height: 230, grid: true,
>   x: {type: "log", domain: [0.0001, 0.5], label: "P(S), prevalence (log scale)",
>       ticks: [0.0001, 0.001, 0.01, 0.1, 0.5], tickFormat: d3.format(".2~%")},
>   y: {domain: [0, 1], label: "P(S | +)"},
>   marks: [
>     Plot.line(d3.range(-4, Math.log10(0.5) + 0.001, 0.02).map((e) => 10 ** e),
>               {x: (p) => p, y: brPost, stroke: "#555"}),
>     Plot.dot([brPrev], {x: (p) => p, y: brPost, r: 5, fill: "#ff7f0e"})
>   ]
> })
> ```
>
> Figure 7: The chance of disease after a positive test, as counts out of 100,000 people screened and as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the prevalence.

> **TIP:**
>
> Hutchinson’s [Probability Refresher](https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/#probability_refresher) (27 min) covers conditional distributions, the law of total probability, the chain rule of probability, and Bayes’ rule [\[25\]](#ref-hutchinson_wwu_ml_videos). The login for the video site is posted [on Canvas](https://wwu.instructure.com/courses/1906010/modules#module_3922392).

> **TIP:**
>
> The University of Washington’s [CSE 312](https://courses.cs.washington.edu/courses/cse312/20su/) materials and videos by Alex Tsun teach [probability](#def-probability) and statistics for computing, and cover counting, [conditional probability](#def-conditional-prob) and Bayes’ rule from a [computer science](https://morrison-lab.github.io/mcs/index.html#def-computer-science) viewpoint.

> **NOTE:**
>
> 5MinuteAI’s five-minute videos follow the same course [\[26\]](#ref-fiveminuteai_probstat): [introduction to discrete probability](https://www.youtube.com/watch?v=LfdTIvLfdtA) and [conditional probability](https://www.youtube.com/watch?v=c-yB3q7zYlU).

> **TIP:**
>
> Lange’s textbook [\[27\]](#ref-lange2024applied) reviews [probability](#def-probability) and [expectation](expectation.llms.md#def-expectation) in Section 1.2 and [conditional probability](#def-conditional-prob) in Section 1.3.

# 4 Further reading

> **TIP:**
>
> Evans and Rosenthal’s free textbook [\[28\]](#ref-evans2010probability) covers [probability](#def-probability) models, [conditional probability](#def-conditional-prob) and independence in Chapter 1.

> **TIP:**
>
> Deisenroth et al. [\[29\]](#ref-deisenroth2020mml) covers the [probability](#def-probability) that machine learning uses in Chapter 6, from the [sample space](#def-sample-space) and [Bayes’ theorem](#thm-bayes) to the [Gaussian distribution](random-variables.llms.md#def-normal). Its authors keep [a free PDF](https://mml-book.github.io/book/mml-book.pdf) online.

> **TIP:**
>
> Silver [\[30\]](#ref-silver2012signal), a book for a general audience, uses [Bayes’ theorem](#thm-bayes) to update forecasts in many fields as new [evidence](#sol-bayes) arrives.

> **TIP:**
>
> Peter Hammond’s lecture notes for a mathematics course for economics graduate students (<https://web.stanford.edu/~hammond/pjhLects.html>) include two parts on [probability](#def-probability): [Part A](https://web.stanford.edu/~hammond/Probab20A.pdf) and [Part B](https://web.stanford.edu/~hammond/Probab20B.pdf).

> **TIP:**
>
> - [MATH 341, Probability and Statistical Inference](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164353) covers [probability](#def-probability) for [discrete](random-variables.llms.md#def-discrete-rv) and [continuous](random-variables.llms.md#def-continuous-rv) [distributions](random-variables.llms.md#def-distribution), then [confidence intervals](https://morrison-lab.github.io/sds/inference.html#def-confidence-interval) and [hypothesis testing](https://morrison-lab.github.io/sds/inference.html#sec-hypothesis-tests).
> - [EECE 346, Probability and Statistics for Electrical and Computer Engineering](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=166947) covers [probability](#def-probability) models, [conditional probability](#def-conditional-prob), [Bayes’ theorem](#thm-bayes), and [random variables](random-variables.llms.md#def-random-variable), with applications in electrical and computer engineering.

# Definitions on this page

- [Definition 1 (Instruction)](#def-instruction)
- [Definition 2 (Step)](#def-step)
- [Definition 3 (Procedure)](#def-procedure)
- [Definition 4 (Outcome)](#def-experiment-outcome)
- [Definition 5 (Random experiment)](#def-random-experiment)
- [Definition 6 (Sample space)](#def-sample-space)
- [Definition 7 (Event)](#def-event)
- [Definition 8 (Occurrence of an event)](#def-occurs)
- [Definition 9 (Complement of an event)](#def-complement)
- [Definition 10 (Mutually exclusive events (disjoint, pairwise disjoint, mutually disjoint))](#def-mutually-exclusive)
- [Definition 11 (Partition of an event)](#def-partition)
- [Definition 12 (Probability measure (probability function))](#def-probability)
- [Definition 13 (Choosing at random)](#def-random-choice)
- [Definition 14 (Odds)](#def-odds)
- [Definition 15 (Log-odds (also called the logit))](#def-log-odds)
- [Definition 16 (Conditional probability)](#def-conditional-prob)
- [Definition 17 (Prior probability)](#def-prior-probability)
- [Definition 18 (Posterior probability)](#def-posterior-probability)

# References

\[1\]

Wiktionary contributors, “Outcome — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/outcome>

\[2\]

Wikipedia contributors, “Experiment (probability theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Experiment_(probability_theory)>

\[3\]

Wikipedia contributors, “Sample space — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Sample_space>

\[4\]

Wiktionary contributors, “Sample space — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/sample_space>

\[5\]

Wikipedia contributors, “Event (probability theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Event_(probability_theory)>

\[6\]

Wiktionary contributors, “Event — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/event>

\[7\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[8\]

Wiktionary contributors, “Pairwise disjoint — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/pairwise_disjoint>

\[9\]

Wikipedia contributors, “Probability space — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_space>

\[10\]

Wikipedia contributors, “Probability axioms — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_axioms>

\[11\]

Wikipedia contributors, “Conjunction fallacy — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Conjunction_fallacy>

\[12\]

Wikipedia contributors, “Odds — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Odds>

\[13\]

Wikipedia contributors, “Logit — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Logit>

\[14\]

Wiktionary contributors, “Conditional probability — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/conditional_probability>

\[15\]

Wikipedia contributors, “Conditional probability — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_probability>

\[16\]

K. Ross, “An introduction to probability and simulation.” Bookdown, 2022. Available: <https://bookdown.org/kevin_davisross/probsim-book/>

\[17\]

Wikipedia contributors, “Law of total probability — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_total_probability>

\[18\]

Wikipedia contributors, “Bayes’ theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Bayes%27_theorem>

\[19\]

Wiktionary contributors, “Prior probability — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/prior_probability>

\[20\]

Wikipedia contributors, “Prior probability — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Prior_probability>

\[21\]

Wiktionary contributors, “Posterior probability — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/posterior_probability>

\[22\]

Wikipedia contributors, “Posterior probability — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Posterior_probability>

\[23\]

B. Hutchinson, “DATA 471/571: Machine learning.” Western Washington University, 2024.

\[24\]

Wikipedia contributors, “Base rate fallacy — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Base_rate_fallacy>

\[25\]

B. Hutchinson, “DATA 471/571 (machine learning) and CSCI 481/581 (deep learning) video lectures.” Western Washington University. Accessed: Sep. 28, 2026. \[Online\]. Available: <https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/>

\[26\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

\[27\]

K. Lange, *Applied probability*, 3rd ed. in Springer texts in statistics. Springer, 2024. doi: [10.1007/978-1-0716-4172-9](https://doi.org/10.1007/978-1-0716-4172-9).

\[28\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

\[29\]

M. P. Deisenroth, A. A. Faisal, and C. S. Ong, *Mathematics for machine learning*. Cambridge University Press, 2020. doi: [10.1017/9781108679930](https://doi.org/10.1017/9781108679930).

\[30\]

N. Silver, *The signal and the noise: Why so many predictions fail—but some don’t*. Penguin Press, 2012. Available: <https://www.penguinrandomhouse.com/books/305826/the-signal-and-the-noise-by-nate-silver/>

Back to top
