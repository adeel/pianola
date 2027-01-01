# Style

Advice for the agent that writes. What is allowed is in `LANGUAGE.md` and `package/PACKAGE.md`; nothing here changes that. The checkers report a few of these points as warnings.

## Who writes it, and when

- First the proof, then the package. Whoever looks for a proof works in any form, and leaves notes that give the hypotheses and say where each outside result comes from.
- A package is written by an agent of its own, once a result is worth keeping.
- Quotations and translations are written for the results that the final proofs use, and for no others.

## What goes in

- What is new, and the statements it cites. Do not rebuild the literature.
- Ask of every line: does it change what an LLM that reads it would do? If not, leave it out.
- The reader is another LLM, and a strong mathematician. Write the steps that carry the argument; a small general fact is a sentence after `:by`, not a theorem.
- A step is where a strong mathematician would pause: an idea, a choice, a construction, a use of a hypothesis that one could miss. Elementary set theory and arithmetic, and the scaffold of an induction, are not steps.
- Objects that several steps share are fixed once, by `:given`.
- A sentence that hides an idea is a missing step. A part of a proof that has its own assumptions, such as the local case, is a theorem of its own.
- Take the generality in which the proof works.
- No status, motivation, explanation or history in the `.math` files, and no prose joining one form to the next.
- Say what a thing is, never what it is not: "locally noetherian", not "not assumed noetherian".
- Failed routes stay in the notes of the project.
- Nothing is written only to satisfy the checker.

## Names

- A step is named for what it establishes, in one to three words: `cancellation`, `finite-cohomology`. Not `a`, `b`, `step1`. A single letter only if the step defines the object with that letter.
- A theorem is named for its content, a cited one too: `b-function`, not `ginzburg-4-2-2`.
- Names are in lower case with hyphens; a symbol keeps its usual letter.
- One word for one notion, spelled in one way. Prefer the word that a mathematician would use, and do not coin one.

## Given and defined

- Each text draws its own line between what is given and what is defined. An ordinary notion with one meaning is a keyword, and nothing more is said about it.
- A convention is for a word that can really be misread. A list of definitions that every reader knows adds nothing.
- If a claim says something about one particular map, define that map, or take it from a quotation with a number. Two sources may use the same name for different maps.

## Hypotheses and counterexamples

- Look at each condition: is it used, and is there a counterexample without it? Most mistakes so far were found here.
- A new notion that others will use says how it behaves under composition, base change, products and localization, or that this is open.

## Citations

- Read the result on the page of the source, as an image if it has formulas; text layers garble them. Read the standing assumptions of its section.
- Ask whether the source says as much as the proof needs. If it says less, repair the proof, or mark the gap.
- Do not change a word of the source in the quotation. Every difference from our statement, in hypotheses, conventions, signs or twists, is a step of the translation.
- If a source refers to another for a definition, open that one.
- Quote the statement only.
- A DOI or an arXiv number is better than a web address. With only a web address, quote more rather than less: the quote may outlive the source.

## Checking

Three things can be checked separately, by different readers: the quotations against the sources; the translations against the quotations; the other proofs against the translations, for which no library is needed. A check by the author, or by a reader who was told that the proof is right, is recorded as what it is.

## Prose: README.md and METHODS.md

- The reader was not there. No "this session", "our notes", "the brief", "now", "before"; give the date or the name.
- Every sentence has an actor and a verb: "Claude finds a gap", not "a gap-finding pass was carried out".
- One fact in a sentence, one topic in a paragraph. No chains of semicolons or parentheses.
- Names of theorems and files only where the reader would look them up.
- Full names of people, at first mention.
- Say nothing about the document itself, its scope or its care.
- Last test: an agent that sees only this file says what it did not understand.
