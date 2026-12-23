# Etale: the plan

This is the plan's core, and the one file every session reads. The rest of the plan is split
by topic, so a session reads another file only when its work touches it. Section numbers are
the same in every file, so a reference such as 3.9 or 5.7 item 25 finds its place:

| Sections | File | What they hold |
|---|---|---|
| 1, 2 and 10 | PLAN.md | what Etale is for, where things stand and what comes next, the repo and how work is done |
| 3 and 4 | LANGUAGE.md | version 1, and the frozen core it is checked by |
| 5.1 to 5.6 | ENGINE.md | the build: the chain, the engine, the phases, this workspace and the test engine |
| 5.7 | RULES.md | the rules: language.etale, part by part |
| 6 | tests/README.md | what each example must do, and what the rules give on the corpus |
| 7, 8 and 9 | OPEN.md | open questions, later work, and what was tried and retired |

The plan replaces every earlier plan, decisions doc and handoff (16 October to 25 November
2026). Where an older doc says something else, the plan holds.

## 1. What Etale is for

- A secure computing environment that starts from a seed small enough to check by hand, with
  nothing above it that cannot be read.
- A typed language for geometric logic that a person who reads English, but does not
  program, can read: types read from text, facts, rules, and claims with their proofs.
- A way to reason about what a system can and can't be, and to trace that reasoning. Change
  over time is just a type or a ledger.
- One language all the way down, built from a checked core: Etale's own definition is
  written in Etale, run by an engine small enough to read in full, as one file, language.etale,
  that builds up from the core rules, which check all of it, themselves included
  (section 4).

The project's aims, and where each one stands:

| Aim | Where it stands |
|---|---|
| A readable typed language for geometric sequents over character sequences | version 1's forms are decided (section 3) |
| Proofs | claims with written steps, induction and citations, or tried on every value, checked by the engine (section 3.8) |
| Verify quickly | the engine (sections 4 and 5); no speed target yet |
| Visual graphs | after the GUI (section 8) |
| Compile | not decided (section 8) |

## 2. Where things stand

- Decided: the forms of version 1 (the eight files in examples/ and language_new.etale), the
  five decisions of 25 November (characters, input and output, checks, self-reference,
  induction), how a claim's steps follow and how induction is written (1 and 2 December), how
  texts are read and the seams between their parts (3 December), that no part has a bare range
  (11 December), one scheme for every line (14 and 15 December), cases as named types and the
  base of four signs that every form is short for (21 December), which facts have an opposite
  (22 December), that everything is made from the characters, numbers by counting up from their digits
  and Alphabetical order too, that a type's name starts with a capital letter and a part's with a small
  one, that a type says what every value of it has, and never what is impossible, and that what holds is
  proved and not tested (23 December, LANGUAGE.md 3.3, 3.4, 4.1 and 4.6 to 4.8),
  and the route: a small engine written by hand in assembly on the stage0-posix seed. The language is in
  LANGUAGE.md, the route in ENGINE.md.
- Built: the corpus (phase 0, done 25 November): the examples, and in tests/ every text and
  mistake of section 6 with the test list. The test engine (phase 1, done 26 November, 5.6):
  it reads the examples in the forms of 15 December, and runs rules written in the core's
  part of Etale.
- Under way: Etale's own rules, language.etale (phase 2, from 26 November, 5.7). They read
  every line of the examples as its form, in the one scheme for every line (from
  16 December), and check the layout and limits, names, paths and calls, what each value
  holds, case tables, claims and their proofs, and texts: a text is read as its type, its
  values are worked out and checked, an accepted text is printed, and a file is refused
  where the parts of a text cannot be told apart. A refusal shows the values that break its
  rule. On the eight examples and every text of section 6, it gives section 6's verdicts.
- Not yet true (chosen 15 December): the mistakes in tests/ that copy the examples and the
  verdict lines of tests/test_list.txt are still in the forms before the one scheme, so the
  corpus fails until they catch up; and language.etale's own lines are still in those forms,
  and so is the test engine's reader of rule files. The person chose to move the examples,
  docs and tests first, and language.etale's own lines after them.
- Chosen 16 December: language.etale is replaced by a new file, language_new.etale, written
  beside it and moved into its place once it gives section 6's verdicts. It builds up from
  characters with nothing built in but three escapes, and it reads and checks itself as it does
  every other file: that each name is defined once, on a line above, that a line stands only where
  it means something, and that every value has a source. Until an engine can run it, the Python in
  checks/ does.
- Not yet true (17 and 21 December): the examples, language_new.etale and LANGUAGE.md have no
  blank lines inside a type, at most 10 items in one, and named types in place of case tables.
  language.etale still asks for paragraphs and case tables, so on the test engine it refuses
  every example until language_new.etale takes its place. RULES.md describes language.etale,
  and the tests that copy the older examples to make another mistake still have case tables.
- Not yet true (found 4 December): the core is not checked. language.etale is held only to
  the layout limits and to what the test engine can read; it uses forms the core's part
  has not been given, 14 types have four starred fields, and some checks have no test that
  makes them fire (7.9). Phase 2 is not done until this is fixed (5.4).
- Retired: the Gleam host (to 16 November), and the JavaScript engine with every file in the
  old forms, route B, kernel.etale and wasm.etale (to 19 November). Both are in the history
  (section 10), and OPEN.md lists what was tried and retired (section 9).

The order of work (the person, 17 December, to stop moving the goalposts). Stages are done
in order. A stage is done when its test passes, and is then frozen: changing it means
saying so, naming the stage, and listing what later work it undoes. An idea for a later
stage goes into OPEN.md, not into the work at hand.

- [x] 1. The core: what is given, the base's four signs, and what each means (LANGUAGE.md 4.1). Done
  21 December, and again 23 December, when the person had everything built from the characters, with a
  text as a list of them. That undid how the rules on names said "the same piece", and gave three
  number rules of claims a condition (3.8). Since that day numbers are built from digits (4.7) and
  Alphabetical order from the characters (4.8), which undid nothing. Its meaning in Etale itself waits
  for phase 4 of the engine, whose proof needs it (Claude's choice, to change at review).
- [x] 2. Geometric: the table of what every form is short for, and of the facts that have an
  opposite (LANGUAGE.md 4.3). Done 22 December: every row is geometric, and the person read the
  table and said it is fine. No form enters, and no fact is turned round, without its row. Square
  brackets after `is` and joined lists came in on 23 December (3.3), and undid nothing. That all made in
  the base is geometric is proved (4.6); that a form is short for what its row says is still read
  (OPEN.md 7.18).
- [x] 3. The forms: version 1's forms are the table's rows, and the eight examples use only
  them. Done 22 December: every line of the examples and of language_new.etale maps to a row.
  What no file uses left version 1: True and False, and on 23 December `impossible:`, for a type's own
  `where:` line with the opposite fact. That undid its row in the table, and nothing else.
- [x] 4. Reading: language_new.etale reads every form, and each example in exactly one way (done
  17 December, ahead of stages 1 to 3, and again on 21 December, when the person made cases named
  types). Characters, escapes and layout are frozen unless a row of stage 2 needs them changed.
  Named types undid the checks on case tables in language.etale, and their tests. Since 23 December a
  name's first letter counts (3.4), in place of two rules on names. What stages 1, 3 and 5 changed in it
  since undoes nothing: what should read still does.
- [ ] 5. Checks: five things to prove of every file that Etale accepts (the person, 23 December: proofs
  and not tests). Done when each has its proof in LANGUAGE.md 4.6, and language_new.etale has every
  rule that the proofs use:
  1. every line means something, and every value comes from the text (names and lines: done, but for a
     call that has to find exactly one value);
  2. every value that a line works out is there, and there is only one (what a sign, a list word and square
     brackets work on: done, 23 December; next, that what a call gives fits what the stars ask for, as a
     Transaction's `previous.balance_after` has to be 0 or more, and that a call to named types finds just one);
  3. every fact holds or its opposite does, and both are plain facts (done);
  4. a text reads in at most one way, and what is printed reads back the same (texts);
  5. a claim that is accepted holds (proved; the Python in checks/ asks it of any file, and the rules in
     language_new.etale come after the ones on values, as the person chose on 23 December; they list and
     count each step's reasons, OPEN.md 7.15, and take about 500 lines).
- [ ] 6. The swap: language_new.etale takes language.etale's place, the tests catch up, and
  the full corpus gives section 6's verdicts.
- [ ] 7. The engine: phases 3 to 7 of ENGINE.md, from the seed to the proof.

What stages 5 and 6 must cover, carried over from language.etale's catch-up:

- Catch up the tests with the examples' forms (LANGUAGE.md 3.3). Each mistake in tests/ that
  copies an example is kept as the example and a change file with the lines it changes
  (decided 16 December, tests/README.md), which the test engine makes into the changed file
  in memory, so a change of form touches the eight examples and not every copy; the others
  are rewritten by a throwaway script that is not committed, and the verdict lines that shift
  are set again. A mistake for a part with a bare range is added (its check is in), and a
  text for a range whose two ends show different places. Then the full corpus passes again.
- language.etale's own lines move to the new forms, once its fields named with reserved
  words have other names (OPEN.md 7.12), by a throwaway script, with the test engine's
  reader of rule files: its 3,584 `given` lines become `where:` lines, its 12 `wrap_at` lines
  `%` calculations, and 515 of its 520 case and `impossible:` lines take their facts onto one
  line, about 650 lines fewer; the other 5 are split, and the limits part's indentation
  limit becomes 2.
- Once these two are done (asked 15 December): how a person takes in a file at a scale above
  a type, such as language.etale's 216 parts, which exist only in RULES.md's table, since
  Etale has no headings.
- The core's forms, settled 4 December (section 4): language.etale keeps to version 1's
  forms and limits but for the two differences on purpose. Change the 322 calls that give a
  quoted text or a number to name it as a constant first.
- The core rules: the first part of language.etale, checking the whole file against the core's part,
  themselves included. Their layout check is the core's rows of the same list of which head may sit
  under which. Then the rest of the file is changed until the core rules accept it: State_Table_Entry
  and the other types with four starred fields are split so no call gives more than three inputs.
- Readable names (asked 8 December): rename language.etale's names, part by part, to say in
  full what they mean, now that a name may have any number of words and a line 100
  characters. The limits and the abbreviations are done (Max_ in place of Most_, and Gcd,
  Lcm, Rep, Pos, Arg, Alpha, calc and ok spelled out), and so are the first short names:
  State_Table_Entry and Last_State_Table_Entry (were Way and Last), Term_Complete (Done),
  Atom_In_Occurrence (Spot), Kind_Held (Held), Climbed_Value (Climb), Furthest_Read
  (Reach), Item_Read (Item_Got), and Statement_Search with its result and steps (Look,
  Answer and the Look_ types). Next: Pair, Joint, Trial, Term_Ask, the Gap_ walk types,
  Is_Half and No_Half, Own_Fit, Viewed and Any_View, and the reading states named only by
  a word, such as Value, Call, Fact and Member.
- The text checks of 3.9 not yet made: a type with exactly the same texts as another, and a
  printed text that does not read back in exactly one way.
- Values: the value checks of 3.9; a worked-out value rounded to its places, and
  arithmetic on values with places (LANGUAGE.md 4.7 counts such a value in its last place; what it has
  only in words is in OPEN.md 7.13);
  `.sum`, `.min`, `.max`, `.first` and `.last` on lists read from a text; and `in` a range named
  by a constant, such as `month in Months`, taken as arithmetic.
- Reading misreads a `digits` of 1,000 or more, and caps every number at 1,000 digits
  without saying so (found 15 December, OPEN.md 7.12); a `text_length:` needs the same fix
  when reading moves to it.

## 10. The repo, and how work is done

The repo holds:

- README.md: what is here.
- PLAN.md: this file, the plan's core: what Etale is for, where things stand, what comes
  next, and how work is done.
- LANGUAGE.md: version 1 (section 3) and the frozen core (section 4).
- ENGINE.md: the build (5.1 to 5.6): the chain, the engine, the rules' part in it, the
  phases, what this workspace can do, and the test engine.
- OPEN.md: open questions (section 7), later work (section 8), and what was tried and
  retired (section 9).
- examples/: the eight example files, version 1's definition with language_new.etale.
  language.etale reads every line of them as its form and checks their names (5.7).
- programs/: useful programs in version 1's forms (22 December). They define nothing: a form that
  one needs has to come in through an example first.
- tests/: section 6's texts, a file for each of its mistakes, and test_list.txt with every
  verdict (phase 0), and below them the mistakes written for the rules' own checks
  (phase 2). A mistake that copies an example is a change file: the lines it changes
  (tests/README.md). tests/README.md says what each example must do (section 6) and what
  the rules give on the corpus. The test engine runs the list.
- language_new.etale: the file that replaces language.etale (16 December), built up from
  characters.
- language.etale: Etale's rules (phase 2), one file that builds up in order from the limits,
  its first part.
- RULES.md: language.etale part by part (5.7).
- test_engine/: the test engine (phase 1, 5.6), small_scheme.sld, and in tests/ its own
  tests and test list. Nothing rests on its verdicts; it is deleted after phase 6.
- checks/: Python that nothing rests on (22 December), deleted once an engine runs
  language_new.etale. etale-checks.py runs its checks, and etale-overnight.py has a local model
  try for a night to get wrong files past them (OPEN.md 7.17).
- LICENSE.

All work is on main, from 25 November; the old branches kernel and minimal are fully inside
it. Each phase adds its own files: tests/ beside the examples (phase 0), the test engine
(phase 1, deleted after phase 6), language.etale (phase 2), the pinned seed sources and build
script (phase 3), the semantics and spec (phase 4), the engine's assembly (phase 5), and its
proof (phase 6). Few folders, each named for what it
holds.

Older work is in this branch's history:

- bacec75: the Gleam host, as on 16 November.
- ca81f1e: the JavaScript engine and every file in the old forms, as on 25 November.

How work is done:

- Commits are authored as Ian Ward (28372885+ianjward@users.noreply.github.com), with no
  Claude author, no signing key, and no Co-Authored-By or Claude-Session lines. Set
  user.name and user.email in the clone's git config, so the committer is Ian Ward too, also
  after a rebase, which otherwise records the session's own name.
- Before writing any Etale, read examples/. Never invent a form: when the forms cannot say
  something, say so and ask. Anything in the examples that looks wrong goes to the person as a
  question, not a change.
- Once the engine runs, try a form on real input before asking about it.
- From the first working check on, a doc shows an Etale example only if the engine accepts it.
- What holds is established by a proof (the person, 23 December). A new rule names the step of a proof
  in LANGUAGE.md 4.6 that needs it. A mistake that gets through shows a gap in a proof; a mistake that
  is refused, or a run that finds nothing, shows nothing and is not written down as a reason.
- Docs are in plain words, in the style of the examples: no symbols such as turnstiles or
  Greek letters, no codes for decisions (say what was decided), and whole-word names in code.
- Read this file first, then only the file the work touches (the table at the top):
  LANGUAGE.md for a form or a check, ENGINE.md for the engine or the build, RULES.md
  for a part of language.etale, tests/README.md for a test, OPEN.md for an open question or
  later work.
- A decision goes into the file for its topic, in the same commit as the work it belongs to.
  Each topic has one home: no dated docs, and no copies inside the repo (chosen 4 December,
  when the plan had grown to nearly 2,000 lines and was split by topic).
- Write what is true now, not how it came to be, since git log holds the history: no
  changelog paragraphs, no running lists of what was added when, and no old timings. When a
  description grows past what someone working on it needs, shorten it.
- Keep this file under about 250 lines (Claude's choice, to change at review), since every
  session reads it: what is done leaves the list of what comes next, and its details go into
  the file for its topic.
- Tests: the test engine refuses every example in the new forms, so no session builds it or
  runs the old tests until language_new.etale takes language.etale's place (agreed
  21 December). Until then, run `python3 -I checks/etale-checks.py .`, about two and
  a half minutes. A rule and its mistakes there change in one commit.
- The claude.ai project holds a copy of this file and of the examples, uploaded from the
  repo's files whenever they change, never retyped, and the last session's handoff,
  claude/etale-handoff.md, which only points into the repo and is replaced by the next one.
  The repo is the master copy. The project's 92 older docs (16 October to 25 November) were
  deleted on 25 November; what was still in force is in the plan.
- Each chat ends by saying whether it needs to be kept: anything decided only in the chat goes
  into the repo first.
