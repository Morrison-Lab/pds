# GitHub Copilot Instructions

This file provides custom instructions for GitHub Copilot when working in this repository.

## General Guidelines

Follow the guidance in the [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/).

The source files for the lab manual are available at <https://github.com/UCD-SERG/lab-manual> if easier to read.

For workflow fixes, do not restrict the publish workflow render target to HTML only.
Keep publish rendering all configured formats and fix underlying failures instead.

## Path-Scoped Rules

Path-scoped rules live in [`.github/instructions/`](instructions/) and attach
automatically (via each file's `applyTo:` glob) when you edit matching files:

- [`quarto-content.instructions.md`](instructions/quarto-content.instructions.md) --- `.qmd` / `.Rmd` content
- [`r-and-config.instructions.md`](instructions/r-and-config.instructions.md) --- `.R`, `.yml`, `.yaml`

## Style Guidelines

### Lists

When describing lists of three or more items, use a bullet list instead of a comma-separated list. Use your stylistic judgment to determine when this rule applies.

**Examples:**

**Don't** use comma-separated lists for three or more items:
```
The template includes GitHub Actions workflows for publishing, link checking, and spell checking.
```

**Do** use bullet lists instead:
```
The template includes GitHub Actions workflows for:

- Publishing
- Link checking
- Spell checking
```

Always put a blank line before the start of a bullet-point list in markdown (`.md`) files and variants (especially Quarto `.qmd` files).

**When to use your judgment:**

- Short, simple items in a sentence may remain comma-separated if it maintains readability
- Complex items or items with descriptions should always use bullet lists
- Use bullet lists when the items are important and deserve emphasis
- Technical lists (commands, file names, features) typically benefit from bullet format

### Definitions and results

Define one term per `#def-` div (Ezra, 2026-10-12; psw's [Writing for teaching](https://morrison-lab.github.io/psw/chapters/teaching.html)).

- A second new bolded term gets its own `#def-` div with its own id, titled with the term, placed right after the first, or before it when the first uses it; the later div links to the earlier one.
- Aliases of a term ("also called") stay in the same div, in bold and in the div title.
- Cite a source that uses an alias on the bold alias itself,
  as in `**training error** [@hastie2009esl, sec. 7.2]`;
  never write "the book uses that name",
  because the citation already says so (Ezra, 2026-10-15).
- Commentary goes in a separate remark div, and examples in `#exm-` divs after the definition they illustrate.
- A theorem, lemma, corollary or proposition states one result.

## Derivations: exercise, solution, theorem, proof

The canonical rule is psw's [Writing for teaching](https://morrison-lab.github.io/psw/chapters/teaching.html) (Ezra, 2026-10-29).
Review a derivation against it, not against the forward-reference rule.

- Pose every calculation, derivation or proof as an exercise (`#exr-`), and put the worked steps in its solution (`#sol-`) right after it.
  The exercise comes before the theorem that records the result.
  An exercise that asks for a result the next theorem div states is not a forward reference:
  asking the question before stating the answer is the intended order.
- Restate every result that a solution first derives in its own theorem-type div (`#thm-`, `#lem-`, `#cor-` or `#prp-`) after the exercise and its solution.
  The solution shows the working, and the theorem div states the result by itself, so a reader can find and cite it.
- A restated theorem passes review when:
  - **The proof stands alone.**
    It derives the result step by step, or cites earlier results,
    and does not only point back at the solution that first derived it.
    It may also cite the exercise.
  - **The statement uses only defined symbols.**
    Every symbol is defined in the statement itself or in an earlier div.
  - **The first use of each term is linked** to the div that defines it.
  - **Each source line holds one clause.**
- A later argument cites the result div, never the solution.

## Information theory: pds or itds

pds defines what one distribution, or two distributions on the same values, have:

- surprisal, entropy, and cross-entropy
- the Kullback--Leibler, Jensen--Shannon, Rényi, and Bregman divergences
- the total variation and Wasserstein distances

[itds](https://github.com/Morrison-Lab/itds) builds on pds and holds every other information-theory term and result, such as:

- mutual information and conditional entropy
- the general f-divergence, the chi-squared divergence, and the Hellinger distance
- codes, channels, and bounds

Before you add such a term, look for its id in both sites' `anchor-index.json`
([pds](https://morrison-lab.github.io/pds/anchor-index.json), [itds](https://morrison-lab.github.io/itds/anchor-index.json)),
and link the definition that exists.
When both sites hold the id, link the pds one.
The exception is text that needs what itds adds:
its `def-bregman-divergence` uses subgradients, for functions that have no derivative at some points.
Its `def-surprisal` is only an empty anchor that keeps old links working (itds#186).

## Useful resources go in every repo that covers their topic

A course, book or video that covers a topic pds teaches goes in the Further reading section of the matching page,
even when lds already lists it in a directory (Ezra, 2026-10-15).
Link the resource, and adapt it with attribution only where its license allows adapting.
See [`track-useful-resources`](https://github.com/Morrison-Lab/ai-config/blob/main/shared/workflow/track-useful-resources.md).

## Code Chunks

### Code Folding

HTML output folds code by default: `_quarto-website.yml` sets `code-fold: true` (with `code-tools: true`, so readers can show all code at once), as rme does. This allows readers to focus on the narrative and results while still having the option to view the code if they want to. Set `#| code-fold: false` on a chunk when readers should see its code without clicking.

**When to keep the default (folded):**

- Visualization code where the plot/figure is the main point
- Data preparation or cleaning code that produces a summary table
- Long or complex code that would distract from the narrative
- Code that generates output (plots, tables, results) that readers need to see

**When to set `#| code-fold: false`:**

- Tutorial code where readers need to learn the syntax
- Short, simple examples that are part of the explanation
- Code that is the main focus of the section
- When the console output is part of the main content (unformatted tables, model summaries, etc.)

**Example:**

````markdown
```{{r}}
#| code-fold: false

x <- c(1, 2, 3)
mean(x)
```
````

## Quality Assurance

### Testing Renders

Before requesting review or marking work as complete:

- **Test your changes locally** by running `quarto render` (or rendering only the touched page with `quarto render <file>.qmd --to html` while iterating).
- **Check the rendered output** in `_site/` to verify:
  - All content displays correctly
  - No broken links or missing images
  - Formatting is as expected
- **Review the PR preview** at the preview URL to confirm everything works in the deployed version.
- **Fix any rendering issues** before requesting review.

This ensures reviewers see working, polished output rather than discovering basic rendering problems.

### Check for Late-Arriving Comments

Before declaring an agent session complete, re-read the issue/PR thread for
comments that were posted *after* the request you started on. A follow-up or
correction can land while you're working, and ending the session without it
means the next reviewer has to re-ask.

- Re-check the timeline (and, on a PR, the inline review-thread comments) for
  newer messages directed at you.
- Address any in chronological order, then look again, until none remain.
- If comments keep arriving, stop after roughly five passes (mirroring the
  cap in `claude.yml`), say so in your closing reply, and don't loop
  indefinitely.
