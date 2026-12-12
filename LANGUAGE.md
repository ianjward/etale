# Etale version 1: the language

Sections 3 and 4 of the plan: the forms of version 1, what they mean, how claims are proved
and what is checked, and the frozen core every form is sugar for. What each example must
accept and refuse is in tests/README.md (section 6). PLAN.md is the plan's core and says
which file holds each section.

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
  `impossible:` does. In version 1 files only claim types use it; language.etale uses it too.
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
  line in a type; at most 100 characters in a line, so a call with long names still fits on
  one line, and indentation 3 steps deep. A file may hold any number of types, so that
  Etale's rules are one file, language.etale, that builds up in order, and a name any number
  of words, so a name can say in full what it means, as Max_Characters_In_A_Line does (all
  three decided 8 December).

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
- Alphabetical is built in (chosen 25 November) and written in language.etale, since no form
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

How the code is written (the forms parts of language.etale, 5.7):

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
- No bare ranges or choices on parts (decided 11 December): every part, starred or read from
  a text, is typed by a name, as in `year: Year` with `Year: 0..9999` above it, so the plain
  way to write a part is a type that says what it is. `places` goes on the named line, as in
  `Price: 0..9999.99 places 2`. A field worked out by cases or a calculation keeps its range
  or choice, and so do a list's count and a range in a fact. Not yet true on 11 December:
  the examples, the tests that copy them and language.etale still give parts bare ranges and
  choices (section 2).
- At most three starred fields in a type.
- A list item cannot be the empty text.

Values (the values parts, using induction for claims about whole lists):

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

Case tables (the case tables parts):

- A case's value outside its field's range.
- An output of a case table that no input produces.
- A case that can never be reached.

Texts (the texts parts):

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
- A type with exactly the same texts as another. This covers one-line ranges and choices too,
  so two lines that give the same values are refused; names that share values go on one line
  (section 8).
- A printed text that does not read back to the same value in exactly one way.
- Without nesting, a type's texts are built from unions, sequences and lists of simpler
  types, so these checks can be exact.

How refusals are reported:

- The engine reports every refusal it can, not only the first. Every type that does not use
  a refused type is still checked; a type that uses one is skipped, not refused again.
- Each refusal names its rule and its line. For a refused text, it also gives the character
  where reading stopped.
- A refusal also shows the values that break its rule, where its rule names them: the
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

How the core is written (chosen 25 November): the rules are written in a small part of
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
the rules define the loop on top of such calls. A call to itself carries back only a fixed
answer such as True or False; handing back a value would need a case whose value is another
field, which version 1 does not have, so that is decided if a rule needs it. The file
being checked comes in as built-in types, as Letter and Digit are built in (5.3).

New forms come only as rules that rewrite them into these five. The engine never grows,
and the chain stays one step: Rust is built from source one release after another, and Go
pins an old version, but here the pin is total.

The core is checked (decided 4 December). The whole project is built from a checked core:
nothing is trusted because someone is expected to read it.

1. The engine: small enough to read in full, and checked by a second engine giving the same
   verdict on every file (phase 5). Its reader refuses any form outside the core's part.
2. The core rules: the first part of language.etale, the core's part of Etale written in
   Etale: its forms, its limits and its names. They check the whole of language.etale,
   themselves included. They are the only Etale not checked by other Etale, so they are kept
   small.
3. Version 1's rules: the rest of language.etale, built on the core rules and checked by
   them, and each of their checks has a test in tests/ that makes it fire.
4. Version 1 files: checked by version 1's rules.

What "checked" means for now: language.etale keeps to the core's forms and limits, and every
check is shown to fire by a test. Claims proved by the engine that a check refuses exactly
what it should are an open question (7.9).

The core's part keeps every check of 3.4 and every check of 3.9 on how code is written,
among them at most three starred fields in a type, except where it differs from version 1
on purpose: the two differences above. A call's inputs are names or paths, as in version 1:
a quoted text or a number is named as a constant first (`Colon: ":"`, then `class: Colon`)
(decided 4 December). One-line definitions, calculations, `wrap_at` and starred parts with a
range are version 1 forms, so the core keeps them with version 1's limits. Not yet true on
4 December: no core rules exist, and language.etale does not yet keep to this (7.9).

## Sources

- wisp (SRFI 119): https://srfi.schemers.org/srfi-119/srfi-119.html
- Fisher and Bezem, Skolem Machines and Geometric Logic: http://dx.doi.org/10.1007/978-3-540-75292-9_14
- Metamath: https://us.metamath.org/
