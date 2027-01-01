# The language, version 0.11

Mathematics written by LLMs for LLMs, as code. This document says what a well-formed text is and what it means. `STYLE.md` says how to write well. How files are put together so that others can use them is a separate matter, in `package/PACKAGE.md`.

`check FILE …` reports a breach of this document as an error, and a point to look at as a warning. It cannot tell whether the mathematics is right.

The syntax is that of Clojure data: lists `()`, vectors `[]`, maps `{}`, keywords, strings. Unlike in Clojure, a backslash in a string stands for itself, and only `\"` is special. `;` begins a comment.

    (ns finite-domains.main
      "finite integral domains are fields"
      (:require [finite-domains.maps :as maps]))

    (thm finite-domain-field
      :where [R :commutative-ring]
      :needs [(:finite? R) (:domain? R)]
      :claim (:field? R)
      :proof
      [[cancellation (:injective? (times a))
        :let [times (fn [a R] (fn [x R] (* a x)))]
        :where [a R] :needs [(not (= a 0))]
        :by (:domain? R) "an additive map with zero kernel is injective"]
       [surjective (= (:image (times a)) R)
        :where [a R] :needs [(not (= a 0))]
        :by (maps/injective-surjective {S R, f (times a)})]
       [inverse (exists [b R] (= (* a b) 1))
        :where [a R] :needs [(not (= a 0))]
        :by surjective]
       [:claim :by inverse (:domain? R)]])

## Names and words

- A bare name is defined, cited or bound, and this comes before its first use.
- A keyword stands for itself. It is an ordinary word of mathematics, such as `:commutative-ring` or `:finite?`, or a field, such as `:claim`. Words are not declared.
- A property ends in `?`, whether it is an ordinary word, `(:injective? f)`, or defined, `(pure? i E)`.
- A particular map or object is defined, or comes with the quotation that defines it. It is never only described by words.
- A word that two competent readers could take in different ways, so that a claim changes, gets a line:

      (conventions
        {:regular? "locally noetherian, with regular local rings"})

  A convention holds for all files that are read together.

## Expressions

- `(:word x y)`, or `(f x)` for a definition or a bound function.
- If the order of the inputs could be misread, each has a role: `(:factorization f {:first a :then b})`, `(:localization C {:at q})`.
- `(fn [x S] …)` is a function; `(for-all [x S y T] …)` and `(exists [x S] …)` bind names in the same way.
- Also native: `and or not => iff = < <= + - *`, and the numerals `0 1 2 …`. Everything else is a word: `(:power p {:exponent n})`, `(:divides? p n)`, `:ℕ`.
- An expression contains no sentence.

Bindings are vectors `[name sort name sort …]`, read in order, so that a sort can use the names before it: `[X :scheme Z :scheme i (:morphism Z X)]`. The element of a set or a ring `R` has sort `R`.

## Forms

| form | declares |
|---|---|
| `(ns name "…" (:require …))` | the file. `[other.file :as short]` makes its names available as `short/name`, `[other.file :refer [name …]]` without a prefix |
| `(conventions {:word "…"})` | the meaning of words |
| `(def name [inputs] :where […] :needs […] :type … :return …)` | an object or construction |
| `(property name? [inputs] :where […] :needs […] :means …)` | a condition |
| `(thm name :where […] :needs […] :claim … :proof […])` | a true statement |
| `(counterexample name :to thm :without [condition …] :where […] :needs […] :claim … :proof […])` | a case showing that a theorem needs a condition |
| `(open name :where […] :needs […] :ask …)` | a question |
| `(source …)`, `(quote …)` | a source, and a passage from it, see below |

- `:where` binds the inputs. `:needs` lists the conditions on them, without names. Every condition is used in the proof.
- Sorts are not checked when a theorem is applied. What has to be answered stands in `:needs`: that `i` is a morphism is a sort, that it is a closed immersion is a condition.
- A choice, such as a square root of a line bundle, is an input.
- The inputs of a definition are names, and `:where` gives their sorts:

      (def conjugation [G]
        :where [G :group]
        :type (:action G G)
        :return (fn [g G x G] (* g x (:inverse g))))

- Everything stated is true. A counterexample is a true statement too, and can be applied like a theorem. `:without` lists the conditions that fail in it, all at once; its claim says that the other conditions hold and the conclusion does not.
- A definition may return a sentence, if `:by` names a quotation that defines the object.

## Proofs

A proof is a vector of steps `[name claim … :by premise …]`. The last one is `[:claim :by premise …]`.

Before `:by` a step may have

- `:let [name expression …]`, abbreviations, and `:choose [name sort …]`, names for objects of which the step proves that they exist; its claim is what they satisfy, and needs no `exists`. Both hold for the rest of the proof. An abbreviation that depends on something is a function.
- `:where [name sort …]` and `:needs [condition …]`. They hold in this step only: its claim is proved for all such names, under these conditions. For several steps use `:given`, see below.

A premise is

- the name of an earlier step;
- a condition in force, written out: one from `:needs`, or the claim of an earlier step whose own `:where` and `:needs` are in force too;
- a theorem applied to inputs, see below;
- a sentence: a small general fact that the reader can prove at once, never a result that needs a source. It states the fact and names no lemma or theorem: not "by the Yoneda lemma", but what the lemma says. It is in words, or in letters that are not bound here. A fact about the objects of the proof is a step;
- in a translation, the name of a quotation.

`[:given [name sort …] :needs [condition …]]` stands between the steps, and fixes objects for those that follow, like "let `a` be given" in a proof in prose; `:needs` may be absent. What these steps prove holds for all such objects. The last step stands outside: it does not use the given names and conditions, nor what was named after them, and cites the steps.

    [[:given [x S y S] :needs [(= (f x) (f y))]]
     [equal (= x y) :by (= (f x) (f y)) "…"]
     [:claim :by equal]]

An induction on `n` is a step for `0`, a step with `:where [k :ℕ]` that has the claim for `k` in its `:needs` and proves it for `(+ k 1)`, and then a step by these two and the sentence "induction on the natural numbers". If the claim is long, it is a `property`.

A definition is not a premise: a step may unfold it without saying so.

A step that is not proved has `:gap "what is missing"`, after `:by` or in place of it.

## Applying a theorem

    (regular-immersion {X X, Z Z, i i})

    (points-detect {X Z, E (defect i (:unit X))}
      {(:noetherian? X) [(:noetherian? X) "a closed subscheme of a noetherian scheme is noetherian"]
       (for-all [x (:point X)] (:zero? (:pullback (:point-inclusion x) E))) fibres})

- The first map gives each input of the theorem, by its name there, an expression of ours. It is `{}` if the theorem has none.
- The inputs are put into the conditions of the theorem. A condition that is then in force, word for word, needs no answer.
- Every other condition is a key of the second map, written as in the theorem. Its value is a premise, or a vector of premises.
- Two conditions are the same if they are the same expression. Only this is done before they are compared: a top-level `and` is split into its parts, and `((fn [x S] e) a)` becomes `e` with `a` for `x`.
- Where a proof uses a defined object, it also states or proves the conditions of the definition.

## Results from the literature

A result is quoted in one place and stated in another. The quotation is in the words of the source, and nothing in it is ours:

    (source Ginzburg
      :author "V. Ginzburg" :title "Lectures on D-modules" :year 1998
      :url "https://people.math.harvard.edu/~gaitsgde/grad_2009/Ginzburg.pdf"
      :sha256 "e76278dc6011568fe7781009ccda79363808b9c294a53f4f06147e7996fcdfa9")

    (quote b-function [Ginzburg "Lem. 4.2.2"]
      :page 93
      :setting "the standing assumptions of the section, in the words of the source"
      :text "the statement, in the words of the source")

The translation is a theorem in our words and conventions. Its proof goes from the quotation to the claim, one step for each term or hypothesis that differs:

    (thm parameters-regular
      :where [R :ring n :ℕ f (:sequence n R)]
      :needs [(:regular-local-ring? R) (:part-of-regular-system-of-parameters? f R)]
      :claim (:regular-sequence? f R)
      :proof
      [[:claim :by src/regular-sequence (:regular-local-ring? R) (:part-of-regular-system-of-parameters? f R)
                  "an initial segment of a regular sequence is regular"]])

Translations stand in a file named `translations`. Only they, and the definitions beside them, cite quotations; all other proofs apply the translations.

- The locator has a number: `Thm.`, `Prop.`, `Lem.`, `Cor.`, `Def.`, `Rem.`, `Ex.` or `Constr.` with its number, a numbered section, or a `Tag`.
- A `quote` has a `:page` and a `:text`. `:page` is the printed page, or `"pdf 9"` if none is printed; a `Tag` needs none. `:setting` is there if the statement relies on something said outside it. `:text` is verbatim, with `[…]` for an omission; a diagram is described in brackets.
- A formally proved theorem is quoted by its full name at a fixed commit:

      (source Res :author "Anonymous" :title "Resolution of singularities, Lean 4" :year 2026
        :repository "github.com/CBirkbeck/resolutionOfSingularities"
        :commit "35194a3ea0eb25d45fab281b61c0c5dab68ecfb7")
      (quote log-resolution [Res "Lean Desingularization.strictLogResolutionTheorem"]
        :page "Desingularization/…/ResolutionInt.lean:22" …)

  `:page` is the file and line. `:text` is the formal statement, and `:setting` the definitions that it uses, unless they are those of the standard library.
- A `source` has an `:author`, a `:title`, and a way for anyone to find it: `:doi`, `:arxiv` with its version, `:zbl`, or `:url`; for a formal proof, `:repository` and `:commit`. If it is not public, `:not-public` gives the date of the version. Also `:year`, and `:in` for the journal or book.
- Numbers and pages differ between versions. If both the arXiv version and the published one are given, `:read` says which of them the quotations follow.
- Any source can disappear, and so can any archive. So `:setting` and `:text` suffice without the source: together they hold the full statement, with the definitions and assumptions that a reader could not know.
- A source that has only a `:url`, or is not public, also has the `:sha256` of the file that was read. By it one recognizes the same file, wherever a copy is found. `:archived` may give the address of one. The Stacks project needs neither, since its tags are permanent.
