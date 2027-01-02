# Pianola

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="art/pianola-dark.svg">
    <img src="art/pianola-light.svg" width="400" alt="Ink drawing of a pianola">
  </picture>
</p>

> "… to demonstrate a theorem, it is neither necessary nor even advantageous to know what it means. The geometer might be replaced by the *logic piano* imagined by Stanley Jevons; or, if you choose, a machine might be imagined where the assumptions were put in at one end, while the theorems came out at the other, like the legendary Chicago machine where the pigs go in alive and come out transformed into hams and sausages. No more than these machines need the mathematician know what he does.
>
> […] And then the logical correctness of the reasonings leading from the assumptions to the theorems is not the only thing which should occupy us. The rules of perfect logic, are they the whole of mathematics? As well say the whole art of playing chess reduces to the rules of the moves of the pieces. Among all the constructs which can be built up of the materials furnished by logic, choice must be made; the true geometer makes this choice judiciously because he is guided by a sure instinct, or by some vague consciousness of I know not what more profound and more hidden geometry, which alone gives value to the edifice constructed."
>
> — Henri Poincaré, *Science and Method*, Book II, ch. III (trans. G. B. Halsted)

LLMs can now prove open problems, but they should not write papers. The papers they generate are slop: they imitate the form of a human paper, with explanations and "ideas" that explain nothing. There may be a correct argument inside, but it is hard to see what exactly is claimed, what it rests on, and who checked it, and how.

What an LLM should write down is the proof, and only the proof. Pianola is a language for that: it records the arguments, what each of them rests on, and who checked them. Like the logic piano, it is concerned only with whether the conclusions follow from the assumptions. To understand a proof conceptually, and to explain it in human terms, is a separate task, and the real purpose of a paper.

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

A proof is published as a package: a folder with the proof in this language, a record of how it was verified, and an account of how it was found. To read a package, give it to your LLM and ask. For example, to read [the package with the proof above](https://github.com/adeel/pianola/tree/main/example), paste this into Claude Code or Codex:

```text
Clone https://github.com/adeel/pianola and read the package in the folder example.
Why is a finite integral domain a field? Where is finiteness used, and what fails without it?
```

For a research proof, try [absolute purity for the motivic sphere](https://github.com/adeel/absolute-purity-resolution):

```text
Clone https://github.com/adeel/absolute-purity-resolution and read the package in the folder purity.
What is proved here, and what are the main steps?
```

**In the browser** (claude.ai or ChatGPT):

1. Download the zip file of [the example](https://github.com/adeel/pianola/archive/refs/heads/main.zip) or [absolute purity](https://github.com/adeel/absolute-purity-resolution/archive/refs/heads/main.zip).
2. Attach the zip file to a new chat, and paste:

   ```text
   Unpack this and read the package in the folder example.
   Why is a finite integral domain a field?
   ```

   For absolute purity, the folder is `purity`.

## Why not prose?

- **Prose hides gaps.** "It is well known" or "similarly" can stand where a step is missing. Here every step has a name and a reason.
- **Hypotheses are explicit.** Each one is listed, and the checker reports any that the proof does not use. Whoever applies a theorem answers each of its hypotheses.
- **Objects are definite.** A claim about a particular map points to the definition of that map, and not to a description.
- **Citations are exact.** A cited result comes with its number, its page and a verbatim quotation. How it is used here is a separate statement, with a proof that leads from one to the other.
- **Packages build on each other.** One package uses the theorems of another, at a fixed version, without copying them or proving them again.

## Why not Lean?

A proof in Pianola is like pseudocode for the proof that a human would write.

- **A human can still read it.** The formulas are made of ordinary mathematical words, and the small facts are sentences.
- **The proof keeps its shape.** Lean often forces a proof to be restructured for the machine, until a human no longer recognizes it. Here it stays as a human would write it.
- **Nothing has to be formalized first.** Ordinary notions, such as a scheme or a closed immersion, are used without a definition. A proof may cite any result in the literature, whether or not it exists in Lean. Theorems proved in Lean can be cited too.

The price is that no computer certifies the proof. The steps are judged by LLMs, as follows.

## Verification

The checkers here check form, not mathematics: that every name is defined, that every hypothesis is answered, that no proof is circular.

The mathematics is checked by LLMs, before a package is published, in three separate steps:

1. each quotation against its source;
2. each statement of a cited result in our words against its quotation;
3. each proof.

The last two are done by a model from another developer than the one that wrote the package.

The file `REPORT.md` of a published package is the referee's report. Like the report for a journal, it has fixed parts: conventions, quotations, translations, proofs, the history of earlier rounds with the mistakes that were found, and a verdict on every theorem.

## Provenance

The author of a package also provides `METHODS.md`, an account for humans of how the proof was made, so that credit goes where it is due. As in a scientific journal, it has fixed parts:

- **Who did what:** who found, wrote and checked the proof, which models among them, and what the human did.
- **How the proof was found,** by date.
- **Earlier work:** what the proof builds on, with theorem numbers.

## Writing a package

You need an agent that can read files and run programs, such as Claude Code or Codex.

1. **Find the proof first,** in any form you like: a draft, notes, a conversation. Keep a record of who did what and when, and of where each outside result comes from.
2. **Have it written as a package,** in a fresh session. Put the proof in a folder, with the sources it cites, and paste this:

   ```text
   Clone https://github.com/adeel/pianola and read LANGUAGE.md, STYLE.md and package/PACKAGE.md.
   Write a package from the proof in the folder PROOF. Read each cited result in its source.
   If a step is missing or a hypothesis is not clear, tell me, and do not hide it.
   Run package/check until it reports no errors.
   ```

3. **Have it verified** by a model from another developer, which sees the package and not your conversation. It writes `REPORT.md`, as described in `package/PACKAGE.md`. Correct what it finds, and have it verify again what was changed.
4. **Provide `METHODS.md`.** Your agent can draft it from your record; you know whether it is true.
5. **Publish it** as version 1.0.0 in a public repository, once nothing is left unchecked.

## How Pianola was made

Adeel Khan had the idea, set the requirements and made the design decisions. He decided that the grammar should take the shape of [Clojure](https://clojure.org)-style syntax. Claude built the grammar to that specification, and wrote the documents and the checkers.

## Files and checkers

- [LANGUAGE.md](LANGUAGE.md): the grammar, version 0.11. [STYLE.md](STYLE.md): how to write well.
- [package/PACKAGE.md](package/PACKAGE.md): how files make a package, and what must be verified before it is published.
- [example/](example): the small package that the theorem above comes from.

The checkers need Python 3.8 or later.

    ./check example/finite-domains/*.math    # files of the language
    ./package/check example                  # a whole package

They can also look up the numbers of cited theorems in PDFs that you have; run `./check` without arguments to see how.

Licence: MIT for the checkers, CC BY 4.0 for the rest; see [LICENSE](LICENSE).
