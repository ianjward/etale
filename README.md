# Etale

Etale is an experimental typed language for geometric logic, written to be read by someone
who reads English but does not program. It is to be checked by a small engine written by hand
in assembly, built from a seed small enough to check by hand.

The test engine runs (phase 1), and Etale's own rules, language.etale, are under way (phase 2). Start
with PLAN.md: what Etale is for, where things stand, what comes next, and how work is done.
It says which file holds the rest of the plan.

- PLAN.md: the plan's core.
- LANGUAGE.md: version 1 of the language, and the frozen core it is checked by.
- ENGINE.md: the build in phases, and the test engine.
- OPEN.md: open questions, later work, and what was tried and retired.
- examples/: the eight example files that, with language_new.etale, define version 1.
- programs/: useful programs in version 1's forms. They define nothing, so any of them can change
  or go without a change to the language.
- tests/: the texts each example must accept or refuse, a copy of an example for each mistake
  it must refuse, and test_list.txt with every verdict; tests/README.md says what each
  example must do.
- language_new.etale: Etale's definition of itself, built up from characters, which takes
  language.etale's place once all its checks are in.
- language.etale: Etale's rules, its definition of itself in Etale in one file that builds
  up in order, run by the engine; RULES.md describes it part by part.
- test_engine/: the test engine, in a small part of Scheme, and its own tests. It is a test
  bench that only finds bugs: nothing rests on its verdicts, and it is deleted once the engine
  in assembly is proved to do what the core's spec says.
- checks/: Python that runs language_new.etale's checks until an engine can, and a script that has
  a local model look for wrong files that get past them. Nothing rests on either.
- LICENSE

To run the test engine, build Chibi-Scheme
(`git clone https://github.com/ashinn/chibi-scheme`, then `make` and `make install`), and
from the top of this repo:

```
chibi-scheme -h 1G -I test_engine -x small_scheme test_engine/engine.scm test test_engine/tests/test_list.txt
chibi-scheme -h 1G -I test_engine -x small_scheme test_engine/engine.scm tree examples/dates.etale
chibi-scheme -h 1G -I test_engine -x small_scheme test_engine/engine.scm check examples/dates.etale
chibi-scheme -h 1G -I test_engine -x small_scheme test_engine/engine.scm test tests/test_list.txt
```

ENGINE.md 5.6 lists the commands and what the engine does.

Earlier work is in the history of this branch:

- bacec75: the Gleam host, as on 16 November 2026.
- ca81f1e: the JavaScript engine and every file in the old forms, including route B,
  kernel.etale and wasm.etale, as on 25 November 2026.
