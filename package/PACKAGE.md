# The package

This document says how files in the language of `LANGUAGE.md` are put together so that others can use them.

    package.math                       name, version, language, dependencies
    finite-domains/main.math           the results
    finite-domains/<topic>.math        what the results use; never requires main
    finite-domains/conventions.math    the meaning of words, if any needs it
    finite-domains/sources.math        sources and quotations, and nothing else
    finite-domains/translations.math   the cited results and constructions, in our words
    README.md                          for a public package
    REPORT.md                          for a public package
    METHODS.md                         for a public package

Also LICENSE, for a public package. Nothing else lies in the folder: working notes, such as the writer's report, are kept beside it.

## package.math

    (defpackage someone/finite-domains "1.0.0"
      :language [pianola "0.11" "https://github.com/adeel/pianola/blob/v0.11/LANGUAGE.md"]
      :source "github.com/someone/finite-domains"
      :dependencies [[someone/finite-sets "1.2.0" "github.com/someone/finite-sets"]])

`:language` gives the version and the address of its grammar, at a tag that does not move, so that whoever is given only the package can read it. Older packages give the version alone.

There is no central repository, and no program fetches the dependencies: each one is listed with its address.

## Files

- The namespace of a file is its path: `finite-domains/maps.math` begins `(ns finite-domains.maps …)`.
- `source` and `quote` stand only in `sources.math`, which only `translations.math` requires, usually `:as src`.
- A package contains no local path.
- Before publication a step may have a `:gap`. A public package has none.

## Using another package

A paper is quoted and translated. A package is a dependency: it stands in `package.math` with its exact version, and a file requires it like one of its own.

    (:require [finite-sets.main :as sets])

- Its theorems are used as they stand: name, conditions, claim. Nothing is copied or proved again. Its conventions are read in its own files; where they differ from ours, the proof says so.
- Files are named without the owner. So a package cannot depend on both `alice/sets` and `bob/sets`.
- Only what is used directly is listed. What a dependency itself depends on matters for trust, not for use.
- `package/check FOLDER DEPENDENCY …` checks the package, and the uses against copies of the dependencies.

## Publication

A package is published only when all of it has been verified, for exactly the version that is published:

- each quotation against its source, in the version that the source names; for a formal theorem also that its proof uses no `sorry` and no axioms beyond the usual three of Lean, and how this was established;
- each translation against its quotations;
- each proof, from the package alone;
- the words and conventions;
- each theorem number in `METHODS.md`, and what is said about it, against its source.

The translations and the proofs are verified by a model from another developer than the one that wrote them. Verification is done by LLMs; reading by a human does not count towards it. `REPORT.md` records it. The `.math` files and `package.math` say nothing about it. A published package depends only on published packages.

From version `1.0.0` on, `package/check` also requires that `README.md`, `LICENSE`, `REPORT.md` and `METHODS.md` are there with their parts, that `REPORT.md` is about this version and finds every item correct, and that no step has a `:gap`. It cannot tell whether the report is true.

## Versions

- `0.x.y` before publication; the first published version is `1.0.0`. The rules below hold from then on.
- A published version never changes.
- A published name keeps its statement. A changed statement gets a new name, also if it only became more general.
- `1.0.1`: the same statements; better proofs, quotations, documents. `1.1.0`: new names. `2.0.0`: a name is gone.
- If a published statement was false, it is removed, and the History in `REPORT.md` says so: the name, the last version that had it, why, and what replaces it.
- `package/check` prints a fingerprint of the `.math` files, by which one sees that two copies are the same.

## README.md

At most ten lines. It begins by saying what kind of thing this is: a proof written and verified by LLMs, in a language made for that, to be read by asking an LLM, with a prompt to paste that says to clone the repository. Then: the main result in a sentence; what METHODS.md and REPORT.md hold; the language, its version and where to find it; how to report an error; the licence.

## REPORT.md

The report of the referee, as for a journal. The referee is one or more LLMs in fresh sessions. It begins with these lines:

    Version: 1.0.0
    By: the model and its developer, and what it checked
    On: 2027-01-01
    Read: the package, and the sources in the versions named there

Then come six parts, with these headings and in this order:

- `## Conventions`: is there a word that can be read in two ways, so that a claim changes? Is every particular map or object defined, or quoted by number? `check --words` lists the words.
- `## Quotations`: does each agree with its source, word for word, with the right number and page? Is a standing assumption missing?
- `## Translations`: does each follow from its quotations, with every condition, convention, sign and twist?
- `## Proofs`: does each step follow from the premises it names, and from nothing else?
- `## History`: the earlier rounds and versions: what was found, and what was changed. Mistakes stay on record.
- `## Table`: one row for each definition, property, theorem and counterexample.

      | name | file | verdict | reason |
      |---|---|---|---|
      | `finite-domain-field` | main.math | correct | |

The verdict is `correct`, `correct after the change`, `gap` or `wrong`. After a change the item is judged again, and only what is `correct` is published. Under the other headings the referee writes only what is wrong, unclear or not verified, with the file and the step, and says what was checked against a source and what was judged from its own knowledge.

Give the referee this part of this document as its instructions, and not the opinion of the author.

## METHODS.md

For humans: how the proof was made. The author of the package, human or not, provides it. At most a page before the bibliography. It begins with a few sentences: the theorem, who found, wrote and checked it, and what the human did. Then come three parts, with these headings and in this order:

- `## Who did what`: a table;
- `## How the proof was found`: by date, beginning with the proof itself and not with the package;
- `## Earlier work`: an annotated bibliography, with full references, then theorem numbers and what they say.

Other parts may stand between them, such as what is new compared with an earlier proof. What stands under a heading has no fixed form.

It is the only file with history and credit. It is not a changelog: it describes the published version, and never what changed between versions.
