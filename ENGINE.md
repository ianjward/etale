# Etale: the build

Sections 5.1 to 5.6 of the plan: the chain from the seed, the engine, the rules' part in
it, the phases, what this workspace can do, and the test engine. The rules themselves,
language.etale, are described in RULES.md (5.7). PLAN.md is the plan's core and says which
file holds each section.

## 5. The build

The route was chosen on 25 November ("start outlining this build"), in place of the route
through a C compiler and GNU Mes. The parts and phases below are Claude's outline; the person
has not reviewed them in detail.

### 5.1 The chain

Each step is a small program that builds the next, every one from readable source except the
first.

1. The seed: 357 bytes of machine code, small enough to check by hand. It turns hexadecimal
   text, each byte as two digits, into a program. A copy written out with notes lets anyone
   rebuild it and compare.
2. Four small tools, each written in the language of the one before: hexadecimal with simple
   labels; full labels, which also puts each finished program together; joining files; and
   the assembler, which turns instruction names such as add and jump into machine code.
3. The engine: written by hand in assembly, built by the assembler and the label tool.
4. Etale's rules: Etale's definition of itself, in Etale, run by the engine.
5. The file to check, and any texts to read as its types.

Underneath, an operating system loads and runs each program: Linux at first, later a tiny
operating system built from the same seed.

What must be right: the seed, the operating system, the four tools' source, the engine's
source, the semantics and spec (phase 4), and the core rules, which check all of
language.etale, themselves included (section 4). The engine is proved to do what the core's
spec says (phase 6), and the rest of language.etale is checked by the core rules. The test
engine only finds bugs early; nothing rests on it (chosen 17 December).

Two things are still taken on reading. The semantics and spec are what the proof is measured
against, so if one says the wrong thing, the proof proves the wrong thing; they are kept
small so a person can read them in full. And the proof is checked by the engine it is about,
so a bug that also lets a wrong proof through would not be caught by it.
Everything else is a tool whose output the engine checks: fmt, a faster runner, the display, the graph view, an English
rendering, the AI pane, and Claude.

Why not hexadecimal alone: with no labels, every jump is counted by hand, and one inserted
instruction shifts them all. The four tools cost little and give names.

Fixed: 32-bit x86 first, since the seed and the tiny operating system are written for it;
and whole numbers of any size, as lists of digits in base 10000, so a 32-bit machine holds
every step.

Names, for looking things up: the seed and the four tools come from stage0-posix, where the
seed is hex0, the tools are hex1, hex2, catm and M0, and their assembly is M1. The tiny
operating system is builder-hex0, from live-bootstrap.

### 5.2 The engine

Eight parts, each small and tested on its own. Memory, loading and running follow Zig's
bootstrap ideas without its parts (no WebAssembly, no committed binary, no C compiler). A
guess at its size, to be measured: a few hundred to about a thousand lines of assembly. It
stays small enough to read in full.

1. Memory: one flat block, set aside at load. Space is handed out by moving one pointer
   forward and is never freed: the engine checks once and exits. A list pair is two 32-bit
   numbers, each a place in the block, so nothing can point outside it. A full block stops
   the check with exit value 3.
2. Loading: the four calls to the operating system (3.10), each behind one routine. Nothing
   else calls the operating system, so leaving Linux changes only these four. Input is read
   through a small buffer.
3. The reader: lines to lists. Indentation becomes nesting; words, numbers and quoted texts
   become atoms; and each line becomes its head and its entries (5.3), as a Lisp reader
   makes a list. Refused at their line: a tab, a line two steps deeper than the one above,
   `#`, a carriage return, any character outside 3.5, outside a quoted text any character no
   form uses, two blank lines together, a blank line inside an item (one followed by a line
   two or more steps in), a bracket inside a bracket, a bracket not closed on its line or
   closed by the other kind, a second colon outside brackets, a colon with no head before it
   or after a comma, and an entry with nothing in it. A command prints the tree as bracketed
   lists, each line as its head and then each entry in round brackets, so the reader can be
   checked by eye: `(where (each not_divisible_by 100))`.
4. The file as facts: the tree becomes the built-in types of 5.3, its lines, words and
   paragraphs with their counts, and a text to read becomes its characters.
5. The rule loop: a rule is a definition read from its parts to the whole (LANGUAGE.md 4.1).
   For each rule, find every match of its parts among the facts, fill in the names, and add the
   whole, until nothing new appears. A match of a check is a refusal where the fact on its `claim:`
   line has its opposite (LANGUAGE.md 4.3).
6. Or, and there is: where one of several things follows, the facts split into branches, one
   for each. Where it follows that there is a value, a new element is made. Both count against
   the step budget (3.10): a check that runs out stops with exit value 3, never a wrong
   verdict.
7. Numbers: comparing, adding, multiplying, the remainder and `divisible_by`, on whole
   numbers of any size. language_new.etale says what each of these is, from digits (LANGUAGE.md
   4.7). The engine works them out at once, since running that would be far too slow, and phase 6
   proves that both give the same.
8. Verdicts: accepted, with the result's printed text on standard output; or every refusal
   on the error output (3.9); then the exit value (3.10).

### 5.3 The rules

Etale's definition, language.etale, written in the core's part of Etale (section 4), run by the engine. Each part rewrites forms
into the core and checks them. Each form's rewrite should be short enough to check by reading.

1. Forms: every block and line is a form of version 1, in the paragraph order and within the
   limits (3.4), with the checks on how code is written (3.9).
2. Names: every name is given once, and defined above where it is used; a path has one dot; a
   call gives every starred field, by name.
3. Named types for cases (21 December, in place of case tables, which language.etale still
   has): a claim tried on values, such as the one that every stop has a kind (3.8), is tried by
   parts of each input's range, not every value: each input is split at the numbers the facts
   name and by the divisors they test, so a leap year needs 400 parts, not 10,000 years. A
   refusal names a value that breaks it ("delay_minutes 2" has no kind). A call to a choice of
   named types finds exactly one value (3.9).
4. Claims: each numbered step follows (3.8), and so does the claim from its steps; with
   induction, citations and the number rules (3.8).
5. Texts: a text reads as its type in exactly one way; printing a value as a text, such as
   Date's `european`; and the text checks of 3.9.
6. Values: the value checks of 3.9.

Alphabetical (3.6) is written here too.

Finding that a text has exactly one reading, splitting ranges into parts for claims tried on
values, and the number checks of 3.9 all start as rules (chosen 25 November). The engine's
atoms stay as section 4 has them: a value's field, a character at a place, and the number
facts. A check moves into the engine only if phase 2 measures it as too slow, and then as a
general routine over facts the rules produce, so the engine still never learns a form. Reading
is the check most likely to move.

Every file is checked by the whole of language.etale, always. A file never names its own
rules, so nothing can opt out of a check, and the file's checksum is recorded with the engine's
(chosen 25 November).

What the rules see (chosen 25 November): the engine hands over the file being checked,
and any text being read, as built-in types, the way Letter and Digit are built in. Each
limit of 3.4 comes with its count as a field, so every limit is one impossible block. A field
that does not apply, such as the line above the first line, is absent, and a rule that names
it matches nothing there. The field names, and how a line splits into words, are Claude's
defaults, to change at review (word_count, under_count, Word's length, Quoted_Character and
Input_Text were added on 26 November for phase 2, answering 7.4):

- Line, one for each line that is not blank: number (in the file, blank lines counted), depth
  (steps of indentation), holder (the line it sits under), above (the line before it), length
  (characters, indentation included), place (among the lines directly under its holder),
  word_count (its words), under_count (the lines directly under it, 0 for none),
  choice_count (choices joined by `|` on it), type_place (for a line that starts a type, its
  place among the file's types), paragraph (the one it is in), head_first and head_last (the
  first and last words of its head, absent for a line with no head), entry_count (its
  entries).
- Line_Entry, one for each entry of a line: line, place (on its line), first and last (its
  first and last words), next (the entry after it).
- Word, one for each word of a line: line, place (on its line), next (the word after it), kind
  ("name", "number", "quoted" or "mark"), text (for a quoted text, what is between the
  quotes), length (the characters of its text), name_word_count (for a name, its words
  between underscores).
- Paragraph, one for each run of lines with no blank line in it: holder (the line of the type
  it is in, absent at the top of the file), place (among its holder's paragraphs, or the
  file's), before (the paragraph before it), first_line, last_line, item_count (at the top of
  a file, its definitions).
- Quoted_Character, one for each character of a quoted word, between its quotes: word, place,
  value, code, next. A rule needs these to read a quoted text such as `" > "` from an input
  text, since no form took a text apart until `is` took square brackets (LANGUAGE.md 3.3).
- Input_Text, one for the text being read: type (the name of the type it is read as), printed_as
  (the name of the text it is printed with: "text" unless the command line names another,
  such as "european"), length (its characters). The last character is the one whose place is
  the length.
- Input_Character, one for each character of a text being read: place, value (the character
  as a quoted text, or Newline), code (its code number), next (the character after it).

A rule may also give a starred part the type `Number` (any whole number) or `Text` (any
text). Only a starred part can have them, since they have no end; they let a value such as a
representative of a range, or a quoted word's text, be handed to a call. They are names of
language.etale only, like Line and Word, and no version 1 file sees them (chosen by Claude on
26 November, to change at review).

A line splits into words at spaces. A quoted text is one word, spaces and all. Each of `:`,
`(`, `)`, `[`, `]`, `,`, `|`, `*`, `%` and a run of dots (`.`, `..`, `...`) is a word of its own
even with no space around it, except a single point between two digits, which stays in its
number; a minus right before a digit belongs to the number. So `[stops].count` is the words
`[`, `stops`, `]`, `.` and `count`, and `previous.result` is `previous`, `.` and `result`.

A line's head is its words before its colon outside brackets, and its entries are its words
after that colon, split at the commas outside brackets. A line with no such colon has no
head, and its entries are all its words. Every line has this one shape (LANGUAGE.md 3.3), as
every Lisp form is a list, so the split teaches the engine no form; the cost is that the
shape is fixed in the engine (chosen 15 December). Brackets never go inside brackets, so the
reader needs to know only whether it is inside one. Only a file being checked is split: rule
files are read without it, since the engine's own reader of rule files does not use it, and
splitting language.etale's 15,000 lines as well grew the engine's memory from 1 to 2 or 3
gigabytes.

### 5.4 Phases

| Phase | What | Done when |
|---|---|---|
| 0 | Corpus | the examples are in files, with a test list of section 6's texts and verdicts, and one file for each mistake listed there. Done 25 November: examples/ and tests/ |
| 1 | Test engine | a short engine in the small Scheme below, on Chibi-Scheme, runs the frozen core (engine parts 3 to 8). It is a test bench, not part of the chain: nothing is trusted because it gives a verdict, and it is deleted after phase 6. Done 26 November: test_engine/ (5.6) |
| 2 | Etale as rules | the core rules accept all of language.etale, themselves included; every check has a test that makes it fire; and language.etale's rules rewrite every example into the core and give section 6's verdicts on the test engine. This is the milestone: Etale defined in Etale, from a checked core |
| 3 | Seed tools | in an empty system holding only the seed and the four tools' pinned sources, the seed builds the four tools, and a test program in assembly copies a file to its output and exits with a value |
| 4 | Semantics and spec | two Etale files, accepted by the core rules and each small enough to read in full: what each of the base's four signs means (LANGUAGE.md 4.1), and what each instruction of the part of 32-bit x86 the engine uses does. Chosen 17 December, in place of trusting the engine because a second engine agrees with it |
| 5 | The engine in assembly | built part by part, translated by hand from the test engine; each part gives the test engine's output on its tests |
| 6 | Proof | a proof, in Etale, that the engine's assembly does what the spec says under the machine's semantics, accepted by the engine running the core rules. Before the proof is written, both engines are run on every example, to find bugs cheaply. The proofs of LANGUAGE.md 4.6, in words until then, are written in Etale and accepted with it. Once the proof is accepted, the engine's checksum is recorded with the versions, and the test engine is deleted. Etale now runs from the seed |
| 7 | No Linux | the same in a virtual machine, with the tiny operating system in place of Linux |

The test engine stays only until the proof of phase 6 is accepted, then it is deleted, so
the repo ends with no language but Etale and the engine's assembly (chosen 25 November). It
runs on Chibi-Scheme, since Guile cannot be had here (5.5). It uses only this part of Scheme,
so that it reads as plain code and translates to assembly part by part: `define`, `lambda`, `if`, `cond`, `let`, `let*`, `letrec`, named
`let`, `and`, `or`, `not`, `quote`, `begin`; `cons`, `car`, `cdr`, `list`, `append`,
`reverse`, `length`, `map`, `for-each`, `assoc`, `member`, `equal?`, `null?`; `char=?`,
`char->integer`, `string->list`, `list->string`, `string-append`, `string=?`,
`string->symbol`, `symbol->string`; whole numbers below 100,000,000, so every step fits in
the 32 bits the assembly engine holds (`+`, `-`, `*`,
`quotient`, `remainder`, `=`, `<`, `<=`, `>`, `>=`); `read-char`, `peek-char`, `eof-object?`,
`open-input-file`, `display`, `newline`, `exit`, `command-line`, and `current-error-port`
(added 26 November, so refusals go to the error output as 3.10 says). Not `set!`, macros,
`call/cc`, exceptions, records, hash tables, vectors, floating point or modules. Its names are
whole words.

Claude's suggestions, not chosen:

- Before the test engine's rule loop is written, draft the two hardest parts of the rules, names and
  reading, to try the rules' forms on real lines before the engine depends on them.
- Reach the milestone with the first five parts of the rules, then add the values part before phase 5.
  The value checks are the largest part of version 1 and need the rest working first.

### 5.5 What this workspace can do (checked 25 November)

- 32-bit x86 programs run here: one built with nasm and ld wrote its text and exited with 42.
- Installed: gcc, GNU as and ld, nasm, gdb, objdump, make and git. Not installed: any Scheme,
  and QEMU. Chibi-Scheme builds from its source in a few minutes (make, then make install into
  a folder of the workspace). A new session does not keep the build, and none needs it until
  language_new.etale takes language.etale's place (PLAN.md, section 10). Phase 1 used
  Chibi-Scheme at commit bf73c0c (24 November 2026).
- Package installs and downloads from the shell are refused, but git clones public GitHub
  repositories through the session's proxy: stage0-posix and Chibi-Scheme both answered. So
  phase 3's sources can come by git, and Chibi-Scheme can be built with the C compiler here.
  Guile is not installed and cannot be downloaded.
- The engine in the chain is built only by stage0-posix's own tools. nasm and gdb are for
  trying things out and finding bugs, never for the engine that is trusted.
- Phase 7 needs QEMU, which is not here.
- Running the test engine (15 December): after `make install PREFIX=FOLDER`, set PATH to
  FOLDER/bin, LD_LIBRARY_PATH to FOLDER/lib and CHIBI_MODULE_PATH to
  FOLDER/share/chibi:FOLDER/lib/chibi, since the build looks for its modules under
  /usr/local otherwise. Then, from the repo's top folder:
  `chibi-scheme -h 1G -I test_engine -x small_scheme test_engine/engine.scm COMMAND ...`.
- Memory: each engine process takes about 1 gigabyte, and the workspace stops processes
  past about 6 gigabytes in all, so at most two run at once, such as the corpus's two halves.
- While working, run only the tests for what changed, from a short test list or with `check` on
  one file, and the full corpus once, at the end. Long output, such as `made`'s, goes to a
  file, and only the lines needed are read.
- The corpus's two halves: tests/test_list.txt up to its line for examples/trip.etale, and
  the rest of it followed by test_engine/tests/test_list.txt; each takes about an hour. Start
  each in a background shell of its own with its `cd` inside it, `( cd FOLDER && ... ) &`:
  in `cd FOLDER && ( ... ) &` the `cd` belongs to the background job, so a second job on the
  next line runs wherever the shell already was. A run prints nothing until it ends; the
  test file each process has open (/proc/ID/fd) shows how far it is.
- A change to the engine alone is checked on the corpus as it was before 15 December, which
  passes every verdict: `git worktree add ../old-corpus 7ef66de`, then run the new engine
  from inside that folder. Its tree test fails there by design, since the tree now prints
  each line's head and entries.
- Profiling: a copy of engine.scm without its last line, run without `-x small_scheme` and
  with `-m '(scheme time)' -m '(srfi 69)'`, can wrap run-sequent and match-steps with
  `set!` to count the calls and time of each rule.

### 5.6 The test engine (phase 1, built 26 November)

test_engine/engine.scm is the test engine, and test_engine/tests/ holds its own tests. From
the top of the repo, with Chibi-Scheme built (5.5):

```
chibi-scheme -h 1G -I test_engine -x small_scheme test_engine/engine.scm COMMAND
```

- `tree FILE` prints the reader's tree as bracketed lists, a line of the file to a line,
  each line as its head and its entries (engine part 3).
- `facts FILE [TYPE [TEXT]]` prints every built-in fact the rules see (part 4).
- `check FILE [TYPE [TEXT]] [print NAME] [steps N] [rules RULE_FILE ...]` checks a file, and
  a text read as TYPE, with language.etale or the rule files named last. `print NAME`
  names the text it is printed with, such as european (added 26 November; until then the
  rules print with `text`). A TYPE with no TEXT reads standard input. Verdicts and exit
  values are those of 3.10.
- `made FILE [TYPE [TEXT]] [print NAME] [steps N] [rules RULE_FILE ...]` prints every value
  the rules made, type by type, then the refusals (added 26 November, to check rule files by
  eye as `tree` and `facts` check the reader).
- `test TEST_LIST` runs a test list and says which tests pass.

small_scheme.sld names the part of Scheme in 5.4. The engine runs with only those names, so
a name outside them stops it before anything runs. `-h 1G` gives Chibi-Scheme a large heap
from the start; without it the engine runs about half as fast.

The engine's tests (test_engine/tests/test_list.txt, language.etale among them) cover each
part:
the reader's refusals, and its tree of dates.etale; the limits of 3.4, the first part of
language.etale, run alone (`rules language.etale through Type_Paragraph_Limit`), which
accept the eight examples and language.etale itself, and refuse a file that breaks each limit
at the right line; a walk up the lines
through a type that calls itself one step on; numbers of up to 36 digits; a union tried
member by member; a text printed back exactly; a refusal naming a line of the file and a line
of the text; the step budget running out; and rule files the engine refuses. `whole-rule-set` in
engine.scm names language.etale (5.7). They pass on the examples in the forms of
15 December: the tree of dates.etale shows each line's head and entries, and the limits
accept all eight examples.

What the engine does, and Claude's choices in it, to change at review:

- The reader: a step of indentation is two spaces, and a line indented by an odd number of
  spaces is refused. A line of only spaces is blank. A quoted text with no closing quote is
  refused. A `#` is refused outside a quoted text; inside one it is part of the text. A first
  line that is indented is refused as two steps deeper than the one above.
- The facts are those of 5.3, with these choices. A Word that is a number also has `number`,
  its digits as a whole number without the point, and `places`, the digits after the point:
  19.99 has number 1999 and places 2. A word's `text` is the word itself, or for a quoted
  text what is between the quotes. A line with no `|` has a choice_count of 1. A line starts
  a type when it is at depth 0 and has lines under it. A paragraph is a run of lines with no
  blank line in it that are under the same type, so a type's name line is in a paragraph of
  the top of the file, and the lines under it are in the type's paragraphs.
- Rule files: besides a type with its parts, `where:` facts on a part, a field worked out by
  cases and `impossible:`, the engine reads one-line definitions (a value, a choice, a range,
  or a calculation of constants), a worked-out field that is a calculation or a copy of a name
  or path (with `wrap_at` under it if any), and a call. A part is matched among the facts when
  its type is a built-in or rule type, a choice of them, or a choice of values such as
  `Bit: 0 | 1`; only a starred part may have a range. A rule uses whole numbers only, and the
  engine refuses a rule file that uses a name above its definition, a field its type does not
  have, or a call that does not give every starred part by name.
- How the forms become the core: each match of a type's parts is a value of the type, made
  once; each case of a field is a rule of its own, giving the field its value where the case's
  facts hold (the "or" of the cases is on the side of what is given); `impossible:` is a rule
  whose parts make up nothing. A case's facts are matched, never assumed, so a case naming an
  absent field matches nothing there (section 4).
- Found while building: with these forms no rule has a union on the side of what follows,
  so the engine never splits its facts into separate branches as 5.2's part 6 expected. A
  union is tried one member at a time instead (a part over `0 | 1` gives a value for each),
  and each member tried is a branch, counted as a step. If a later form puts a union on that
  side, part 6 grows to split.
- Atoms (section 4): `<` and the other comparisons also compare two texts, by their
  characters' code numbers (3.5). A rule needs this to say that two names differ, since no
  fact word says "is not": two texts differ when one comes before the other. Division gives
  a value only when it is exact, and `wrap_at` gives the remainder.
- What a refusal names: the first of the refused value's parts, in order, that is or holds a
  Line (its number), a Word (its line), a Paragraph (its first line) or an Input_Character
  (its place, and so its line of the text). A refusal that names a character refuses the
  input (exit value 1); any other refuses the Etale file (exit value 2). One rule naming the
  same lines twice is reported once, unless it shows different values.
- What a refusal shows (3 December, answering 5.3's "a refusal names a value"): the values
  of the rule types named Shown_Value and Shown_Name whose `refused` is the refused value.
  Each has a `name`: a Word, or a value with a `first` and a `last` Word, such as a term,
  written as its words with nothing between them (`(late_stops).count`). A Shown_Value also
  has a `place`, which orders what is shown, and a `value`; values of one name at one place
  are joined by ` | `. Nothing in the rules depends on what is shown (3.7). The engine
  keeps the refused value with each refusal until the rules have run, then reports one
  refusal for each different text of what it shows (Claude's choice, to change at review).
- Printing: when a text is accepted, the engine prints the `value` of every value of the rule
  type named Printed_Character, in the order of their `place`. A value is a text (its
  characters), a number (its digits, with a minus if it is below 0) or Newline. From
  3 December Printed_Character is a type of language.etale (its text_sizes part), and a `place` is the
  place of the value's first character in the printed text.
- Skipping (2 December, answering 7.4): a refusal in a definition that uses, directly or
  through others, another definition with a refusal of its own is not reported, as 3.9
  says. Which definition uses which comes from the rule type named Definition_Use
  (the definition_uses part of language.etale): a definition uses another when one of its lines names it,
  as a type or a constant, so a claim uses the types of its parts and a claim it cites.
  Nothing in the rules depends on it (3.7); it is only how the engine reports. Five
  mistakes copied from a file with claims need it, such as cases_overlap, where both
  claims of train.etale rest on the refused status of a stop (Claude's choice, to change
  at review).
- Steps: each full match of a rule, each new element (the built-in facts too) and each member
  of a union tried counts one. The default budget is 10,000,000 until phase 2 sets it.
- Speed. What keeps the rule loop from doing work twice (5.2 part 5):
  - An index on the field named by a part's first `given` (as in `given start.line is
    line`), so such a part is found without going through every element of its type.
  - A change is kept for each type's new elements and each field's new values, of one type
    where the rule knows the type it reads, and a rule runs again only when something it
    reads has changed since it last started. The changes a rule makes while it runs wake
    the rules that read them, so after the first pass a pass visits only the rules woken,
    in the order a pass over every rule would run them.
  - When a rule runs again it matches only what is new (semi-naive matching, 15 December):
    it goes once through each of its steps that reads facts and has new ones, taking at
    that step only the facts added since the rule last started, at the steps above it only
    older ones, and at the steps below it every fact, so each new match is found once. A
    fact's stamp is the count of facts added once it was: an element is told new by its
    id, a field's value and an entry of the index by their stamps. A field's new values on
    older elements of a type the rule goes through are found from the field's log, each
    value given to a field after its element was made, newest first, and not by going
    through every element of the type.
  - The store's tables of types, made values, the index and the change stamps are keyed
    trees (a tree of buckets by the hash of the key).
  - A test list compiles its rule files once for all the tests below each `rules` line:
    compiling language.etale takes about 6 seconds.
- Timings (15 December, on the corpus as it was before 15 December, which gives every
  verdict as before): checking xor.etale takes about 16 seconds and dates.etale about 19,
  and reading timetable.txt about 62. The full corpus takes about two hours of one core.
  Most of what is left is a step above a new fact still going through every older fact when
  the log cannot stand in for it: a rule whose new fact is an element found by the index at
  its fourth step goes through every match of the three steps above it to find the few that
  reach it.
- Size: engine.scm is about 2,760 lines of Scheme without comments and blank lines (15
  December). Reading rule files and running them is the largest part, so 5.2's guess for
  the engine in assembly may be low.
- The test list gains three kinds of line: `rules FILE ...` (the rule files for the tests
  below it, none if no file follows; a file followed by `through NAME` is read only as far
  as the type or constant NAME), `steps N`, and `tree FILE TREE`; and three verdicts:
  `ran out of steps`, `rule file refused at N`, and, for a text refused before any rule runs,
  `refused at N`, naming a line of the text. A text's line `TYPE TEXT printed as NAME FILE`
  checks the text with `print NAME` and compares what it prints with FILE (26 November).

## Sources

- stage0-posix: https://github.com/oriansj/stage0-posix
- live-bootstrap and builder-hex0: https://github.com/fosslinux/live-bootstrap
- Chibi-Scheme: https://github.com/ashinn/chibi-scheme
- Zig's bootstrap, bootstrap.c: https://github.com/ziglang/zig/blob/master/bootstrap.c
- Go's bootstrap versions: https://go.dev/doc/install/source
- mrustc: https://github.com/thepowersgang/mrustc
