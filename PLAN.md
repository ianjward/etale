# Etale: the plan

This is the one plan for Etale. It replaces every earlier plan, decisions doc and handoff
(16 October to 25 November 2026). Where an older doc says something else, this plan holds.
Decisions go into this file in the same commit as the work they belong to, not into a new
dated doc.

Last changed: 3 December 2026 (a choice takes the member that reads furthest, so a choice
such as `"hi" | "hire"` is accepted, and the seams refuse only strings put together that
cannot be told apart, such as `"hi"` then `"re"` against `"hire"`, or two members that read
the same text. Before that the same day, reading became lazy: each position of a text reads
once, top to bottom, and a text that does not read is refused where reading got furthest;
seams: where a list with no set count, a number with no set digits, or two members of a
choice meet what comes next, the formatting must make the end exact, or the file is
refused; a station name is now letters and spaced letters, so it never ends in a space; and
a file may hold 8 types.
Earlier on 3 December, texts: the rule files read a text as its type, work out its
values, refuse a value that breaks its range, its places, its choice, `unique`, `ordered by`
or an `impossible:` block, and print an accepted text, so all 22 text verdicts of section 6
pass; and a refusal shows the values that break its rule, such as `month 2, is_leap True`
for a field with no answer. On 2 December, the claims rule files: every step and claim
follows by one of fifteen ways or is refused, with citations, induction found by the halves'
calls, and claims with no steps tried on every value; and a definition that uses a refused
one is skipped.
Earlier the same day: the seven number rules a step can use, citations inside a proof only,
and Quotient_Not_Bigger; induction, shown by one claim for each line of a loop, with the
first induction claims in binary_conversion.etale; a step may be one call; a value meets a
choice it is a member of with no step. On 1 December, how a claim's steps follow: a built-in
fact is a step of its own, a proof does not end in a citation, and a claim that does not
follow from its steps is refused at its claim line. Before that, on 30 November, phase 2's
names, values held, and case tables).

## 1. What Etale is for

- A secure computing environment that starts from a seed small enough to check by hand, with
  nothing above it that cannot be read.
- A typed language for geometric logic that a person who reads English, but does not
  program, can read: types read from text, facts, rules, and claims with their proofs.
- A way to reason about what a system can and can't be, and to trace that reasoning. Change
  over time is just a type or a ledger.
- One language all the way down: Etale's own definition is written in Etale, and run by an
  engine small enough to read in full.

The project's aims, and where each one stands:

| Aim | Where it stands |
|---|---|
| A readable typed language for geometric sequents over character sequences | version 1's forms are decided (section 3) |
| Proofs | claims with written steps, induction and citations, or tried on every value, checked by the engine (section 3.8) |
| Verify quickly | the engine (sections 4 and 5); no speed target yet |
| Visual graphs | after the GUI (section 8) |
| Compile | not decided (section 8) |

## 2. Where things stand

- Decided: the forms of version 1 (the eight files in examples/), the five decisions of
  25 November (characters, input and output, checks, self-reference, induction), how a
  claim's steps follow (1 and 2 December), how induction is written and the number rules a
  step can use (2 December), the frozen core, and the route: a small engine written by hand in assembly on the stage0-posix
  seed.
- Built: the corpus (phase 0, done 25 November): the examples, and in tests/ every text and
  mistake of section 6 with the test list. The test engine (phase 1, done 26 November, 5.6):
  it reads every example and runs rule files written in the core's part of Etale.
- Started: Etale's own rule files (phase 2, from 26 November, 5.7). They refuse a line that
  reads as no form, a line under a field whose definition does not allow it, a type whose
  paragraphs are out of order and a calculation with a raw number, check that names are
  defined above where they are used, that a path's second name is a field of the first
  name's type, that `unique` and `ordered by` name fields of the list's items, and that a
  call gives every starred field by name and nothing else, check that arithmetic and
  comparisons use numbers, or texts in one order, that a wrapping value is compared only
  with a fixed one, and that `places` and `wrap_at` are only on numbers, and check that a
  field worked out by cases gives one answer, that each case's value is one its field
  allows, that every value of a choice is given by some case, and that every case can be
  reached, and check claims: each step follows from the facts above it, and the claim from
  its steps; a citation needs the cited claim proved and its given lines met; and a claim
  with no steps is shown by its two halves, or tried on every value. From 3 December they
  also read texts: a text reads as its type, its values are worked out, a value is refused
  for its range, its places, its choice, `unique`, `ordered by` or an `impossible:` block,
  and an accepted text is printed, so every verdict of the corpus passes. A refusal shows
  the values that break its rule. A text is read lazily, each position once, so it reads in
  at most one way; a text that does not read is refused where reading got furthest; and a
  file is refused when a list, a number or a choice in a text has a seam that is not exact
  (3.9). Still to come in phase 2: the rest of the checks of 3.9 on texts and values (5.7).
- Retired: the Gleam host (to 16 November), and the JavaScript engine with every file in the
  old forms, route B, kernel.etale and wasm.etale (to 19 November). Both are in the history
  (section 10).

## 3. The language, version 1

### 3.1 The examples are the definition

Version 1 is the eight files in examples/, exactly as written. A form they do not use is not
in version 1. A change to a form starts as a change to an example. What each example means,
and what it must accept and refuse, is in section 6.

Why it can be small: every geometric rule has one shape, given some facts, then what follows.
A file stands for a restricted Lisp: a block is a list of cases, a case is a list of facts,
and a fact is a list of words. Indentation stands for the brackets one to one, as wisp does
for Scheme, so a file never holds a bracket for structure, and what a person reads is exactly
what is checked.

### 3.2 Blocks

- A one-line definition: one value (`Minutes_Per_Hour: 60`), a calculation of constants, a
  range, or a choice (`Name_Character: Letter | Spaced_Letter`).
- A type: `Name:` with lines under it, in paragraphs (3.4).
- A type that is only a text: its numbered positions right under its name, after
  `ordered by` if it has one (`ordered by Alphabetical`). It has no paragraphs.
- A claim type: a type with a `claim` line, its parts narrowed by `given` lines if any (3.8).
- Refused: an empty type (a name with nothing under it), a case table outside its type, and
  comments (`#`). Nothing below a type, or in another file, can add to it.

### 3.3 Lines

In a type:

- A field, `name: definition`. A starred field, `name*: definition`, is given by whoever
  makes the type with a call. A field's line may end in `places` and a number, as in
  `price: 0..9999.99 places 2`, the way a text position's line ends in `digits 4` (chosen
  30 November).
- A field worked out by cases: each case one step under it (`True:`, `"late":`, `30:`), and
  the case's facts one step under that, one fact a line. A case stands alone: none wins over
  another. Nothing but its cases sits under such a field (chosen 30 November).
- `impossible:` with its facts under it: one case for each block.
- `text:`, or another name such as `european:`, with numbered positions under it.
- `claim` and a fact, alone or with a colon and numbered steps under it. A step is a fact,
  or a call to a proved claim above it (3.8).
- Inside a type, a bare name is the type's own field.
- A line has at most one colon, between its name or number and its definition. A numbered
  line has its number in place of a colon.

Under a field:

- `where` and a fact (a filter); `wrap_at Minutes_Per_Day`; `unique station`;
  `ordered by due.minutes`.
- `1.` and `2...`, each with a call, and `until` and a fact one step under `2...` (a loop).
- `given` and a fact, one step under a part: only the values where it holds (chosen
  25 November). It names the part, not its type, since two parts can share a type, and a
  `given` that ties two parts together goes under the later one. `where` makes a smaller list
  inside each value; `given` narrows the type itself; neither refuses anything, only
  `impossible:` does. In version 1 files only claim types use it; rule files use it too.
- Which field each may sit under, as the examples use them (checked from 30 November, 5.7):
  cases only under a choice or a range, or a name of a one-line choice or range, as
  `out: Bit`; `where` only under a list used; `unique` and `ordered by` only under a list,
  declared or used; a loop only under a declared list; and `given` only under a part, never
  under a value worked out. Beside cases, nothing.

Definitions:

- A range: `0..9999`, `1..`, `-1000..1000`, `0..9999.99`.
- A choice of values or type names, with `|`. A type name.
- A call: `Xor(left: a, right: b)`. Every starred field is given by name, as a name or a path
  with one dot, never a list. A comma appears only between a call's inputs.
- A list declared: `(Stop... 1..)`, the item type, `...`, a space, then how many (a range or
  a number). The item must be a named type.
- A list used: `(stops)`, `(stops.delay_minutes)`, `(network.links)`, then `.count`, `.sum`,
  `.min`, `.max`, `.first` or `.last`. `(trains.stops)` is every train's stops, joined in
  order.
- One of `+ - * /` between two values. A path with one dot.

Facts: `is`, `in` (a choice, a range or a list), `divisible_by`, `not_divisible_by`, `<`,
`<=`, `>`, `>=`. A `where` fact names every field by its type, with no bare names
(`where Nonstop_Link.from is Leg.from`), and takes only a fact whose opposite the engine
knows: `is`, `in` (a choice, a range or a list), the four comparisons, and `divisible_by`
(see 7.2).

Text positions: a field, with `digits 4` after it if any; a text in quotes; `Letter`, `Digit`
or `Newline`; a list, declared or used.

Loops: `previous` is the item before the one being made; `last` means only a list's last
item. `until` is checked on `previous` before each item after the first, and the top of the
count still caps the list. A list read from a text has no `until`: the text ends it.

Numbers: a minus right before a number belongs to it. A value read from a text has exactly
its field's places. A worked-out value rounds to its places, a tie to the even one. `wrap_at`
also gives a remainder (`remainder: number` with `wrap_at divisor`). A quotient the engine
proves exact needs no `places`.

### 3.4 Layout and limits (chosen 25 November)

- A type's lines come in paragraphs, one blank line apart, in this order:
  1. Parts: starred inputs first, then what is read from the text (in a claim type, what the
     claim is about), each with its `given` lines one step under it.
  2. Worked out: each value after what it uses. A field worked out by cases is a paragraph
     of its own.
  3. Impossible.
  4. The claim: the claim and its steps.
  5. Texts: each in a paragraph of its own.
- A kind with nothing in it is left out. No blank line inside a paragraph, and never two
  together. A blank line around every type.
- A part's range holds only fixed values. A limit that depends on a worked-out value is an
  impossible block below it, as with Date's day.
- No name is used above its definition, between types or inside one. No exception.
- Limits, each one a refusal: at most 7 items in a paragraph (an item is a line one step
  under the type's name, with the lines under it), 7 paragraphs in a type, 7 cases in a
  field, 7 choices in a union, 7 one-line definitions together, 7 lines directly under any
  line in a type, and 8 types in a file (7 until 3 December, when the train's file needed an
  eighth type for its station names); at most 70 characters in a line, indentation 3 steps
  deep, and 4 words in a name.

### 3.5 Characters (decided 25 November)

- A character is a printable ASCII character, a space, a newline or a tab. Anything else is
  refused, naming the character where reading stopped.
- A tab is allowed in input texts and refused in Etale files, where it would clash with
  indentation. No version 1 form reads a tab, so an input text with one is refused where
  reading reaches it.
- Lines end with a newline only. A carriage return is refused everywhere, in Etale files and
  in input texts; for that, the HTTP example left version 1 (25 November; section 8).
- Characters are ordered by their code number, so a range such as `"A".."Z"` keeps its meaning
  when Unicode comes.
- Later: a character is a Unicode code point read from UTF-8, and text not in the standard
  form is refused. Every text version 1 accepts is already in that form, so its meaning and
  hash do not change. Grapheme clusters never go in the engine. Until then, accented letters
  and non-English text from outside are refused.

### 3.6 Reserved words and built-in names

- Words: `claim`, `given`, `impossible`, `text`, `where`, `until`, `previous`, `first`,
  `last`, `count`, `sum`, `min`, `max`, `unique`, `ordered`, `by`, `places`, `wrap_at`,
  `digits`, `is`, `in`, `divisible_by`, `not_divisible_by`.
- Names: `True`, `False`, `Letter`, `Digit`, `Newline`, and the order `Alphabetical`.
- Characters: `:`, `|`, `..`, `...`, `.`, `( )`, `,` between a call's inputs, `"`, `*` after
  a starred field's name, `+ - * /`, `< <= > >=`, a minus before a number, a point in a
  decimal, and the numbers of numbered lines (`1.`, `2...`).
- Alphabetical is built in (chosen 25 November) and written in the rule files, since no form
  reaches the character at each place of a name. Two names compare at the first place where
  they differ. A space comes before any letter. Letters go from A to Z, a capital and a small
  letter counting the same. A name that is the start of a longer one comes first, so Oslo
  comes before Oslo S.

### 3.7 Meaning (decided 25 November)

- Every form is sugar for the frozen core (section 4).
- A type may refer to itself only through positive forms (restriction, union, there exists,
  contained in): never through an opposite, an `impossible`, or a fact that something is
  absent, such as `count is 0`. A definition built only from positive forms always has a
  meaning: the smallest set of texts that fits it.
- Nothing may depend on whether a refusal happened. `impossible` only checks values after
  they are built and never helps build them.
- An opposite in a `where` is only taken of a type that is fully defined. In version 1 this
  follows from names being defined before use.
- The loop (`1.`, then `2...` built from `previous`) is the only self-reference in version 1.
  It is positive, and `1.` grounds it.
- Version 1 has no types that hold each other (trees such as JSON, XML or bracketed
  expressions). Etale does not need them to read itself: brackets never go inside brackets,
  and a calculation's terms are only paths and numbers.
- A list item cannot be the empty text.

### 3.8 Claims and proofs (decided 24 and 25 November, and 1 and 2 December)

- A claim is its own type. Its fields name what it is about, `given` lines narrow them, and
  `claim` and a fact is what holds for every value left.
- `claim` marks a fact proved once, for every value. Every other line is a requirement,
  tested on each text.
- Numbered steps under the claim each follow from the givens and the steps above by exactly
  one of these:
  - one case, each of whose facts is a given or a step above;
  - one call: a value made by a call has each starred field the call gives it, so
    `division: Division(number: before.quotient, divisor: Base)` gives
    `division.number is before.quotient` (chosen 2 December);
  - one built-in fact about what a given or a step above says of fixed values:
    `date.year not_divisible_by 4` from `date.year is 2023`, `stop.delay_minutes in 10..120`
    from `stop.delay_minutes is 30`, and a range inside a range;
  - one number rule, for numbers that are not fixed (chosen 2 December):
    1. same value: from `a is b`, `a <= b`, and any fact about `b` holds for `a`;
    2. chain: from `a <= b` and `b <= c`, `a <= c`;
    3. range: a field is at least the low end of its range, so `division.divisor >= 1` from
       `divisor*: 1..`;
    4. remainder: a `wrap_at` remainder is 0 or more;
    5. taking away: `x - y` is no more than `x` when `y` is 0 or more;
    6. a number less its own remainder is 0 or more, when the number is 1 or more;
    7. dividing: `x / y` is no more than `x` when `x` is 0 or more and `y` is 1 or more.

    Rules 5 to 7 read a field's calculation: Quotient_Not_Bigger's third step,
    `division.multiple <= division.number`, uses `multiple: number - remainder` with its
    second step, `division.remainder >= 0`. These are the rules the examples use; one is
    added when an example needs it, as the list rules are;
  - one list rule: an item is in a filter when it is in the list and the `where` fact holds;
    a list's first and last items are in it; a list with an item in it has a count of 1 or
    more;
  - one citation of a proved claim (below).
- Nothing is worked out unwritten: a built-in fact that a case or a list rule needs is a step
  of its own (chosen 1 December). So February_2023 writes `date.year not_divisible_by 4`
  before `date.is_leap is False`. A value meets a choice it is a member of with no step,
  since `in` a choice says only that it is one of these: `stop.status is "very late"` meets
  the filter's `Stop.status in "late" | "very late"` (chosen 2 December).
- The claim follows from the givens and the steps by one more step, so it is not repeated as
  a step, and that last step is never a citation: Late_Start_Refund writes out its own steps
  rather than ending with a citation of Very_Late_Refund, which would give the claim with
  nothing more (chosen 1 December). The last step may be any step but a citation
  (2 December): First_Division_Fits ends in a number rule, from `is` to `<=`.
- A claim with no steps is tried on every value, as Xor_Associativity is.
- Induction (chosen 2 December): a claim about every item of a list built with `1.` and
  `2...` is shown the way the list is made. The list is the smallest one its two lines can
  make (3.7), so a fact holds for every item when the item the `1.` line makes has it, and
  the item the `2...` line makes has it whenever the item before it does. Each half is an
  ordinary claim above the whole one, with the loop's own call as a worked-out field:
  First_Division_Fits makes the `1.` line's division, and Next_Division_Fits makes the
  `2...` line's from a part `before`, which stands for `previous` (a file cannot name a part
  `previous`). That part has the claim as its given, and may also have the opposite of the
  `until` fact, here `before.quotient > 0`, since the loop makes a next item only while
  `until` does not hold. The whole claim, Divisions_Fit, has a part given `in` the list and
  no steps: the engine finds its two halves by their calls, which are the loop's two lines in
  the claim's names. No new word and no new form.
- A step may cite another claim by its name, inside a proof only, never as its last step
  (chosen 2 December). Only claims in the same file, and only proved ones, not claims tried
  on some values. Defining names before use rules out claims proving each other in a circle.
- A step cites a claim by calling it, giving its parts by name, as Next_Division_Fits's
  `2. Quotient_Not_Bigger(division: before)` does (chosen 25 November). The engine checks
  that the cited claim's `given` lines hold for those values, and its claim then holds for
  them: a fact about every Division is proved once, then used where it is needed.
- No proof search: someone writes the steps, or the engine tries every value.

### 3.9 Checks (decided 25 November)

Every check refuses. There is no warning level.

How the code is written (the forms rule files, 5.7):

- Arithmetic and `<`, `<=`, `>`, `>=` only on numbers. A calculation gives a number, never a
  text or a record. Two texts compared with `<` must use the same order.
- `<` and the like between two values are refused when either one wraps, unless the other
  is a fixed value: a constant cannot wrap, so the timetable's `arrives < Day_Starts` is
  allowed (chosen 25 November).
- What these cover (Claude's reading, 30 November, to change at review). Arithmetic is a
  calculation, `.sum`, `divisible_by` and `not_divisible_by`, `in` a range, and the divisor
  after `wrap_at`. A comparison is `<`, `<=`, `>` or `>=`, and `.min`, `.max` and
  `ordered by`, which compare a list's items with each other, so their values must not wrap.
  A text is in an order when its type is ordered, as the timetable's Station_Name is by
  Alphabetical, the one order version 1 has. A quoted text may be compared with such a
  text, but not with another quoted text, and a choice of quoted texts, such as a stop's
  status, is in no order. A fixed value is a number, a quoted text or a constant; a field, a
  path and a list vary. A list is never one value: it is not added or compared, and has no
  `places` and no `wrap_at`.
- No raw numbers in calculations: a number in a calculation is a named constant.
- At most three starred fields in a type.
- A list item cannot be the empty text.

Values (the values rule file, using induction for claims about whole lists):

- A divisor that might be 0.
- A quotient that might not be exact and has no `places`.
- A value that might not fit its range. Impossible blocks count as facts about every value
  of their type, so the bank account's `previous.balance_after`, which every Transaction keeps
  at 0 or more, fits `balance_before*: 0..` (chosen 25 November).
- A rule that never refuses.
- A `wrap_at` that never wraps.
- A type no value can have: whatever it reads from a text or is given by a call, its ranges,
  cases, `given` lines and impossible blocks leave nothing. This covers a text shape no text
  can match, a type no call could make, and a claim whose `given` lines leave nothing, which
  would otherwise pass whatever it claims (chosen 25 November).

Case tables (the case tables rule file):

- A case's value outside its field's range.
- An output of a case table that no input produces.
- A case that can never be reached.

Texts (the texts rule files):

- Reading is lazy (decided 3 December): a text is read from the top, each position once,
  and nothing read is taken back. A number takes every digit it can (exactly as many as
  `digits` says), and a number with no `digits` takes a point and the digits after it when
  a digit follows the point; a list takes items until one does not read, or until it has as
  many as its count allows; a choice tries every member and takes the one that reads
  furthest, the first of them when two read as far. So a text reads in at most one way.
- A text that does not read is refused where reading got furthest (decided 3 December).
- Seams (decided 3 December): where reading has a choice to make, the formatting must make
  it exact, so that lazy reading never stops in the wrong place. What follows a list with no
  set count must never begin with a whole item. What follows a number with no set digits
  must never begin with a digit, or with a point and a digit. A choice may hold members that
  start alike, such as `"hi" | "hire"`, since the text tells them apart; what is refused is
  strings put together that cannot be told apart (decided 3 December): a member and what
  follows the choice reading the whole of a longer member, as `"hi"` then `"re"` reads
  `"hire"`, or two members reading the same text, as `Letter | "x"` do.
  When two such parts could read the same characters side by side, they need a set length
  (`digits 2`, `(Digit... 4)`), a character between them that cannot belong to the first,
  or a type that makes the end exact: Spaced_Letter is a space only before a letter, so a
  station name never ends in a space, and the space after it in a stop is always the end of
  the name. A list item or a member that can be empty is refused too, since it can always
  be read. The check follows both formattings a character at a time, through every type
  they use and back out to the place each was used from, to the end of the text.
- A type with exactly the same texts as another.
- A printed text that does not read back to the same value in exactly one way.
- Without nesting, a type's texts are built from unions, sequences and lists of simpler
  types, so these checks can be exact.

How refusals are reported:

- The engine reports every refusal it can, not only the first. Every type that does not use
  a refused type is still checked; a type that uses one is skipped, not refused again.
- Each refusal names its rule and its line. For a refused text, it also gives the character
  where reading stopped.
- A refusal also shows the values that break its rule, where its rule file names them: the
  values a field worked out by cases gives no answer for, or two (`month 2, is_leap True`;
  `days_in_month 29 | 30, month 4 | 6 | 9 | 11, is_leap True`), the input no value of
  meets a case (`delay_minutes`), and the values a claim tried on every value fails on
  (`a 1, b 0, c 1`). It is shown once for each different set of values (Claude's choice,
  3 December, to change at review; 5.6).
- Tests compare verdicts and lines, never wording (16 November). A test of an accepted text
  also compares what it prints.

Which line a refusal names (Claude's defaults, set with the test list on 25 November, to
change at review):

- A field worked out by cases that gives some value no answer, or two: the field's line. It
  is tried over the ranges of the fields it uses, so a field that uses a refused field is not
  refused as well.
- A case whose value its field does not allow, a number outside its range, a text or a truth
  under a range, or a value not in its choice: the case's line. A value of the field's
  choice that no case gives: the field's line (30 November).
- A case that can never be reached: the case's line, since its facts are what no value
  meets (30 November).
- A claim step that does not follow, or that calls a claim whose `given` lines do not hold
  for what it gives: the step's line. The steps below it and the claim rest on it, so they
  are not checked.
- A claim with no steps that fails: its `claim` line.
- A claim whose steps all follow, but which does not follow from them by one more step: its
  `claim` line, since the claim is the fact that fails (chosen 1 December).
- A claim about every item of a list built with `1.` and `2...` when the file has no claim
  for one of its halves: its `claim` line. When a half is refused, the whole claim rests on
  it, so it is not checked (Claude's reading, 2 December).
- A step that cites a claim rests on it: when the cited claim is refused, the step, the steps
  below it and its claim are not checked, and nor is a whole claim that rests on that claim
  as a half (Claude's reading, 2 December).
- A step whose call names a type with no claim, leaves out one of the cited claim's parts,
  or gives a name that is not one of them: the step's line. A claim with no steps that can
  be neither tried on every value nor shown by its halves: its claim line (Claude's
  readings, 2 December, 7.7).
- A line under a field whose definition does not allow it (3.3): a `given`, `where`, `unique`
  or `ordered by` line names itself. Cases or a loop name the field's line, since they are
  several lines and it is the field's definition they do not fit. A line beside cases names
  itself, and so does any line but a field's that holds `places` (30 November).
- A path whose second name is not a field of the first name's type, and a `unique` or
  `ordered by` line whose name is not a field of the list's items: the line the name is on.
  A call that leaves out a starred field of the type it calls, or gives a name that is not
  one: the call's line, a field's or a loop's (30 November).
- A value that arithmetic or a comparison cannot use, and a path whose first name is not a
  record: the line it is used on, a calculation's, a fact's, a list use's or an
  `ordered by` line. `places` or `wrap_at` on a value that is not a number, or on a list:
  the field's line for `places`, and the `wrap_at` line (30 November).
- A refused text names two lines: the line of the Etale file that refused it (a part's line,
  for its range or its places; a `unique` or `ordered by` line; or an `impossible:` line),
  and the line of the text where the refused value starts. For `unique` and `ordered by`, that value is the item
  that breaks it: the second item with the same value, or the first item that comes before
  the one above it. A text that does not read names the position being read where reading
  got furthest (when two got as far, the one read later), and the line of the text there; a
  place past the end of the text counts as its last character. A text that goes on after
  its type has been read in full names the `text:` line, or the type's line for a type that
  is only a text, at the line where the rest starts, unless reading got further inside
  (3 December).
- A seam that is not exact (3 December): a list's or a number's position line, or, for a
  choice, the choice's line.
- A value that holds a refused value, such as the train of a refused stop, is not refused
  again.

### 3.10 Running a type from outside (decided 25 November)

- The engine asks the operating system for four things: open a file by name, read, write,
  and exit with a value.
- Memory is one fixed area set aside when the engine loads. The engine never asks for more.
- Input is one text, read in full before checking starts, from a named file, or from standard
  input if no file is named. Reading a text as it grows comes later.
- Accepted: the printed text of the result goes to standard output. Refused: the refusals go
  to the error output.
- Exit values: 0 accepted; 1 the input was refused; 2 the Etale file itself was refused;
  3 the step budget or the memory ran out.
- The step budget has a fixed default, which the command line can lower. Running out is a
  refusal, never a crash. It also bounds how deep input can go.
- Every rule match, new element and branch counts as one step, and there is no other bound
  (chosen 25 November). The default is set in phase 2 from the steps the examples need, with
  room to spare.
- No clock, randomness, network or environment variables. The same file and the same input
  always give the same result, so checks can later be cached by hash.

## 4. How Etale is checked: the frozen core (chosen 25 November)

The engine understands five things and never learns another. Every Etale form is sugar for
them.

1. Atoms: the starting facts the engine gives itself: a value's field (this stop's delay), a
   character at a place in a text, and the number facts (less than, `divisible_by` and the
   rest). They are not sugar for anything.
2. Restriction, "and": only the values where all of these facts hold.
3. Union, "or": any one of these.
4. There exists: forgetting a field. "A train has a late stop" is a restriction on a train
   and a stop together, with the stop then forgotten. This is how Etale says "some", and how
   the engine makes new elements.
5. Contained in: the rule itself. Everything in this restriction is also in that union. This
   is what a sequent of geometric logic is.

These are what geometric formulas are built from, plus the sequent, so the core adds nothing
to geometric logic and leaves nothing out.

How the forms become sugar:

- A type with fields: values with named parts, restricted by its facts.
- A range: a restriction of the numbers.
- A choice with `|`: a union.
- A field worked out by cases: a union of restrictions, one for each case, and a rule that
  each value is in exactly one of them.
- `impossible`: a restriction contained in the empty union.
- `claim`: a restriction contained in another, shown by its steps.
- Lists and texts: rules that refer to themselves (a list is empty, or an item followed by a
  list), positive only (3.7), within the engine's bound on new elements.

How the core is written (chosen 25 November): rule files are written in a small part of
Etale itself, using only four forms the examples already use: a type with its parts, `given`
lines, a field worked out by cases, and `impossible:`. These are the five core things in
Etale's own words: a type's parts are there exists, `given` lines a restriction, cases a union,
`impossible:` contained in nothing, and the atoms are the engine's built-in facts. No new word
is needed. Two things differ from version 1 files. First, a type's values are every match
among the facts the engine holds, not texts read from outside: an unstarred part is matched
among those facts, and a starred part is given by a call, as in version 1. Second, a type may
call itself one step on, as in `earlier: Name_Above(name: name, line: line.above)`, with the
walk's end stated as one of its cases, so a rule can walk through a file's lines (chosen
25 November). Version 1 files keep the loop as their only way to refer to themselves, and the
rule files define the loop on top of such calls. A call to itself carries back only a fixed
answer such as True or False; handing back a value would need a case whose value is another
field, which version 1 does not have, so that is decided if a rule file needs it. The file
being checked comes in as built-in types, as Letter and Digit are built in (5.3).

New forms come only as rule files that rewrite them into these five. The engine never grows,
and the chain stays one step: Rust is built from source one release after another, and Go
pins an old version, but here the pin is total.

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
source, and the rule files, which a person reads as Etale. Everything else is a tool whose
output the engine checks: fmt, a faster runner, the display, the graph view, an English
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
   become atoms. Refused at their line: a tab, a line two steps deeper than the one above,
   `#`, a carriage return, any character outside 3.5, outside a quoted text any character no
   form uses, two blank lines together, and a blank line inside an item (one followed by a
   line two or more steps in). A command prints the tree as bracketed lists, so the reader can be
   checked by eye.
4. The file as facts: the tree becomes the built-in types of 5.3, its lines, words and
   paragraphs with their counts, and a text to read becomes its characters.
5. The rule loop: for each contained-in rule, find every match of its restriction among the
   facts, fill in the names, and add what its union says follows, until nothing new appears.
   A match of a rule contained in the empty union is a refusal.
6. Unions and there exists: a result that is a union of several cases branches, one branch
   for each. A result that says a value exists makes a new element. Both count against the
   step budget (3.10): a check that runs out stops with exit value 3, never a wrong verdict.
7. Numbers: comparing, adding, multiplying, the remainder and `divisible_by`, on whole
   numbers of any size. These are atoms, since arithmetic as rules would be far too slow.
8. Verdicts: accepted, with the result's printed text on standard output; or every refusal
   on the error output (3.9); then the exit value (3.10).

### 5.3 The rule files

Etale's definition, written in the core's part of Etale (section 4), run by the engine. Each file rewrites forms
into the core and checks them. Each form's rewrite should be short enough to check by reading.

1. Forms: every block and line is a form of version 1, in the paragraph order and within the
   limits (3.4), with the checks on how code is written (3.9).
2. Names: every name is defined above where it is used; a path has one dot; a call gives every
   starred field, by name.
3. Case tables: every field worked out by cases gets exactly one value, tried by parts of each
   input's range, not every value: each input is split at the numbers the cases name and by
   the divisors they test, so is_leap needs 400 parts, not 10,000 years (built on
   26 November with fewer: five values for year, 5.7). A refusal names a
   value with no answer or two ("month 4 in a leap year gets both 30 and 29"). Then the case
   checks of 3.9.
4. Claims: each numbered step follows (3.8), and so does the claim from its steps; with
   induction, citations and the number rules (3.8).
5. Texts: a text reads as its type in exactly one way; printing a value as a text, such as
   Date's `european`; and the text checks of 3.9.
6. Values: the value checks of 3.9.

Alphabetical (3.6) is written here too.

Finding that a text has exactly one reading, splitting ranges into parts for case tables, and
the number checks of 3.9 all start as rules (chosen 25 November). The engine's atoms stay as
section 4 has them: a value's field, a character at a place, and the number facts. A check
moves into the engine only if phase 2 measures it as too slow, and then as a general routine
over facts the rule files produce, so the engine still never learns a form. Reading is the
check most likely to move.

Every file is checked by the whole set of rule files, always. A file never names its own
rules, so nothing can opt out of a check, and the set's checksum is recorded with the engine's
(chosen 25 November).

What the rule files see (chosen 25 November): the engine hands over the file being checked,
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
  place among the file's types), paragraph (the one it is in).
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
  text, since no form takes a text apart.
- Input_Text, one for the text being read: type (the name of the type it is read as), printed_as
  (the name of the text it is printed with: "text" unless the command line names another,
  such as "european"), length (its characters). The last character is the one whose place is
  the length.
- Input_Character, one for each character of a text being read: place, value (the character
  as a quoted text, or Newline), code (its code number), next (the character after it).

A rule file may also give a starred part the type `Number` (any whole number) or `Text` (any
text). Only a starred part can have them, since they have no end; they let a value such as a
representative of a range, or a quoted word's text, be handed to a call. They are names of
the rule files only, like Line and Word, and no version 1 file sees them (chosen by Claude on
26 November, to change at review).

A line splits into words at spaces. A quoted text is one word, spaces and all. Each of `:`, `(`,
`)`, `,`, `|`, `*` and a run of dots (`.`, `..`, `...`) is a word of its own even with no space
around it, except a single point between two digits, which stays in its number; a minus right
before a digit belongs to the number. So `(Stop... 1..)` is the words `(`, `Stop`, `...`, `1`,
`..` and `)`, and `previous.quotient` is `previous`, `.` and `quotient`.

### 5.4 Phases

| Phase | What | Done when |
|---|---|---|
| 0 | Corpus | the examples are in files, with a test list of section 6's texts and verdicts, and one file for each mistake listed there. Done 25 November: examples/ and tests/ |
| 1 | Test engine | a short engine in the small Scheme below, on Chibi-Scheme, runs the frozen core (engine parts 3 to 8). It is a test bench, not part of the chain, and is deleted after phase 5. Done 26 November: test_engine/ (5.6) |
| 2 | Etale as rules | the rule files rewrite every example into the core and give section 6's verdicts on the test engine. This is the milestone: Etale defined in Etale |
| 3 | Seed tools | in an empty system holding only the seed and the four tools' pinned sources, the seed builds the four tools, and a test program in assembly copies a file to its output and exits with a value |
| 4 | The engine in assembly | built part by part, translated by hand from the test engine; each part gives the test engine's output on its tests |
| 5 | Agreement | both engines give the same verdict on every example; the engine's checksum is recorded with the versions, and the test engine is deleted. Etale now runs from the seed |
| 6 | No Linux | the same in a virtual machine, with the tiny operating system in place of Linux |

The test engine stays only until both engines agree on every example, then it is deleted, so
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

- Before the test engine's rule loop is written, draft the two hardest rule files, names and
  reading, to try the rule-file forms on real lines before the engine depends on them.
- Reach the milestone with the first five rule files, then add the values file before phase 4.
  The value checks are the largest part of version 1 and need the rest working first.

### 5.5 What this workspace can do (checked 25 November)

- 32-bit x86 programs run here: one built with nasm and ld wrote its text and exited with 42.
- Installed: gcc, GNU as and ld, nasm, gdb, objdump, make and git. Not installed: any Scheme,
  and QEMU. Chibi-Scheme builds from its source in a few minutes (make, then make install
  into a folder of the workspace). A new session does not keep the build, so each builds it
  again. Phase 1 used Chibi-Scheme at commit bf73c0c (24 November 2026).
- Package installs and downloads from the shell are refused, but git clones public GitHub
  repositories through the session's proxy: stage0-posix and Chibi-Scheme both answered. So
  phase 3's sources can come by git, and Chibi-Scheme can be built with the C compiler here.
  Guile is not installed and cannot be downloaded.
- The engine in the chain is built only by stage0-posix's own tools. nasm and gdb are for
  trying things out and finding bugs, never for the engine that is trusted.
- Phase 6 needs QEMU, which is not here.

### 5.6 The test engine (phase 1, built 26 November)

test_engine/engine.scm is the test engine, and test_engine/tests/ holds its own tests. From
the top of the repo, with Chibi-Scheme built (5.5):

```
chibi-scheme -h 1G -I test_engine -x small_scheme test_engine/engine.scm COMMAND
```

- `tree FILE` prints the reader's tree as bracketed lists, a line of the file to a line
  (engine part 3).
- `facts FILE [TYPE [TEXT]]` prints every built-in fact the rules see (part 4).
- `check FILE [TYPE [TEXT]] [print NAME] [steps N] [rules RULE_FILE ...]` checks a file, and
  a text read as TYPE, with the whole set of rule files or the ones named last. `print NAME`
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

The engine's tests (test_engine/tests/test_list.txt, 283 tests on 3 December, all passing,
every rule file among them) cover each part:
the reader's refusals, and its tree of dates.etale; the limits of 3.4 as a rule file
(rules/limits.etale, moved there on 26 November), which accepts the eight examples and every
rule file, and refuses a file that breaks each limit at the right line; a walk up the lines
through a type that calls itself one step on; numbers of up to 36 digits; a union tried
member by member; a text printed back exactly; a refusal naming a line of the file and a line
of the text; the step budget running out; and rule files the engine refuses. The whole set of
rule files is the list `whole-rule-set` in engine.scm (5.7).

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
- Rule files: besides the four forms of section 4, the engine reads one-line definitions (a
  value, a choice, a range, or a calculation of constants), a worked-out field that is a
  calculation or a copy of a name or path (with `wrap_at` under it if any), and a call. A
  part is matched among the facts when its type is a built-in or rule type, a choice of
  them, or a choice of values such as `Bit: 0 | 1`; only a starred part may have a range. A
  rule file uses whole numbers only, and the engine refuses a rule file that uses a name
  above its definition, a field its type does not have, or a call that does not give every
  starred part by name.
- How the forms become the core: each match of a type's parts is a value of the type, made
  once (there exists); each case of a field is a rule of its own, giving the field its value
  where the case's facts hold (the union of the cases is on the side of what is given);
  `impossible:` is a rule contained in nothing. A case's facts are matched, never assumed,
  so a case naming an absent field matches nothing there (section 4).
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
  3 December Printed_Character is a type of rules/text_sizes.etale, and a `place` is the
  place of the value's first character in the printed text.
- Skipping (2 December, answering 7.4): a refusal in a definition that uses, directly or
  through others, another definition with a refusal of its own is not reported, as 3.9
  says. Which definition uses which comes from the rule type named Definition_Use
  (rules/definition_uses.etale): a definition uses another when one of its lines names it,
  as a type or a constant, so a claim uses the types of its parts and a claim it cites.
  Nothing in the rules depends on it (3.7); it is only how the engine reports. Five
  mistakes copied from a file with claims need it, such as cases_overlap, where both
  claims of train.etale rest on the refused status of a stop (Claude's choice, to change
  at review).
- Steps: each full match of a rule, each new element (the built-in facts too) and each member
  of a union tried counts one. The default budget is 10,000,000 until phase 2 sets it.
- Speed, on this workspace's two cores: limits.etale checks the largest example in about a
  second. Two things keep it there: an index on the field named by a part's first `given` (as
  in `given start.line is line`), and a rule runs again in a pass only when a type or field
  it reads has changed since it last started. From 26 November a change is kept for each
  field of each type, not for each field name across every type, where the rule knows the
  type it reads: a new value of Name_Search's `line` had re-run every rule that reads any
  `line`, and timetable.etale went from 13.7 to 9.7 seconds. Measured with the first rule
  files, see 5.7.
- Speed, from 26 November, when the forms rule files (5.7) doubled the rule files to 50:
  when the only thing new since a rule last started is elements of the type its first step
  goes through, and no later step goes through that type, the rule runs on those new
  elements only, since every match with an older one was found when it last ran. A walk
  through the words of a line then costs each pass only the step it takes. And the store's
  tables of types, of made values, the index and the change stamps are keyed trees (a tree
  of buckets by the hash of the key) in place of lists, which every new fact searched from
  the start: with about 170 types that was most of the time. The whole set of 50 rule files
  then checks dates.etale in about 8.5 seconds and timetable.etale in about 9.6, what the
  first 25 took before (10 and 9.7). Every value made is the same as before, checked with
  `made` on examples and mistakes.
- Size: engine.scm is about 2,270 lines of Scheme without comments and blank lines: the reader
  230, the facts 340, numbers 145, reading rule files and running them 1,085, verdicts 100,
  and the commands and test runner 230. Reading rule files is the largest part, so 5.2's
  guess for the engine in assembly may be low. On 2 December, with the skip, it is about
  2,425 lines, counted the same way, and on 3 December, with what a refusal shows, about
  2,545.
- The test list gains three kinds of line: `rules FILE ...` (the rule files for the tests
  below it, none if no file follows), `steps N`, and `tree FILE TREE`; and three verdicts:
  `ran out of steps`, `rule file refused at N`, and, for a text refused before any rule runs,
  `refused at N`, naming a line of the text. A text's line `TYPE TEXT printed as NAME FILE`
  checks the text with `print NAME` and compares what it prints with FILE (26 November).

### 5.7 The rule files (phase 2, started 26 November)

rules/ holds the rule files, run in the order of `whole-rule-set` in engine.scm. Each keeps to
every limit of 3.4, so a file holds at most 8 types, and each is accepted by rules/limits.etale
(tested in the engine's test list). The parts and the names below are Claude's, to change at
review; the person has not reviewed them.

The files so far:

1. limits.etale: the limits of 3.4 (phase 1).
2. terms.etale: every term a line can hold: a word (a number, a quoted text or a name), a path
   (`date.year`), a list used (`(stops)`, `(train.stops)`) and a list use (`(stops).count`,
   `(train.stops).first`), each as a Term with its first and last word. A Term is made for
   every place one could start, and the line around it decides which is meant: in
   `date.year is 2023` only the path is followed by a fact word. Term_Use and Name_Use mark
   the terms and names a definition or fact uses.
3. definitions.etale: what follows a colon, or the right side of a fact, as a Definition
   from its first word to its last: a term, a range, an open range (`1..`) or a choice, whose
   members are found by a walk along the `|` marks.
4. compounds.etale: a calculation (`hour * Minutes_Per_Hour`), a list declared
   (`(Stop... 1..)`, its count a Definition of its own) and a call, with its inputs found by
   a walk along the commas.
5. facts.etale: a fact as its left term, its fact word and a Definition for its right side.
6. definition_ends.etale and blocks.etale: a type's line, a one-line definition, the items of
   a type, a field (starred or not, with its Definition), `impossible:` and texts such as
   `text:` and `european:`, and a claim. A definition after a colon ends at its line's last
   word, or just before `places` and its number (30 November).
7. fact_lines.etale: where facts stand: under a case, under `impossible:`, after `given`,
   `where` and `until`, in a claim, with or without steps, and in a step.
8. settings.etale: `places` at the end of a field's line, and the lines `wrap_at`, `unique`,
   `ordered by`, and the loop's `1.` and `2...`.
9. positions.etale: a text's numbered positions, with `digits` or without, and a step that is
   a call.
10. uses.etale: which names a term uses (the name, a path's first name, a list's inside), and
    a refusal for a path with two dots.
11. name_search.etale and name_steps.etale: a name is defined above where it is used. The
    search walks up the items of the name's own type, then the type's line, then the lines
    at the top of the file, and refuses the name if it reaches the first line without
    meeting it. True, False, Letter, Digit, Newline, Alphabetical and `previous` are not
    searched. The search starts at the item the name is in, so a field that names itself
    inside its own cases is not refused yet. Field_Use, Type_Use and Constant_Use link a name
    to the field, type or constant it means.
12. name_types.etale, path_types.etale, field_search.etale, list_keys.etale, call_names.etale
    and call_inputs.etale: what type a name means, and the names a path, a list's settings
    and a call give (30 November). A definition, or a term, has the type whose fields its
    values have: a type's name (`due: Time`), a call (`ab: Xor(...)`), the item of a declared
    list (`(Stop... 1..)`), or the type of what a name, a path or a list used names, so
    `all_stops: (trains.stops)` holds Stops. Inside a type, a name has the type of the field
    it names; `previous` has the item of its loop's list; and a type's own name, as in
    `where Stop.status`, is that type. A path's second name must be a field of that type: a
    search walks down the type's items from the first, and refuses the path at the last one
    if none has the name, or where the one that has it is a text such as `european:`. A path
    through a list names a field of its items, so `(stops.delay_minutes)` is every stop's
    delay. The first name on a `unique` or `ordered by` line is searched for among the fields
    of the list's items the same way, and in `ordered by due.minutes`, `minutes` is then
    searched for in `due`'s type. A call in a field's definition or in a loop is checked both
    ways: each starred field of the type it calls is looked for among its inputs, walking
    along the commas, and each input is searched for among the type's fields and must be a
    starred one. A step's call cites a claim and gives the claim's parts, which are not
    starred, so it waits for the claims (3.8).
13. values.etale and operands.etale: the value of a number, a quoted text, True or False,
    and of each one-line constant, worked out from numbers and constants above it
    (Day_Starts is 360).
14. The case tables, in case_facts, case_ranges, boundaries, starts, multiples,
    representatives, case_tests, choice_tests, case_walks, case_answers, case_overlaps,
    case_combinations and case_gaps (all .etale). Each field a case reads is an input of the field worked out by cases: a
    field of the same type, or a list's count. Each input gets representative values: the
    members of its choice (or of a one-line choice it names, as Bit); for a range, its low
    end and each place inside it where a case's fact begins or ends, and from each of these,
    for every least common multiple of the divisors its facts name, the next value above it
    that is divisible by exactly the divisors that divide that multiple. A walk finds it: it
    starts at the next multiple, and goes up by the multiple while another of the divisors
    divides the value (30 November). The next multiple alone could miss a set of divisors:
    in `5..8` with the divisors 2 and 6, the next multiple of 2 above 5 is 6, which 6
    divides too, so 8, divisible by 2 alone, was never tried, and a gap there was missed.
    Between two places where a fact begins or ends, two values divisible by the same
    divisors meet the same facts, so these values try every way the facts can go. So
    is_leap's year gets 0, 1, 4, 100 and 400, one value for each set of divisors a year can
    be divisible by, in place of the 400 parts 5.3 expected (Claude's choice, 26 November).
    The common multiples come from a walk of Euclid's algorithm. Each fact then holds or
    fails on each representative of its input, both as facts, since a fact about a known
    number has a known opposite; a fact about another input holds there. A case holds on a
    value when all its facts do, and two cases above and below each other overlap when, for
    every input either reads, some value lets both hold: the field's line is refused, with
    two answers. A field with no answer is found over combinations of its inputs' values
    (30 November): a walk takes the inputs in the order of their lines, a list's count after
    the list's own value, and picks one value for each input it takes, keeping the set of
    cases that have a fact that fails on a value picked so far. If that set holds every
    case, the field's line is refused, with no answer. The set is kept as a whole number,
    one bit for each case in the order of the cases, so the walk's steps are values that
    hold only numbers, which a type calling itself needs. A walk may skip an input, and
    then that input is left free; a gap found with an input left free is a gap for every
    value of it, so a skip never refuses wrongly, and the walk that skips nothing finds
    every gap. This replaces the check of one input at a time, and is exact for any number
    of inputs, since each fact reads one input.
    Then case_values, case_members and case_outputs (all .etale, 30 November): a case's
    value must be one its field allows. The field's definition is its own, or that of the
    one-line choice or range it names, as `out: Bit`. Under a range, a case's value is a
    number from the range's low end to its high end, compared by value, so `0.1` is in
    `0..0.10`: each number is scaled by ten for each place the other has, up to 6 places.
    Under a choice, a walk along the members refuses the case when its value differs from
    every one. Two values differ when they are of two kinds (a number, a text, a truth), or
    when both are texts or truths with different characters, or both numbers with
    different values. And a walk along the cases, for each member, refuses the field when
    no case gives that member. Only a choice is checked so: a range need not have a case
    for each of its values (Claude's reading of 3.9's output that no input produces). A member that is a type name, as
    Letter in `Letter | Spaced_Letter`, is never said to differ, so a case under such a choice is
    never refused by these walks (Claude's choice: a check that can only miss, never
    refuse wrongly).
    Then case_divisors, case_climbs, case_climb_steps and case_member_walks (all .etale,
    30 November): a case that no value can reach is refused at its line. Since each fact
    reads one input, a case can be reached when each input it reads has a value that meets
    every fact the case has about that input. For an input that is a choice, a walk along
    its members refuses the case when the case fails on each one; so does a walk along the
    members of a fact's choice on a range, as in `month in 4 | 6 | 9 | 11`, where a member
    outside the input's range fails too. For an input that is a range, a climb starts at
    the range's low end. At each value, a fact of the case that fails there says where the
    next value that could meet it is, and the climb goes there: to the fact's value for
    `is` and `>=`, one past it for `>`, to a range's low end, to the next multiple for
    `divisible_by`, and to the next value for `not_divisible_by`. Every value the climb
    passes fails some fact, so when it reaches a value past the input's range, or one that
    a fact meeting only smaller values fails (`is`, `<`, `<=`, or past a range's high end),
    no value meets the case, and it is refused. Each value the climb stops at is made a
    representative, so the facts are tried there. On an input with no top, such as a count,
    a climb would never stop when the divisors cannot be met together, as with
    `divisible_by 2` and `not_divisible_by 2`. So a walk along the case's facts first works
    out the least common multiple of the divisors the input must be divisible by; a case
    that must not be divisible by a divisor of that multiple is refused, and a climb goes
    past a `not_divisible_by` only when its divisor does not divide that multiple. Then
    every climb stops. A fact the walks cannot try, such as `month in Months`, stops them,
    so such a case is not refused: the check can miss, but never refuses a case some value
    reaches (Claude's design, to change at review).
15. classes.etale and name_gaps.etale: each word's class, which the reading of a line (16)
    goes by. A mark's class is its text, a number's is "number" and a quoted text's
    "quoted". A reserved word's class is the word itself, except that `divisible_by` and
    `not_divisible_by` are both "divides", and `count`, `sum`, `min`, `max`, `first` and
    `last` are all "list word"; True and False are classes of their own. Every other name
    is "name", `previous`, Letter, Digit, Newline and Alphabetical among them: name_gaps
    lists the 25 gaps between the reserved words in the order of their characters, and a
    name in a gap is a plain name.
16. states.etale, reading.etale, contexts.etale, moves.etale, and eleven tables: line_ways,
    item_ways, under_ways, definition_ways, term_ways, list_ways, call_ways, content_ways,
    fact_ways, left_ways and right_ways (all .etale). A line is read word by word, and
    every word must fit. The reading is in one of 77 states, and the next word's class
    decides where it goes. Each state's table lists the classes that may come next, in the
    order of their characters, each with the state it leads to, and the class "end" where
    the line may end. Each entry names the class listed before it, so a word whose class
    falls between two listed classes, or after the last, is refused at its line (Not_Listed
    and Above_The_Top in moves.etale). This is how a rule sees that a line reads as no form,
    since nothing is absent in a match. Where a line's reading starts depends on its depth
    and on the line it sits under (contexts.etale): the top of a file, the items of a type,
    the lines under a field, under `impossible:`, under a text, under a claim, under a case,
    and under a `2...` line. A colon may follow a fact and end the line, and it is refused
    on a line that does not start with `claim`, so a claim with steps needs no states of
    its own. In the same way `places` and its number may end any definition or fact, and
    are refused on any line but a field's (Places_Outside_A_Field), so a field needs no
    states of its own (30 November).
17. line_shapes.etale: which lines must have lines under them (a type's name line,
    `impossible:`, a text, a case, and a claim ending in a colon) and which may have none
    (a one-line definition, a position, `ordered by`, a claim with no colon, and every line
    under a field but a case and `2...`).
18. numbering.etale: a numbered line's number is its place among the lines under the line it
    sits under, or one less after `ordered by`; and a loop is a `1.` line first under its
    field, then a `2...` line.
19. text_types.etale: a type that is only a text holds only numbered positions, after an
    `ordered by` line if it has one, in one paragraph.
20. item_ranks.etale, field_ranks.etale, list_ranks.etale and paragraphs.etale: the paragraph
    order of 3.4. Each item of a type is ranked a starred part, a part read from the text, a
    value worked out, `impossible:`, the claim, or a text. A field's rank comes from its
    definition: a range, a choice, a type, a constant, a number, a quoted text or a declared
    list is a part; a calculation, a call, a path, a copy of a field, a list used or a list
    use is worked out, and so is a field worked out by cases. A declared list whose `2...`
    line has an `until` under it is worked out, as binary_conversion's divisions, since no
    text ends it; one without is read from the text, as the trip's legs. Of two items one
    after the other, the lower may not be of an earlier kind, a starred part may not follow
    a part that is not starred, and two kinds never share a paragraph. A field worked out by
    cases, and each text, is a paragraph of its own.
21. code_checks.etale: the checks of 3.9 that need nothing but the lines: no raw number in a
    calculation, and at most three starred fields, which come first, so a fourth stands at
    place 4. And a name a file defines may not be a built-in name: Letter, Digit, Newline,
    Alphabetical or `previous` (True and False are already refused by the reading).
22. definition_forms.etale, name_forms.etale and under_fields.etale: which lines may sit
    under which fields (3.3). Each definition gets one form, a text: "range" (an open range
    too), "choice", "calculation", "call", "declared list", and for a term its kind:
    "number", "quoted", "path", "list" (a list used) or "list use". A name takes the form of
    what it names: "field" for a field, "type" for a type, and for a one-line constant the
    form of the constant's own definition, so `out: Bit` is a choice and `x: Day_Starts` a
    calculation. Of the built-in names, Letter and Digit are a choice, and True, False and
    Newline a "value" (Claude's choice). A name that names nothing has no form, and is
    refused by the name search instead. Then under_fields.etale refuses a line under a field
    whose form does not allow it, by the order of the forms' characters as the reading
    tables do (item 16): `where` under any form but "list"; `unique` and `ordered by` under
    any but "declared list" and "list"; a `1.` or `2...` line under any but "declared list";
    a case under any but "choice" and "range"; and `given` under a field ranked a value
    worked out (item 20). Under a field with a case under it, any line that is not a case
    is refused, whichever line comes first (Line_Beside_Cases, 30 November). On the eight
    examples every field gets exactly one form, checked with `made`.
23. value_holds.etale, term_holds.etale, list_holds.etale, list_values.etale,
    value_wraps.etale, value_uses.etale, value_marks.etale, comparisons.etale and
    value_checks.etale: what a value holds, and the checks of 3.9 that need it
    (30 November). Each definition and each term holds a number, a text, an alphabetical
    text (one in Alphabetical order), a quoted text, a truth (True or False), or a record. A
    range, a calculation, a count and a sum hold a number; a call, and a type with fields, a
    record; a type that is only a text, a text, or an alphabetical one if it is
    `ordered by Alphabetical`; a choice what its members hold, a quoted member counting as a
    text; and a name, a path, a list used, `first`, `last`, `min` and `max` hold what they
    name. A list holds what its items hold, and is marked as a list: a list declared or
    used, a name or a path for one, and a path through one. A field with `wrap_at` under it
    wraps, and so does a copy of it, a path to it and a list of it. The checks: a path's
    first name holds a record; what arithmetic uses holds a number; a comparison's sides are
    two numbers, two alphabetical texts, or an alphabetical text and a quoted one; what
    `min`, `max` or `ordered by` compares is a number or an alphabetical text, and does not
    wrap; a side that wraps is compared only with a fixed value; no list is used as one
    value; and a field with `places` or `wrap_at` holds a number and is not a list.
24. The claims (2 December), in 59 files: claim_values, name_values and definition_values
    (what a fact says); statements, lookups and look_steps (what is known above a step);
    checks, verdicts and proofs; views, view_results, head_views and other_views; premises
    and premise_members; the fifteen ways, in case_ways, case_proofs, case_ends, searches,
    call_steps, fixed_tests, member_tests, fixed_values, inside_values, same_values,
    same_facts, chains, field_steps, remainder_steps, calculation_steps, own_remainders,
    step_results, filter_steps, filter_ends, where_ends, end_items and count_steps;
    citations, cited_givens, citation_verdicts, item_finds, citation_names and
    unknown_heads; induction, half_tests, half_calls, half_arguments, half_givens,
    half_expected, half_ends and half_verdicts; and instances, trials, evaluations,
    outcomes, case_trials, tried_claims, claim_kinds and claim_kind_ends (all .etale).
    What a fact says: each term, and each right side of a fact, gets a value: its kind
    ("number", "text", "truth", "range", "open range", "choice", "list", "path", or a list
    use such as "count" or "first") and up to two parts, such as a path's two names or a
    range's two ends. A number is kept in millionths, so 0.1 and 0.10 are one value, and a
    constant is its value. A fact is then a statement: the type it is in, its left value,
    its fact word and its right value. Each value and statement is made once, so two lines
    that say the same thing have one statement, and a step meets a given by being the same
    statement. What is known: the given lines and the steps above a step. A question walks
    up the lines from the one above the step, compares each known statement with the one it
    wants, and stops where it finds it, or at the type's line, where it is not known. A
    choice is met by a member: when `stop.status in "late" | "very late"` is not known, a
    walk along its members asks for `stop.status is "late"`, then `"very late"`.
    The ways: each step that is a fact, and the claim of a claim with steps (with all its
    steps known), is checked by fifteen ways, each giving that it follows that way or not:
    one case; one call; a built-in fact about a fixed value, and a range inside a range;
    the seven number rules, the first as two ways (`a <= b` from `a is b`, and any fact
    about `b` from `a is b`); and the three list rules, a filter, a list's first or last
    item, and a count. A way that does not fit the fact's form, such as one case for a fact
    whose word is not `is`, fails at once. A fact follows when one way gives it, and does
    not when a walk along the fifteen finds that each fails, the way the gap check walks
    along the cases. The number rules that read a field (a range's low end, a `wrap_at`, a
    calculation) find it in the type of the claim's part or field that the fact starts
    with. Views see a fact written in one
    type's names in a claim's names: a case's facts from the claim's part (`year
    divisible_by 4` seen from `date` is `date.year divisible_by 4`), a filter's `where`
    facts from the item and the list's holder (`Stop.status` seen from `stop` is
    `stop.status`), a cited claim's facts through the names its call gives, and a loop's
    lines in a half's names. A fact a view cannot say, such as one through two dots, is a
    premise that fails.
    Proofs: a walk goes down the steps while each follows. It refuses the first step that
    does not, at its line, and when every step follows, the claim, at its claim line, if it
    does not follow from them by one more step. A claim whose walk reaches the end and whose
    claim follows is proved. A step or claim whose fact starts with a name that is none of
    its claim's parts or fields does not follow (Claude's choice: no way could look it up,
    and the claim would be left unchecked).
    Citations: a step that calls a claim follows when the cited claim is proved and each of
    its given lines, seen through the call, is known above the step; the cited claim's
    claim, seen the same way, is then known at the step's line. A step that cites a claim
    that is not proved gets no answer, so it, and the steps and claim that rest on it, are
    not checked (3.9). A citation is refused at its line when a given line of the cited
    claim does not hold for what the call gives, when the cited claim's claim names a field
    it works out, which the call cannot give, when the cited claim is tried on values, or
    when the call names a type with no claim, leaves out one of the cited claim's parts, or
    gives a name that is not one (3.8).
    Induction: a claim with no steps whose part is given `in` a list built with `1.` and
    `2...` looks for each half by walking the types above it in order, with a search of each
    type's items by name. A type is a half when its claim says the same as the whole claim,
    it has a field with the name of the whole claim's item, made by the loop line's call
    (each input compared in the loop's own names, so the half's other part of the item's
    type stands for `previous`), and its given lines are only those allowed: none in the
    first half, and in the second only the claim about the part standing for `previous`,
    and the opposite of the `until` fact (Claude's reading of 3.8). With no half for one of
    the loop's lines, the whole claim is refused at its claim line. It is proved when both
    its halves are.
    Trying every value: a claim with no steps whose parts are each a choice of values, with
    no given lines, is tried on every way to choose them, numbered in base 8, since a choice
    has at most 7 members. Each try is a value of the claim's type, with a value of the
    called type for each of its calls, and each field worked out by the case whose facts
    hold, so Xor_Associativity has 8 tries and 32 Xors. Both sides of the claim are worked
    out for each try, and the claim line is refused when one try does not hold. A claim with
    no steps that can be neither tried nor shown by induction is refused at its claim line
    (Claude's choice: otherwise it would pass unchecked).
25. Texts (3 December), in 67 files. Reading: text_holders, text_classes, text_others,
    text_class_misses, text_code_misses, text_reads, text_steps, text_positions,
    text_quotes, text_quote_reads, text_numbers, text_digits, text_digit_runs,
    text_number_ends, text_fractions, text_lists, text_items, text_item_ends, text_members,
    text_type_reads, text_choices, text_choice_members, text_choice_ends,
    text_choice_steps, text_choice_outcomes and text_unread. Values: text_used,
    text_instances, text_nested, text_list_used, text_list_values, text_choice_values,
    text_loops, text_calculations, text_wraps and case_trial_ins. Lists worked out:
    text_spans, text_span_ends, text_filters, text_filter_steps, text_where,
    text_where_values, text_where_spans, text_where_ins, text_joins, text_join_steps,
    text_in_lists and text_in_list_ends. Refusals: text_places, text_ranges, text_checks,
    text_member_ends, text_impossible, text_impossible_ins, text_uniques, text_orders,
    text_alphabetical and text_alphabetical_steps. Printing: text_sizes, text_size_steps,
    text_print_steps, text_prints, text_print_numbers, text_print_decimals,
    text_print_children, text_print_ends and text_print_lists (all .etale).
    Reading (lazy since later on 3 December, 3.9): a type reads with its `text:` block, or
    with the positions under its name if it is only a text. The type Input_Text names is
    wanted at the first character, and a type wanted at a place reads its positions in
    order, each wanted where the one before it ended. Every want ends in one of two facts:
    what it read, and where that ends, or that it does not read. A quoted text matches
    character by character. A field that is a number takes a minus if one is there, then
    every digit it can, up to exactly as many as `digits` says, and fails with fewer than
    it needs; with no `digits` it then takes a point and the digits after it, when a digit
    follows the point. `Letter`, `Digit` or `Newline` is one character of that class. A
    field whose type has a text reads that type there. A choice, of quoted texts for a
    field or of classes, quoted texts and types for a list's items, tries every member and
    takes the one that reads furthest, the first of them when two read as far: a walk along
    the members keeps the furthest end read, and how far reading got under any of them
    (Claude's reading of 3.9, 3 December). A list reads items until one does not read or it
    has its most, and does not read with fewer than its least. That a character is not what
    a position wants is a fact too: every character has one class (Letter, Digit, Newline,
    or Other) and a code, and a class or a code wanted where another is, or past the end of
    the text, is a miss. Each want also carries how far reading got under it, and the line
    it was reading there; a step keeps the further of its own and the one before, the later
    one when they are as far. A text whose type does not read is refused there; a text that
    goes on after its type is read in full is refused where it goes on, at the `text:` line,
    unless reading got further. The reading used is followed back from its end, position by
    position, and only what it used becomes a value, so a range or an `impossible:` block is
    checked only on what was read (Claude's design).
    Values: each type read is an Instance (item 24) from the text, at the places it was
    read from and to. A field read as a number holds it as a whole number at its field's
    places, so 19.99 with `places 2` is 1999; a field read as a quoted text holds the text;
    a field whose type has a text holds that type's Instance; and a type that is only a
    text is an Instance whose value is its text: two such values are the same when their
    characters are, compared one by one. A list keeps its items in order, with a count. A
    loop's `1.` line gives the first item its starred fields, worked out on the list's
    owner, and the `2...` line gives each later one its own, `previous` being the item
    before it. A calculation asks its two sides of the instance, and `+`, `-`, `*` and an
    exact `/` give its value, `wrap_at` taking the remainder. Fields worked out by cases
    are tried as in item 24, now with `in` a choice, a range or an open range too. A
    filter keeps, in order, the items of its list for which every `where` fact holds, and
    drops one when a fact fails, so its count is known: a fact compares two values, a
    value with a choice's members, or a text with each text of a list, and a path in it
    names the list's item by its type, or the type the line is in. `(trains.stops)` joins
    every train's stops in order, `(index.station)` is each entry's station, and
    `.count` is asked of a list in facts.
    Refusals, each naming the Etale line and the character where the refused value starts
    (3.9): a number outside its field's range (its ends scaled to the field's places), with
    other places than its field's, or not one of its field's choice; an `impossible:`
    block whose facts all hold; under `unique`, a second item with the same value; and
    under `ordered by`, an item whose key comes before the one above it, numbers by value
    and texts in Alphabetical order (3.6: a space before any letter, a capital and a small
    letter counting the same, and a name that starts a longer one first).
    Printing: an accepted text is printed with the text block Input_Text names (`text`
    unless the command line names another, such as `european`), and each value inside it
    with its type's `text` block: a quoted text, a number with leading zeros up to its
    `digits` and a point at its places, `Newline`, a text that was read as it was read,
    and a list item by item. Each piece is a Printed_Character at its place in the printed
    text, worked out by a walk through the positions in order.
    Not yet (still to come, below): a worked-out value is not rounded to its places, and
    arithmetic on values with places does not scale them, so `average_delay` is not right;
    and `.sum`, `.min`, `.max`, `.first` and `.last` are not worked out for texts. None of
    these is in a verdict of section 6.
26. What a refusal shows (3 December), in shown_values, shown_inputs and shown_names (all
    .etale), read by the engine as 5.6 says. A field with two answers shows the two
    answers and, for each input either case reads, the values where both cases hold, which
    is exact, since each fact reads one input. A field with no answer shows the values its
    gap walk picked, followed back through the walk; where the walk's merged states have
    several paths into one state, the values of all of them are shown together, which can
    name more combinations than have no answer (none in the corpus; Claude's choice). A
    case no value reaches shows its input, and a claim tried on every value shows each try
    that fails, by its parts. The joint of two overlapping cases now also keeps each value
    where both hold (Both_Hold, in case_answers.etale), and an Instance's `claim` is now
    its `from`, a claim or the text read.
27. Seams (3 December), in 15 files: text_sites, text_choice_sites, text_atom_kinds,
    text_member_shapes, text_position_shapes, text_holder_shapes, text_holder_ends,
    text_entry_steps, text_walks, text_walk_steps, text_seam_starts, text_choice_rests,
    text_seam_ends, text_pairs and text_runs_on (all .etale). A formatting is turned into
    the characters it can read: each quoted character, each class, and a number's minus,
    digit, point and digit after the point. For each position the rules find which of these
    can come first and last, and whether it can read nothing; inside each type, which can
    come after which; and where a type is used, from a position, a list's item or a
    choice's member. Each place a type is used from, from every type with a text down, is
    an occurrence, numbered as an Instance's path is (item 24), so a walk that leaves a type
    goes back to the place it came from, not to every place the type is used. A seam is a
    list with no set count, a number with no `digits`, or two members of a choice, in each
    occurrence of its type. Two walks start there: the item (any item of the list, the
    number's digit or point, or one member) and what follows (what comes after the list or
    the number, out to the end of the text, or the other member and what comes after the
    choice). They step together while they can read the same character: two codes the
    same, or a code in a class, or two classes the same. For a list or a number, when the
    item ends while they do, the seam is not exact, and the file is refused (3.9). For a
    choice, when the other member ends while they do, a third walk starts, what comes after
    the choice, and steps on with the one member; the seam is not exact when the one member
    then ends while they still step together, since it reads what the other member and
    what follows put together read, or when both members end at the same step, since they
    read the same text. The counts are read loosely: inside an item, a list or a number may
    take any number of characters, which can only refuse more, never miss a seam (Claude's
    design).

Claude wrote the tables from one list of each state's classes and where they lead, so that
every state lists its classes in the order of their characters. The states, their names, and
every choice in items 15 to 27 are Claude's, to change at review; the person has not
reviewed them.

What they give now: every line of the eight examples reads as its form, and every definition
and fact is read. On the corpus, the eight examples are accepted, and section 6's three
case-table mistakes are refused at their lines: dates_two_answers at 18, dates_no_answer at
6, train_refund_cases_overlap at 55. Six mistakes were added for the rule files' own checks
and are refused at the right lines: a name not defined (names_undefined), a constant used one
line above its definition (names_used_above), a path with two dots (names_two_dots), a gap in
a range of cases (cases_gap), an overlap (cases_overlap), and a comparison that leaves one
value out (cases_boundary, `arrives > Day_Starts`). Thirteen more were added for the forms,
each a copy of an example with one change, and each is refused at its line: a fact with no
fact word (forms_fact_without_word), a position with a word past its end
(forms_words_past_the_end), `when` in place of `where` (forms_not_a_form), an `impossible:`
with nothing under it (forms_empty_block), a claim with steps and no colon
(forms_steps_without_colon), a `1.` line with no `2...` (forms_loop_without_next), a position
numbered past its place (forms_position_number), a field in a type that is only a text
(forms_mixed_type), a starred part below one that is not (paragraphs_starred_after), a field
worked out by cases sharing a paragraph (paragraphs_cases_not_alone), parts and worked-out
values in one paragraph (paragraphs_two_kinds), a raw number in a calculation
(code_raw_number), and a field named `previous` (code_built_in_name). No example has a type
with three starred fields, so no mistake made with one change can test the limit of three; it
was tried on a file of its own. Seven more were added on 30 November for which lines may sit
under which fields (item 22), each refused at its line by the rule meant for it: `given` in
place of `where` under a list used (forms_given_under_a_list), a `given` above a field's
cases (forms_given_beside_cases), a `where` under a count (forms_where_under_a_count), a loop
under a type, `legs: Leg` (forms_loop_under_a_type), cases under one value, `refund: True`
(forms_cases_under_one_value), `unique` under a field that is not a list
(forms_unique_under_a_type), and `ordered by` under one (forms_order_under_a_type). Two more
came with `places` moving onto its field's line: `places` on a line of its own, the form
before (forms_places_on_its_own_line), and `places` on a constant
(forms_places_on_a_constant). Seven more came with the names (item 12), each refused at
its line by the rule meant for it: a path to no field, `due.hours`
(names_path_not_a_field), the same through `previous` (names_previous_not_a_field), a path
to a text, `date.european` (names_path_to_a_text), `unique line`, a field of the train and
not of its stops (names_unique_not_a_field), `ordered by due.hours`
(names_order_not_a_field), a call that leaves out a starred field
(names_call_missing_input), and one that gives a field that is not starred,
`Leg(from: start, network: network, to: start)` (names_call_not_starred). On the eight
examples every path, every `unique` and `ordered by` name and every input of a call is
found on the right line, checked with `made`. Thirteen more came with what a value holds
(item 23), each refused at its line by the rule meant for it: a path through a number,
`(number_to_convert.remainder)` (code_path_through_a_number), `sku * price`
(code_calculation_of_a_text), `(stops.station).sum` (code_sum_of_texts), `day > is_leap`
(code_compared_with_truth), `where Stop.status > "late"`, a text in no order
(code_text_without_order), a station compared with a number (code_text_and_number),
`where Stop.arrives > Train.max_delay_minutes`, a wrapping value compared with one that
varies (code_wrap_compared), a station compared with a list of stations
(code_list_compared), `ordered by status` (code_order_without_order), `ordered by arrives`
(code_order_wraps), `places` on a text (code_places_on_a_text) and on a list
(code_places_on_a_list), and `wrap_at` under the list of stops, refused there both as a
list and as records (code_wrap_under_a_list). On the eight examples every field holds what
it should, checked with `made`: the timetable's stations are alphabetical and the train's
are not, `arrives` and `remainder` wrap, and `is_leap` and `refund` are truths. Two more
came with the combinations of inputs (item 14), each refused at the field's line, where the
check of one input at a time had accepted them: dates.etale without its 29 case, so
February in a leap year has no answer, though month 2 has one with is_leap left free and
True has one with month left free (cases_gap_in_two_inputs), and train.etale without the
case for a fast train with no late stop (cases_gap_in_a_count). Four more came with the
values cases may have (item 14), each refused at its line by the rule meant for it:
days_in_month with a case `32:` (cases_value_outside_range) and a case `"30":`
(cases_text_under_a_range), Xor with a case `2:` (cases_value_not_a_member), and a stop's
status with "late" in place of "very late", so no case gives "very late"
(cases_output_never_given). Eight more came with the cases that can never be reached
(item 14), each refused at the case's line by the rule meant for it: a stop's status for a
delay `in 121..200`, past the delay's range of `0..120` (cases_never_reached_range); a
status both `in 2..9` and `>= 10` (cases_never_reached_past_a_range); a part of the day
both from Day_Starts and below Day_Start_Hour, hours taken for minutes
(cases_never_reached_two_facts); a refund for a kind `"express"` that no train has
(cases_never_reached_choice); a 29 case for `month in 4 | 6` that is also `month is 2`
(cases_never_reached_member); a leap year divisible by 400 but not by 100
(cases_never_reached_divisors); a count both 0 and 1 or more (cases_never_reached_count);
and a count divisible by 2 and not, where a climb up a count with no top must still stop
(cases_never_reached_count_divisors). One more came with the representative values that try
every set of divisors (item 14): dates.etale with the rule of 4 kept to years below 1599, so
1604 has no answer, refused at the field's line, where before only 1600, the next multiple
of 4 above 1599, was tried (cases_gap_past_a_multiple). On 1 December the three proofs in
the examples were rewritten (3.8), and every mistake copied from dates.etale or train.etale
with them, so each stays its example with one change; the claim mistakes are in section 6.
On 2 December train.etale's two proofs lost the step that a member meeting its choice made,
binary_conversion.etale gained its three induction claims and then Quotient_Not_Bigger, and
the copies of both files followed. Then came the claims (item 24): the nine claim mistakes of
section 6 are each refused at their line by the rule meant for it, and every claim in the
examples is proved: the six with steps, Divisions_Fit by its two halves, and
Xor_Associativity on its 8 tries. Five more mistakes came with them, each refused at its
line: a citation giving a name that is not one of the cited claim's parts,
`Quotient_Not_Bigger(divisor: before)` (claims_citation_wrong_name), a step that calls a
type with no claim (claims_citation_of_a_type), Quotient_Not_Bigger with no steps, so it
can be neither tried nor shown by halves (claims_no_steps_over_a_record),
First_Division_Fits narrowed to `binary.number_to_convert is 6`, so Divisions_Fit has no
first half (claims_narrowed_half), and a step that names the type, `Stop.status`, in place
of the claim's part (claims_step_names_a_type). The corpus then gave 88 passed and 22
waiting (the text tests), in about 1,780 seconds, near twice the 970 before the claims;
dates.etale took about 19 seconds, train.etale about 23 and timetable.etale about 18
(measured on 2 December, where they took about 16, 11 and 12 before the claims). On
3 December the texts came (items 25 and 26): all 22 texts of section 6 give their verdicts,
printed text included, and the mistakes show their values. The corpus gives 110 passed and
none waiting, and the engine's own tests 256 passed. The corpus takes about 2,435 seconds,
most of the new time in reading its texts, so run it in the background; dates.etale still
takes about 18 seconds, train.etale 23 and timetable.etale 16, and reading timetable.txt
about 78, the longest text. Later on 3 December came lazy reading and the seams (items 25
and 27), with the new station names in train.etale, timetable.etale, trip.etale and every
copy of them, so each mistake's line below its station names moved down by 4. Ten tests
came with them, each passing: four texts that do not read (dates_2026-1x-15,
train_line_does_not_read, timetable_time_does_not_read and
bank_account_amount_does_not_read, section 6), four seams that are not exact
(train_station_name_runs_on, train_hour_runs_on, train_hour_runs_on_a_point and
texts_choice_runs_on), and texts_two_lists_of_names with its text. The corpus gives 120
passed, and the engine's own tests 281 passed (every new rule file among them). The corpus
takes about 3,960 seconds of one core, run as two halves side by side in 26 and 40
minutes; dates.etale takes about 22 seconds, train.etale 28 and timetable.etale 23, and
reading timetable.txt about 133, the reading's misses and furthest places and the seams'
walks being new work on every file with a text. Then the person said that a choice such as
`"hi" | "hire"` should be accepted: what is not is strings put together that cannot be told
apart. So a choice now takes the member that reads furthest (items 25 and 27),
texts_choice_runs_on became texts_choice_of_prefixes, accepted with its texts, and two
refused files came, the same choice followed by "re" and a choice whose members read the
same text (section 6). The corpus gives 125 passed, and the engine's own tests 283 passed.
The corpus takes about 3,730 seconds of one core, run as two halves side by side in 35 and
28 minutes; dates.etale takes about 20 seconds, train.etale 24 and timetable.etale 20, and
reading timetable.txt about 155, since every member of a choice is now tried.

Still to come, in this order:

- The text checks of 3.9 not yet made: a type with exactly the same texts as another, and a
  printed text that does not read back in exactly one way. With lazy reading and seams, a
  text reads in at most one way; what is left is that printing and reading agree.
- Values: the value checks of 3.9; a worked-out value rounded to its places, and
  arithmetic on values with places (both need a decision on how such values are kept);
  and `.sum`, `.min`, `.max`, `.first` and `.last` on lists read from a text.
- Claims: the places where they can still miss, in 7.7.
- Smaller gaps in the names and values, found on 30 November: a `where` fact's type name,
  as in `where Stop.status`, is checked to have the field, but not yet to be the list's
  item or the type the line is in; `in` a range named by a constant, such as
  `month in Months`, is not yet taken as arithmetic; and a call may give a starred field
  twice.
- Speed: a rule whose only new input is new elements of its first step's type now runs on
  those alone (5.6), but a walk still takes a pass for each step, since a type's call is a
  rule of its own, and a rule with more than one thing new matches every value again.
  Matching only what is new at every step (semi-naive matching) is still the fix to try; it
  changes how the engine runs rules, not what they mean. The claims' 59 files made every
  file slower, those with no claims too, since every fact now gets a statement and every
  pass looks at more rules. Lazy reading and the seams (items 25 and 27) made a file with a
  text about a fifth to a half slower to check, and reading timetable.txt went from about
  78 seconds to 133, and to about 155 when a choice came to try every member; the same fix
  applies.

## 6. The corpus: what each example must do

These are phase 0's tests. The plain-English sentences say what each type means; since
comments are refused, they live here and not in the files. A text in quotes is one the type
must accept.

Every text and mistake below is a file in tests/, and tests/test_list.txt gives each test
with its verdict, grouped by example in this order (done 25 November). Its lines, with one
space between words:

- `examples/dates.etale accepted`: the file is accepted (exit value 0).
- `tests/dates_two_answers.etale refused at 18`: the file is refused at its line 18 (exit
  value 2).
- `Date tests/dates_2026-10-15.txt accepted`, one step under an accepted file: that file reads
  the text as a Date and prints it back exactly as it was (exit value 0).
- `Date tests/dates_2023-02-29.txt refused by 30 at 1`: the text is refused by line 30 of the
  Etale file, at line 1 of the text (exit value 1).
- `Date tests/dates_2026-10-15.txt printed as european tests/dates_2026-10-15_european.txt`:
  accepted, and printed with the european text it gives that file.

A file holds its text exactly. A Date's text has no Newline, so a date's file ends without
one; every other text ends with a Newline. A mistake is a copy of its example with one
change, and is refused once: a type that uses a refused type is skipped. Which lines a
refusal names is in 3.9. How the command line names the type, and a second text to print
with, is open (7.3).

### dates.etale

- Date: a calendar date in the Gregorian calendar, as in "2026-10-15", or "15.10.2026" in
  europe. Every 4th year is a leap year, but not every 100th, unless it is every 400th. Four
  months have 30 days. February has 28, but 29 in a leap year. The rest have 31. A day is
  never past the days in its month.
- February_2023: in 2023, February has 28 days, since 2023 is not a leap year. So 2023-02-29
  is not a date.
- Accepts 2026-10-15, 2024-02-29 and 2000-02-29. Refuses 2023-02-29 and 1900-02-29, and
  2026-1x-15, which does not read, at the month's `digits 2` (dates_2026-1x-15, 3 December).
  Prints 2026-10-15 as european, 15.10.2026. February_2023 holds.
- Mistakes it must refuse: the 29 case without `month is 2` (a value gets two answers: month 1
  in a leap year gets both 31 and 29); the 400 case dropped (no year divisible by 400 gets an
  answer, the first being year 0); February_2023's second step as `date.is_leap is True`,
  which does not follow; and February_2023 without its first step, so `date.is_leap is False`
  would need the built-in fact 2023 `not_divisible_by` 4 and the case at once
  (dates_unwritten_built_in_fact, 1 December).

### train.etale

- The file: a train and its stops, as in "R10 fast 60", with one line for each stop after it.
- Time: a clock time, as in "09:20". Line_Code: a line, as in "R10". Spaced_Letter: a space
  and a letter. Name_Character: a letter or a spaced letter. Station_Name: a letter, then up
  to 19 letters or spaced letters, so a name never ends in a space (3 December; until then a
  name's characters were spaces or letters, which a stop's space after the name ran into).
- Stop: one stop, as in "Drammen 09:20 +4": the station, when it is due, and how many minutes
  late. A stop is late from 2 minutes, and very late from 10. Otherwise it is on time.
- Train: a train, as in "R10 fast 60", then its stops in the order it calls at them. A fast
  train gives a refund when any stop is late, and none when no stop is late. A slow train
  never gives a refund.
- Very_Late_Refund: a very late stop on a fast train gives a refund.
- Late_Start_Refund: a fast train whose first stop is 30 minutes late gives a refund, since
  30 minutes is very late.
- Accepts a fast train with a late stop ("R10 fast 60", a stop 4 minutes late: a refund), and
  a slow train ("R11 slow 30", a stop 12 minutes late: no refund). Refuses the fast train
  with a delay of 121, and the first text with a line "---" after its stops, which does not
  read, at the first letter of a station name (train_line_does_not_read, 3 December).
  Very_Late_Refund and Late_Start_Refund hold.
- Mistakes: a refund case that overlaps another (the second taking a count in 0..1, so a fast
  train with one late stop gets both answers); a step that does not follow (Very_Late_Refund
  without its first step, so `stop in (train.late_stops)` would need the status case and the
  list rule at once); a built-in fact that does not hold (Late_Start_Refund's
  first stop 5 minutes late, so its step `stop.delay_minutes in 10..120` does not follow:
  train_built_in_fact_fails, in place of citing Very_Late_Refund for that stop,
  1 December); and a claim one step short (Very_Late_Refund without its last step, so every
  step follows but the claim would need the count's list rule and the refund case at once,
  refused at its claim line: train_claim_one_step_short, 1 December). Three seams that are
  not exact (3 December), each refused at its list's or number's line: the station names
  before 3 December, whose spaces a stop's space after the name runs into
  (train_station_name_runs_on); a time whose hour has no `digits`, so it runs into the
  minute's digits (train_hour_runs_on); and the same hour followed by a point, which it
  would read as its own (train_hour_runs_on_a_point).

### timetable.etale

- The file: a timetable: trains with their stops, then an index of the stations in name
  order. Time, Spaced_Letter, Name_Character, Station_Name and Line_Code are as in the
  train.
- Index_Entry: one index line: a station name.
- Stop: one stop, as in "Drammen 09:20 +4". It arrives after its delay, past midnight if need
  be. It is late from 2 minutes, and very late from 10; otherwise it is on time. A stop that
  arrives before the day starts arrives at night.
- Train: a train, as in "R10 60", then its stops in the order it calls at them. No late stop
  is later than its train allows.
- Timetable: its trains, then "---", then the index in alphabetical order. Every stop's
  station is in the index, and every station in the index has a stop.
- Accepts this text, in which Drammen arrives at 00:10, so at night, and R10's average delay
  is 10.0:

  ```
  R10 60
  Asker 09:41 +0
  Drammen 23:50 +20
  R11 30
  Oslo S 10:05 +12
  ---
  Asker
  Drammen
  Oslo S
  ```

- Refuses: a station missing from the index; an index entry with no stop; a late stop past
  its train's max_delay_minutes; stops out of time order; a station twice on one train; an
  index out of alphabetical order (Oslo S above Oslo). Each is the text above with one change:
  Drammen left out of the index; Lier added to it; R10's max_delay_minutes 10, below
  Drammen's 20; R10's two stops swapped; a second Asker on R10 at 23:55; and a stop at Oslo
  on R11, listed below Oslo S. Refuses Drammen's time as 23:5x, which does not read, at the
  minute's `digits 2`, where reading got furthest, not at the "---" it tried last
  (timetable_time_does_not_read, 3 December).

### trip.etale

- The file: a trip on a network of links: the links, "---", a start, then one station a line.
  Spaced_Letter, Name_Character and Station_Name are as in the train.
- Nonstop_Link: as in "Oslo S > Drammen": a train goes straight from one station to the other.
- Network: its links, then "---".
- Leg: as in "Drammen": where it arrives. Where it leaves from, and its network, are given by
  its call. It goes along one of the network's links.
- Trip: a network, a start, and the station each leg arrives at.
- Accepts this text, whose legs go Oslo S to Drammen, then Drammen to Lier:

  ```
  Oslo S > Drammen
  Drammen > Lier
  Oslo S > Asker
  ---
  Oslo S
  Drammen
  Lier
  ```

- Refuses a leg with no link: the text above ending in Asker, since no link goes from Drammen
  to Asker. The engine checks a trip it is given; finding one is a tool's job.

### bank_account.etale

- Transaction: one transaction, as in "-60": money paid in or taken out. The balance after it
  is never below 0.
- Bank_Account: as in "100", then one transaction a line, as in "-60".
- Refuses "100", then "-60", "10" and "-120", at the third transaction: its balance after
  would be -70. Accepts a text whose balance never goes below 0: "100", then "-60" and "10".
  Refuses "100", then "-6x" and "10", which does not read, at the Newline after the amount
  (bank_account_amount_does_not_read, 3 December).

### binary_conversion.etale

- Division: a division, as in 6 by 2: 3, with 0 left.
- Binary_Conversion: writing a number in binary, the number given by its call. Divide it by
  the base, then divide each quotient by the base until it is 0. The remainders are the
  binary digits, lowest first: 6 gives divisions of 6, 3 and 1, with remainders 0, 1 and 1.
- First_Division_Fits: the first division's number is the number to convert, so it is no
  more than it.
- Next_Division_Fits: a division made from one whose number is no more than the number to
  convert, and whose quotient is more than 0, has a number no more than the number to convert
  too: its number is the quotient of the one before, and a quotient is no more than its
  number.
- Divisions_Fit: so no division's number is more than the number to convert, however many
  divisions there are (3.8, induction).
- Quotient_Not_Bigger: a division's quotient is never more than its number, since its
  multiple is its number less its remainder, and the quotient is the multiple divided by a
  divisor of 1 or more. Next_Division_Fits cites it.
- The file is checked. It runs when a call gives it its number; no test runs it yet, since
  how a call comes from outside is open (7.3). Its four claims hold.
- Mistakes: First_Division_Fits left out, so Divisions_Fit has no claim for its first half
  (binary_no_first_half, refused at Divisions_Fit's claim line); and Next_Division_Fits
  without its given `before.number <= binary.number_to_convert`, so its claim does not follow
  from its steps (binary_next_half_without_assumption, refused at its claim line); and
  Quotient_Not_Bigger without its fourth step, so dividing would need the multiple to be 0 or
  more, which nothing above says (binary_number_rule_missing_premise, refused at that step's
  line).

### decimals.etale

- Sku: a product code, as in "ABC-0001".
- Line: one order line, as in "ABC-0001 x3 @ 19.99".
- Accepts "ABC-0001 x3 @ 19.99". Refuses a price of "19.9" for its places.

### xor.etale

- Bit: 0 or 1.
- Xor: two the same give 0, two different give 1.
- Xor_Associativity: xor is associative: (a xor b) xor c is a xor (b xor c). The engine proves
  it by trying all 8 values of a, b and c.
- Mistake: a case where left 0 and right 1 give 0, refused at a 1, b 0, c 1.

### Seams (files of their own, 3 December)

- texts_two_lists_of_names: stops, each a station name, a space and a minute, then index
  entries, each a station name alone. The two share Station_Name, and the seam after the
  stops is exact, since a name in the index is followed by a Newline and a stop's by a space
  and a digit. Accepted, with a text of two stops and two entries.
- texts_choice_of_prefixes: a choice of "hi" or "hire", then a Newline. Accepted, since the
  text tells the two apart: it reads "hi" and "hire" and prints each back, and refuses
  "hirx" at its fourth character, where "hire" stopped, the furthest reading got
  (3 December; until the person's correction it was texts_choice_runs_on, refused).
- texts_choice_runs_on: the same choice, then "re", then a Newline, refused at the choice's
  line, since "hi" then "re" reads as "hire".
- texts_choice_same_text: a list of marks, each `Letter | Digit | "x"`, refused at its line,
  since "x" is a Letter too.

## 7. Open questions

### 7.1 Before phase 1

Phase 1 is done (5.6). All settled on 25 November: the test engine (5.4); how the core is written, and how a rule
refers to itself (section 4); what the rule files see, and which rule files check a file
(5.3); one step budget (3.10); and rules before atoms (5.3).

### 7.2 Found when the docs were joined (25 November)

Each was a place where two decided things disagree, or a form was missing. All are settled.

1. Settled: carriage returns. The character decision refused a carriage return, but the HTTP
   example read texts with them. The person chose to keep carriage returns refused everywhere,
   so the HTTP example left version 1 (25 November), and with it `Return`, `Character`, `base`
   and a count taken from a field (section 8).
2. Settled: comparing a wrapping value. The 25 November list of checks dropped the
   24 November exception for a fixed value, which the timetable's `arrives < Day_Starts`
   needs. The person chose to bring it back (25 November; 3.9).
3. Settled: "a type with no texts". Read word for word, it refused every type without a text,
   such as Division, Xor and the claim types. It now means a type no value can have
   (25 November; 3.9).
4. Settled: a value given at a call. The bank account gives `previous.balance_after`, worked
   out as -1000 or more, to `balance_before*: 0..`. Impossible blocks count as facts about
   every value, so the check knows it is 0 or more (25 November; 3.9).
5. Settled: citing a claim. A step calls the cited claim, giving its parts by name, and
   train.etale's Late_Start_Refund used it (25 November; 3.8) until its proof became its own
   steps on 1 December (7.6). From 2 December a citation is only inside a proof, as
   binary_conversion.etale's Next_Division_Fits cites Quotient_Not_Bigger.
6. Settled: facts in a `where`. The 24 November rule allowed only `in` a choice or a range,
   the comparisons and `divisible_by`, but the examples also use `is` (the trip's legs) and
   `in` a list (the timetable). Both have opposites the engine can work out, so `where` takes
   them too; the person kept this (25 November; 3.3).
7. Closed: the engine outline listed `previous` and `last` in loops as open. They were settled
   on 24 November (3.3).

### 7.3 When their phase comes

- Settled (3 December): counterexamples. A claim tried on every value, when it fails, shows
  each value that breaks it: the xor mistake shows `a 1, b 0, c 1` and `a 1, b 1, c 1`
  (5.6, 5.7 item 26).
- In a `where` fact, `Stop.station` names the list's item, or the type the line is in. If a
  type ever filters a list of its own type, it could mean either. No example does this.
- Whether `min` and `max` earn their words.
- Whether `digits` goes on its own line under a text position.
- Whether a second text, such as `european`, also reads, or only prints. Version 1 only prints
  it.
- Rounding to a unit that is not a place, such as 0.05, is written in two fields for now: a
  count of the unit (`twentieths: price / Five_Cents places 0`), then the count times the
  unit (`price_shown: twentieths * Five_Cents`). Whether it earns a word is open.
- The blank-line hint. When a file was refused with no count to name, the JavaScript engine
  named the first line that did not read, then tried a blank line above it and said whether
  the file then read (commit 535871c, 18 November). Whether the new engine gives such a hint
  is not decided.
- How the command line names the type a text is read as, and a second text such as
  `european` to print with. The test list names both; 3.10 does not say. The test engine
  takes them as `check FILE TYPE TEXT print NAME` (26 November, 5.6), so the test list's
  printed line runs; what the engine in assembly takes is still open.
- How a call is given from outside, so that binary_conversion's 6 can be a test: it has only
  a starred part and no text.
- The test list's shape is written in plain words in section 6. Claude's suggestion, not
  chosen: write it as an Etale type, so the engine checks the list as well. Its lines have
  three shapes, so it needs a choice of record types read from a text, which no example uses.

### 7.4 Found in phase 1 (26 November)

Each needed an answer by phase 2. Three were answered on 26 November with Claude's defaults
(5.3), and the fourth on 2 December, all to change at review.

- Answered on 2 December: skipping a type that uses a refused type (3.9). Nothing may depend
  on whether a refusal happened (3.7), so the skip is not a rule but part of how the engine
  reports: a rule file records which definition names which, and the engine leaves out a
  refusal in a definition that uses another with a refusal (5.6). Until the claims, none of
  the corpus's mistakes needed it; with them, five mistakes copied from a file with claims
  did, since their claims rest on the refused type. Within the claims, the readings in 3.9
  keep each claim mistake to one line: a step rests on the steps above it and on a claim it
  cites, and a claim about every item of a list on its two halves.
- Answered: a walk's end. The first line of a file is the line at depth 0 whose place is 1,
  since a file's first line that is not blank is never indented, so no new field or refusal
  was needed. The last line under a line is the one whose place is its holder's under_count.
- Answered: where a text ends. Input_Text gives its length, so the last character is the one
  whose place is the length.
- Answered: the type a text is read as. Input_Text gives its type, and the text it is
  printed with.

### 7.5 Found in phase 2 (30 November)

- Settled: whether a field worked out by cases may have other lines under it, such as
  `places 2` for cases whose values have a point. A field's rank in the paragraph order
  (5.7 item 20) is read from the first line under it, so a `places` line above the cases
  made the field read as a part and refused it in the wrong place. The person chose to put
  `places` on the field's line, as `digits` sits on a text position's, so that case
  matching stays clear: nothing but cases sits under a field worked out by cases, and
  anything else there is refused (30 November; 3.3). It reads `discount: 0..0.10 places 2`
  with the cases under it.

### 7.6 Found before the claims (1 and 2 December)

Read word for word, the claim rules would have refused proofs the examples say hold, and
induction had no example and no way to write its proof. All six places are settled.

- Settled: built-in facts inside a step. The rule named a built-in fact as a step of its own,
  but every proof in the examples used one inside another step: February_2023's
  `date.is_leap is False` needed 2023 `not_divisible_by` 4 for its case, Very_Late_Refund's
  filter step needed "very late" to be one of "late" or "very late", and Late_Start_Refund's
  citation needed 30 to be in 10..120. The person chose to make them explicit: each is a step
  of its own, a range inside a range too, and the three proofs were rewritten so (3.8). Then,
  on 2 December, the person chose that a value meets a choice it is a member of with no step,
  since nothing is worked out there, so the two train proofs lost that step. A case's fact is
  a given or a step when it says the same with the claim's names: the case `"very late"`'s
  `delay_minutes in 10..120` is Very_Late_Refund's given `stop.delay_minutes in 10..120`, and
  the filter's `Stop.status` is the step's `stop.status` (Claude's reading, to change at
  review).
- Settled: the claim's last move. The claim follows from its steps by one more case, but
  Late_Start_Refund ended in a citation of Very_Late_Refund, which gave the claim itself with
  nothing more. The person chose the proof written out as its own steps (3.8). On 2 December
  the last step became any step but a citation, since the induction halves end in built-in
  facts.
- Settled: a claim whose steps all follow, but which does not follow from them, is refused at
  its claim line (3.9).
- Settled: induction (2 December). The engine's split could not be written down: induction's
  proof has two parts, but a claim has one list of steps. The person chose Claude's
  suggestion: each part is an ordinary claim that makes its item with the loop's own call,
  and the whole claim finds its two parts by those calls (3.8). binary_conversion.etale has
  the first: Divisions_Fit, with First_Division_Fits and Next_Division_Fits. Their steps
  needed a new step kind, one call.
- Settled: citations (2 December). After 1 December no example cited a claim, so by 3.1
  citations would have left version 1. The person chose to keep them inside a proof only:
  Next_Division_Fits cites Quotient_Not_Bigger, a fact about every Division proved once.
- Settled: the facts about numbers a step can use (2 December). The induction claims needed
  some: `a <= b` from `a is b`, chains of `<=`, and `before.quotient <= before.number`, which
  follows from Division's calculations. The person chose a short fixed list of number rules,
  only those the examples use (3.8). The plain way to Quotient_Not_Bigger's fourth step,
  `division.multiple >= 0`, goes through `division.remainder <= division.number`, which the
  check on wrapping values refuses: a `wrap_at` value counts as wrapping, though a remainder
  is not a clock time like `arrives`. So rule 6, a number less its own remainder is 0 or
  more, stands in for it, and the check stays as it is.

### 7.7 Found with the claims (2 December)

Each is Claude's reading, made so that the claims could be checked; to change at review.

- The opposite of `until`. The second half may have the opposite of the `until` fact as a
  given (3.8), and Next_Division_Fits writes `before.quotient > 0` for
  `until previous.quotient is 0`. The rule files take `>` as the opposite of `is`, as that
  example does; `>=` as the opposite of `<`, `>` of `<=`, `<=` of `>` and `<` of `>=`; and
  `divisible_by` and `not_divisible_by` as each other's. `> 0` is the opposite of `is 0`
  only for values that are never below 0, as a quotient is here, and nothing checks that
  yet.
- What a half may have. In a half, the parts other than the one standing for `previous`
  have no given lines, so a half cannot prove less than the whole claim needs, and the
  half's part named like the whole claim's (`binary`) is taken to be of the same type.
- A citation of a claim shown by induction is allowed, since it is proved; one of a claim
  tried on values is refused (3.8).
- A claim with no steps is either tried on every value or shown by induction, and is
  refused otherwise; a claim tried on every value may not have given lines yet.
- A fact in a claim that starts with a name that is none of the claim's parts or fields,
  such as `Stop.status`, does not follow.
- Where the claims can still miss: a claim tried on every value whose types use forms the
  trying does not work out yet (lists, and texts, which a claim's tries do not read) is not
  refused, though from 3 December `in` facts and calculations are worked out for every
  instance, a claim's tries too (5.7 item 25); a whole claim whose claim names a third part has
  halves that are not decided; two choices are the same only when written at one place;
  and a path through a list in a claim's fact is taken as one value.

### 7.8 Found with lazy reading and seams (3 December)

The person decided lazy reading, the refusal where reading stops, the seams, the new station
names and the limit of 8 types (3 December); the rest is Claude's reading, to change at
review.

- Which line a text that does not read names (3.9): the furthest position reached, the later
  one on a tie, so a mistyped time inside a stop names the minute's digits and not the
  "---" that was tried after the stops ended. A text that goes on after a whole reading
  names its `text:` line, unless reading got further inside, as when a list tried one more
  item. A place past the end counts as the last character. An empty text that does not
  read is refused at its type's line, with no line of the text, so the test engine gives it
  the exit value of a refused file, 2, and not 1; to settle.
- A number with no `digits` takes a point and digits after it wherever it is (a whole
  number of the corpus included), and its places are then checked, as before; it takes a
  minus first even when its range has no number below 0, and the range then refuses it.
- A character's class is ASCII only: Letter is A to Z and a to z, so a station name with
  an accented letter does not read until characters are Unicode (3.5).
- The seam check reads counts loosely (5.7 item 27), and follows a walk through at most 8
  types inside each other. A type that uses itself in its own text is neither read nor
  refused yet: its reading waits on itself.
- Every type with a text is a place reading can start, so a seam at the end of a type is
  checked against the end of the text as well as against every place the type is used.
- The person said that `"hi" | "hire"` should be accepted, and that strings put together
  that cannot be told apart should not. Taking the member that reads furthest is Claude's
  way to read a choice so, and the seam check refuses every choice where it could read
  wrong. It tries every member of a choice, so a choice takes a little more work to read.
- In a list, a choice whose members read the same text is refused twice at its line, by
  both rules, since the walk after it goes on into the next item.

## 8. Later

Nothing here is in version 1. "After the GUI" waits until the GUI works; "later" has no time
set; "not decided" still needs a decision on what it should be.

Forms and data:

- HTTP framing, the driving example for networking: a body framed by its Content-Length, and
  chunks with sizes in hex. It left version 1 on 25 November, since carriage returns are
  refused, and needs them back in input texts, with the names `Return` and `Character`, `base`
  after a text position, and a list's count taken from a field read before it. Later. The
  example is at commit 0c1f420 (examples/http_framing.etale).
- Types that hold each other, for JSON, XML and bracketed expressions. Later. Needs the
  positive-only rule (3.7) and a rule that a type reads at least one character before coming
  back to itself (about the engine finishing, not about meaning), and an exception to names
  before use, preferably only where the later type uses the earlier one in return. Neither
  changes the frozen core.
- Unicode (3.5), character ranges such as `"A".."Z"`, exact fractions, binary64, bytes and
  binary files (including bytes as a second shape on a record), text operations
  (case-insensitive compare, join, split, search, replace), sorting, and lookups by a text key
  or a unique key without a full scan. Later.
- Type intersection, one text read as two types at once. Not decided.
- Reachability: the rule loop can work it out, but no form lets a file state it. Not decided.
- Reading a list from its last item, and the levels of isomorphism. Not decided.

Reuse and organizing code:

- Types that take a type ("a ledger over any Money"), together with abstract theories and
  models: a sort would be a starred field whose value is a type, and a model the call that
  fills it in; its claims need step proofs, since there are no values to try. The 23 October
  rule that a model's link to its theory is a data text stands for then. Later.
- A case table passed as a value, a list given to a call, imports, private names, a library
  file, packages, and citing claims across files. Later.

Proofs and correctness:

- Proof search; rewriting and reasoning by equality (with theories); machine-made tests
  (every short text, random texts, print then read); which facts still hold as a text grows.
  Later.
- Intent tools: witnesses and near misses, a plain-language read-back, examples kept in the
  file, what changed in meaning on each edit, refusals for unrelated units, the interview to
  completion, the goal graph, and assumptions retracted by version. Later.
- The proof player, proof traces, the Claims view, and "can" and "can't" for each case of a
  type. After the GUI.
- Export to Lean. Not decided: Etale's meaning is now written in Etale, in the rule files.

Costs, limits and speed:

- Costs. The Gleam checker reported each record's worst case in list counts, and a type could
  promise `cost <= ...`, refused when broken. Whether to carry the report and the promise,
  whether costs become exact step counts, and whether costs per version are still wanted.
  Later.
- Limits worked out before reading input from strangers (size, depth). Later; version 1 has
  the step budget and fixed memory.
- A speed target. Not decided; phase 2 measures speed, and looking facts up by their first
  word is the first fix if it is slow.
- A compiled runner (route B, kernel.etale, wasm.etale, an x86 backend, the speed ideas taken
  from Zig): it would be a tool whose results the engine checks. Not decided.
- Caching checks by hash, possible because every run gives the same result. Later.

Running:

- Reading files other than the input, reading a text as it grows, clock and randomness (each
  needs a decision on how it stays checkable), and the engine as a library other programs call.
  Later.
- Execution: event logs, events in, an outbox of messages out. Later.
- The engine beyond 32-bit x86 Linux (a browser, a phone); GPU; hard real time. Later.

Tools:

- fmt, one layout for every file. After the milestone.
- Commands: check a folder, bundle a project, run with a trace, print a type's code. Before
  the GUI, the one exception to the GUI items.
- The graph command (SVG) and the sequents printout. After the GUI.
- Editor support, a trace or debugger, a REPL, a profiler, CI, a package registry, a docs
  generator, and a tool that updates files when the forms change. Later.

The GUI and workspace, after the GUI works:

- The display and graph view; the AI pane, for any model, local or hosted, with a generic key
  and a toggle to send the language or a subset.
- The canvas workspace: Code and Types views, file colours, search, back and forward, data
  panes; the glass skin, puzzle panes, Claims view and alluvial diagrams; the version grid and
  a phone layout; the GitHub Pages site and playground.
- AI beyond the pane: proposals checked before anyone sees them, generalizing two types
  without AI, and a live agent.
- For people who don't program: a fixed English reading and a fixed picture for each form,
  and writing by edge cases.

Projects and versions:

- Projects with folders as scope; versions as hashes, cached checks, locks and packages;
  growing texts ("verified up to here"). Later.

The larger goals:

- The Etale machine; a network of proof machines in which every message carries a proof its
  receiver checks; graph union; finding versions by hash; provenance by physical links;
  hash-based signatures. Later.
- Other languages: their values checked at boundaries, and the checker as a library. Later.

Decided against: confidentiality (proven physical paths are preferred to encryption);
warnings (every check refuses); grapheme clusters in the engine.

## 9. Tried and retired

Not to come back unless the person asks.

- The Gleam host, its checker and prover, the canvas workspace and the site (to 16 November):
  retired so Etale needs no outside language. At commit bacec75.
- The brace forms (`Name {Type}`, `value:`, `if:`, `{Needs}`, `{Claims}`), optional fields
  (replaced by unions, 19 November), language.etale reading itself through engine/seed.json,
  and the JavaScript engine (to 19 November). At commit ca81f1e.
- Route B (compile.etale, Etale to a small stack machine), kernel.etale, wasm.etale and the
  x86 backend plan (16 to 19 November): off the path since 24 November (section 8).
- Lean for Etale's bounds and meaning: replaced on 19 November by Etale's meaning in Etale.
- GNU Mes and its C compiler in the chain (24 November): replaced on 25 November by the
  engine in assembly.
- Comments, with the Simplified Technical English writing rules (11 November): refused since
  24 November. The plain-English sentences live in section 6.
- Chains with `otherwise`, where a lower line wins (23 November); the walk
  `train on_time_up_to stop` (replaced by a filter, 24 November); case tables outside their
  types, context paths such as `Train.max_delay`, a range ending at a worked-out field
  (`day: 1..days_in_month`), a list given to a call, abstract theories and models in version
  1, and the 20-line and 100-character limits (all replaced on 25 November).

## 10. The repo, and how work is done

The repo holds:

- README.md: what is here.
- PLAN.md: this plan.
- examples/: the eight example files, version 1's definition. The rule files read every line
  of them as its form and check their names (5.7).
- tests/: section 6's texts, a file for each of its mistakes, and test_list.txt with every
  verdict (phase 0), and below them the mistakes written for the rule files' own checks
  (phase 2). The test engine runs the list, and from 3 December every verdict in it passes.
- rules/: Etale's rule files (phase 2, 5.7), limits.etale among them.
- test_engine/: the test engine (phase 1, 5.6), small_scheme.sld, and in tests/ its own
  tests and test list. It is deleted after phase 5.
- LICENSE.

All work is on main, from 25 November; the old branches kernel and minimal are fully inside
it. Each phase adds its own files: tests/ beside the examples (phase 0), the test engine
(phase 1, deleted after phase 5), the rule files (phase 2), the pinned seed sources and build script (phase 3), and
the engine's assembly (phase 4). Few folders, each named for what it holds.

Older work is in this branch's history:

- bacec75: the Gleam host, as on 16 November.
- ca81f1e: the JavaScript engine and every file in the old forms, as on 25 November.

How work is done:

- Commits are authored as Ian Ward (28372885+ianjward@users.noreply.github.com), with no
  Claude author, no signing key, and no Co-Authored-By or Claude-Session lines.
- Before writing any Etale, read examples/. Never invent a form: when the forms cannot say
  something, say so and ask. Anything in the examples that looks wrong goes to the person as a
  question, not a change.
- Once the engine runs, try a form on real input before asking about it.
- From the first working check on, a doc shows an Etale example only if the engine accepts it.
- Docs are in plain words, in the style of the examples: no symbols such as turnstiles or
  Greek letters, no codes for decisions (say what was decided), and whole-word names in code.
- The claude.ai project holds a copy of this plan and of the examples. The repo is the master
  copy, and the project is updated with it. The project's 92 older docs (16 October to
  25 November) were deleted on 25 November; what was still in force is in this plan.
- Each chat ends by saying whether it needs to be kept: anything decided only in the chat goes
  into this plan first.

## Sources

- stage0-posix: https://github.com/oriansj/stage0-posix
- live-bootstrap and builder-hex0: https://github.com/fosslinux/live-bootstrap
- Chibi-Scheme: https://github.com/ashinn/chibi-scheme
- Zig's bootstrap, bootstrap.c: https://github.com/ziglang/zig/blob/master/bootstrap.c
- Go's bootstrap versions: https://go.dev/doc/install/source
- mrustc: https://github.com/thepowersgang/mrustc
- wisp (SRFI 119): https://srfi.schemers.org/srfi-119/srfi-119.html
- Fisher and Bezem, Skolem Machines and Geometric Logic: http://dx.doi.org/10.1007/978-3-540-75292-9_14
- Metamath: https://us.metamath.org/
