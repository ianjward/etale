# Etale: open questions, later work, and what was retired

Sections 7, 8 and 9 of the plan. PLAN.md is the plan's core and says which file holds each
section.

## 7. Open questions

The forms and names quoted in 7.2 to 7.10 are those before the one scheme of 15 December:
`given` lines, `digits`, `places`, numbered lines, round brackets for lists, and the older
names in binary_conversion (Quotient_Not_Bigger, `quotient`, `remainder`, `multiple`,
`divisor`) and Time (`hour_minutes`, `minutes`). The examples, the tests and language.etale's
reading of them use the new forms; language.etale's own lines keep the old ones until they
move (PLAN.md, section 2).

### 7.1 Before phase 1

Phase 1 is done (5.6). All settled on 25 November: the test engine (5.4); how the core is written, and how a rule
refers to itself (section 4); what the rules see, and which rules check a file
(5.3); one step budget (3.10); and rules before atoms (5.3).

### 7.2 Found when the docs were joined (25 November)

Each was a place where two decided things disagree, or a form was missing. All are settled.

1. Settled: carriage returns. The character decision refused a carriage return, but the HTTP
   example read texts with them. The person chose to keep carriage returns refused everywhere,
   so the HTTP example left version 1 (25 November), and with it `Return`, `Character`, `base`
   and a count taken from a field (section 8). Since 17 December an input text may hold any
   ASCII character, a carriage return included; a type still needs a way to name it (3.5).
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
- Settled (15 December): in a filter, `Stop.station` could name the list's item or the type
  the line is in, and could mean either if a type ever filtered a list of its own type. The
  item is now `each`, so a type's name is only ever the value the line is in.
- Settled (the person, 22 December): `min` and `last` stay, as the partners of `max` and `first`,
  though no example uses them (LANGUAGE.md 3.1).
- Settled for the scheme of 7.11 (15 December): a number's width is a `text_length:` line
  under its named type, so a text position never takes it.
- Whether a second text, such as `text_european`, also reads, or only prints. Version 1 only
  prints it.
- Rounding to a unit that is not a place, such as 0.05, is written in two fields for now: a
  count of the unit (`twentieths: price / Five_Cents places 0`), then the count times the
  unit (`price_shown: twentieths * Five_Cents`). Whether it earns a word is open.
- The blank-line hint. When a file was refused with no count to name, the JavaScript engine
  named the first line that did not read, then tried a blank line above it and said whether
  the file then read (commit 535871c, 18 November). Whether the new engine gives such a hint
  is not decided.
- How the command line names the type a text is read as, and a second text such as
  `text_european` to print with. The test list names both; 3.10 does not say. The test engine
  takes them as `check FILE TYPE TEXT print NAME` (26 November, 5.6), so the test list's
  printed line runs; what the engine in assembly takes is still open.
- How a call is given from outside, so that binary_conversion's 6 can be a test: it has only
  a starred part and no text. A call takes no plain number, so a file would name the 6 first, `Six: 6`,
  and then write `Six_In_Binary: Binary_Conversion(number_to_convert: Six)`. The rules accept a call as a
  one-line name, and LANGUAGE.md 3.4 allows for it, but no file uses one and 3.2 does not list it. So by
  3.1 it is not in version 1, until the person says so.
- The test list's shape is written in plain words in section 6. Claude's suggestion, not
  chosen: write it as an Etale type, so the engine checks the list as well. Its lines have
  three shapes, so it needs a choice of record types read from a text, which no example uses.

### 7.4 Found in phase 1 (26 November)

Each needed an answer by phase 2. Three were answered on 26 November with Claude's defaults
(5.3), and the fourth on 2 December, all to change at review.

- Answered on 2 December: skipping a type that uses a refused type (3.9). Nothing may depend
  on whether a refusal happened (3.7), so the skip is not a rule but part of how the engine
  reports: a rule records which definition names which, and the engine leaves out a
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
  `until previous.quotient is 0`. The rules take `>` as the opposite of `is`, as that
  example does; `>=` as the opposite of `<`, `>` of `<=`, `<=` of `>` and `<` of `>=`; and
  `divisible_by` and `not_divisible_by` as each other's. LANGUAGE.md 4.3 has it in full since
  22 December: the opposite of `is` is less, or more. So from 23 December `> 0` is enough only
  where the next item is made from that number and asks for one that is not below 0 (3.8).
- What a half may have. In a half, the parts other than the one standing for `previous`
  have no given lines, so a half cannot prove less than the whole claim needs, and the
  half's part named like the whole claim's (`binary`) is taken to be of the same type.
- A citation of a claim shown by induction is allowed, since it is proved; one of a claim
  tried on values is refused (3.8).
- A claim with no steps is either tried on every value or shown by induction, and is
  refused otherwise.
- A fact in a claim that starts with a name that is none of the claim's parts or fields,
  such as `Stop.status`, does not follow.
- Where the rules of language.etale can still miss: a claim tried on every value whose types have
  lists or texts in them is not refused. checks/etale-checks.py, which checks claims in any file since
  23 December, refuses it, since it can not be tried.

### 7.8 Found with lazy reading and seams (3 December)

The person decided lazy reading, the refusal where reading stops, the seams, the new station
names (3 December); the rest is Claude's reading, to change at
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

### 7.9 Found when the core was found unchecked (4 December)

The person decided that the whole project is built from a checked core (section 4); the
counts below are from the rules as they stood that day.

- Nothing checks language.etale against the core's part yet: only the limits of 3.4 are run
  on them (the test engine's own tests), and the test engine refuses what it cannot read.
  The 3.9 checks, such as at most three starred fields, are run only on version 1 files.
- Settled 4 December: calls with a quoted text or a number as an input (322 of them) are
  changed to name the value as a constant first, as version 1 does. One-line definitions
  (197 lines), calculations in fields (151), `wrap_at` (12 parts) and starred parts with a
  range are version 1 forms, kept with version 1's limits (section 4).
- Types with four starred fields, past the limit of three: State_Table_Entry and
  Last_State_Table_Entry in the reading part, and Gap_Walk, Input_Range, Instance, Trial,
  Statement, Digit_Run, Fraction_Run, List_Through, Join_Walk, List_Print, Through and Seam. 254 calls give more than three
  inputs.
- Checks with no test that makes them fire: at most three starred fields is one (tests/README.md
  says it was tried on a file of its own, which is not in tests/). The rest are not yet
  counted.
- Whether the core rules also carry claims, proved by the engine, that each check refuses
  exactly what it should. That needs claims about the rules themselves; for now "checked"
  means keeping to the core's forms and limits, with a test for every check.

### 7.10 Found while naming parts (11 December)

- A type that asks for its partners. A limit that depends on other fields, such as a day that
  must fit its month and year, could live in a type of its own whose starred fields are those
  partners: a Day_Of_Month with starred `year` and `month`, its `day` typed by a name, and the
  limit in an impossible block. A record would make one with a call, as in
  `Day_Of_Month(year: year, month: month)`. The limit then has one home, and the record says
  which fields it pairs. Liked on 11 December, not decided. No example yet makes a single field
  with a call and reads the rest of it from the text: Trip and Bank_Account do that only inside
  loops. Since 21 December dates.etale limits its day with a named type for each kind of month
  instead (LANGUAGE.md 3.2), so no example needs this. From 23 December such a part is refused
  (LANGUAGE.md 3.4), until an example brings it in and it may stand on the `text:` line.

### 7.11 One scheme for every line (14 and 15 December)

From 15 December version 1's lines follow one scheme: every line is a head, a colon, then
its entries, and the lines under a head limit it in the same shape (LANGUAGE.md 3.3). The
examples and LANGUAGE.md use it; the tests and language.etale catch up later (PLAN.md).
Names that share values, on one head joined by `|`, are later work (section 8). Still open:

- Whether `text_length:` also fixes the width of a number with places, so a length of 7
  writes 12.5 as 0012.50. No example gives a number with places a `text_length:`.
- Whether a file is refused when a worked-out value might fall outside its `in:` range (LANGUAGE.md 3.9). For now the
  text is refused, as at a `where:` line, and no proof needs more. The rules could show that the value stays inside:
  `average_delay` does because an average is between the least and the most of its items, and a product or a quotient
  because of the least and the most of its two sides (LANGUAGE.md 4.6). Claude's estimate: about 125 lines more in
  language_new.etale. Suggested: leave it, since whoever wants a text never refused there can write a range with no
  high end.
- The 245 fields of language.etale named with words that 3.6 reserves (7.12) would each start
  a line the way the head word does: `claim: Claim_Item` reads like a claim. They need other
  names before language.etale moves to the scheme.
- Claude's choices in the examples, to change at review (15 December): the names given to
  parts and lists, such as Year, Delay_Minutes, Train_Kind, Max_Delay_Minutes, Balance,
  Positive_Number, Line_Code_Digits and Name_Characters, and `due_plus_delay` before the
  timetable's `arrives`; a blank line around a one-line
  definition with lines under it; and a list's `count:` line first among the lines under it.

### 7.12 Found on 15 December

- Reading caps a number at 1,000 digits, and LANGUAGE.md does not say so. language.etale
  reads a number with no `digits` up to `Max_Count_For_An_Open_Range` (1,000) digits, and
  tells a number with `digits` from one without by whether its limit is below 1,000. So
  `digits 1000` is read as a number with no set width, which takes a point; `digits 1001` or
  more never ends, so the text does not read; and nothing refuses such a `digits`. The fix is
  a refusal for a width of 1,000 or more, or a mark for "no set width" that is not a number.
  Version 1 has `text_length:` in place of `digits` from 15 December, and reading it will
  need the same fix.
- language.etale names 245 fields with words that 3.6 reserves: `count` 52, `first` 48,
  `last` 38, `step` 33, `claim` 31, `text` 16, `until` 6, `unique` 4, `in` 4, `is` 4,
  `where` 2, `sum` 2, `min` 2, `max` 2 and `previous` 1 (counted again on 15 December against
  3.6's words as they are now, with `step` and without `wrap_at`). Nothing checks it, since
  the core rules are not written yet (7.9).

### 7.13 Found on 21 December

With cases as named types (LANGUAGE.md 3.2):

- Settled (the person, 22 December): True, False and two facts on one `impossible:` line left
  version 1, since no file uses them (section 9).
- Only the side of a case that is needed is written, so a case left out is not always noticed.
  A case table without the rule of 400 gave 2000 no answer, and was refused. Now 2000 would
  only stop being a leap year. A text, as 2000-02-29 is in tests/, or a claim has to catch it.
- No kind of step takes a value that is one of several named types and rules out all but one,
  so February_2023 has no steps and is tried on its days.
- `in` a type now carries every case, and nothing checks it yet. The older rules do not take
  `in` a range named by a constant either (PLAN.md, section 2).

With the base (LANGUAGE.md 4.1):

- Settled (the person, 22 December): a walk through a file's lines is a list, whose items are
  found by their number (LANGUAGE.md 3.7). language.etale walks with types that call themselves
  instead, which go when language_new.etale takes its place.
- Settled (the person, 22 December): a name given twice is refused, since a name is one thing
  wherever it is used (LANGUAGE.md 3.4).
- Settled (the person, 23 December): numbers are built from digits, by counting up (LANGUAGE.md 4.7).
  The person chose it over four other ways, each tried on a copy: a number as a text of as many 1s, or
  of another mark, with its digits as a short way to write it; numbers compared and added column by
  column, as on paper, tried only for `<`; and numbers given by the engine, with only the step from a digit
  to its number written. With 1s it is about 40 lines shorter, but `"11"` would be two as 1s and eleven as
  digits.
- Left of it, so far only in words, and wanted once the checks on values need them. Suggested by Claude:
  - `*` with a number below 0: multiply without the minuses, and the product is below 0 when just one of
    the two is. With a point: multiply without the points, and the product has as many places as both
    together.
  - `/` with a number below 0: as for `*`. `a % b` with an a below 0: add b to it until it is not below 0.
    A minus on b changes nothing there. With a point, `/` and `%` count both numbers in the same place first,
    so 7.5 / 2.5 is 75 / 25.
  - Rounding, as LANGUAGE.md 4.7 says it for 13 / 3.
- Settled (23 December): Alphabetical is a type in language_new.etale (LANGUAGE.md 4.8), so nothing is
  built in but the characters. Claude's reading, to change at review: `[`, `_` and the four other
  characters whose codes lie between Z and a come after the letters.

### 7.14 Found on 22 December

With the table of opposites (LANGUAGE.md 4.3):

- Settled (the person, 22 December): train.etale keeps On_Time_Stop and Every_Stop_Has_A_Kind.
  The filter late_stops no longer needs them to know which stops to leave out, but the claim
  notices a gap, such as a Late_Stop from 3 minutes, which leaves a stop 2 minutes late with no
  kind (tests/README.md).

### 7.15 Found on 22 December, with the checks on names

- Settled (the person, 22 December): in Etale's own checks, an item of a list may be made from any
  item before it, found by its number, and not only from `previous` (LANGUAGE.md 3.7). Four rules
  on names rest on it, since what a name holds can take any number of steps to find: a path names
  a part every value there has, `unique:` and `ordered_by:` name parts of the list's items, a call
  gives its type's starred parts, and a step's call the parts of its claim.

  Tried beside it, with the same answers: a loop down the file's lines. It is longer, and needs a
  list given to a call (section 8) and a part that joins two lists (below).

  No program needs to look past `previous` so far. A log of several programs at once, where each
  line needs the last line above it about the same program, is read with a second pass
  (programs/programs_log.etale): once the log is read, a loop makes one check for each line, and
  the check keeps the lines whose `start_line` is less. What it costs is the refusal, which names
  the log's first line and not the line at fault.
- What the checks on names still let through:
  - A part of its own type whose `<` line compares something other than the two numbers. Its walk
    might never end.
  - `start_line` and `end_line` of a number that was worked out, which starts on no line.
- Settled (the person, 23 December): one of Etale's own rules may list everything in the file that fits a
  type, `found: [Part_Looked_Up]`, and count it (LANGUAGE.md 3.7). So a path is refused wherever the walk finds
  nothing that it leads to, and a form that the walk leaves out can not get past the rule on paths.
- Settled (the person, 23 December): a part may join lists, as
  `name_lines: [block.name_lines, later_blocks.name_lines]` does in Etale_File (LANGUAGE.md 3.3). A
  file's first block, a call's first input and the first entry in square brackets are each read apart
  from the ones after them, and a rule on all of them is now written once.

### 7.16 Found on 22 December, with the proof viewer and programs/

- Open: may a step use that a filter keeps no item? In train.etale, Train's
  `where: [too_late_stops].count is 0` says that no late stop is later than its train allows. So this
  claim is true, and without that line it would be false:

  ```
  Late_Stop_Is_Allowed:
    train: Train
    stop: Stop
      where: stop in [train.late_stops]
    claim: stop.delay_minutes <= train.max_delay_minutes
      step: [train.too_late_stops].count is 0
  ```

  The step follows, since every value has the facts on its type's own `where:` lines (LANGUAGE.md 3.8,
  settled by the person, 23 December). The claim needs one more kind of step: when a filter with one
  `where:` line keeps no item, each item it looked at has the opposite of that line's fact (4.3).
  Suggested by Claude. LANGUAGE.md 3.8 adds a kind of step when an example needs it, so it would come in
  with this claim in train.etale.
- Claude's readings, which programs/programs_log.etale rests on, to change at review: a type with
  a `text:` may also have a loop that is not in that text, as Programs_Log has `checks`; and a
  quoted text may stand before `in`, as in `"ready" in [each.states_here]`. The examples, the
  other programs and language_new.etale have neither.

### 7.17 Found on 22 December, with files made to get past the checks

- Settled (the person, 23 December): a list, a type or a claim never rests on itself, and `each` and
  `previous` stand only where they mean something (LANGUAGE.md 3.4 and 3.6). Eleven files that got
  past the checks are refused now, and so are eight more like them; the mistakes listed in
  tests/README.md hold one of each kind.
- A local model can look for more, for a night at a time: checks/etale-overnight.py.

### 7.18 Found on 23 December, with the proofs

Trying to prove what the checks were only tested for (LANGUAGE.md 4.6) found that a value could come from
nowhere in more than ten ways, that `is` had two meanings, and that two number rules were false. Those
are mended. These are for the person:

- Settled (the person, 23 December): where two names differ only in capitals, the capital comes first,
  as in OSLO, Oslo, oslo. So two different names never tie, which two proofs in LANGUAGE.md 4.6 need.
- A loop with `until:` whose `count:` has no top, as in programs/programs_log.etale, may never end.
  Only the step budget stops it. Suggested: such a loop needs a top, as binary_conversion's `1..64`
  is, or later a proof that it ends. The types for numbers have no such loop: a fact there says how long a
  list is, and LANGUAGE.md 4.7 proves that there is one that long.
- What each form is short for is a table in English (LANGUAGE.md 4.3), so that a form is geometric is
  still somebody's word. Suggested: write it in Etale, beside the form, and have it fit a small type
  for the base, in which a name is defined only as a name, a quoted text, a choice or square brackets,
  and a fact is only `is` or `in`. Then a form that says "not" could not be added, since there would
  be nothing for it to be short for.
- Settled (the person, 23 December): a type's name starts with a capital letter and a part's name with a
  small one (LANGUAGE.md 3.4). Files that got past the checks before and are refused now: `kind in line`,
  with a part after `in`; a star on a copy, `divided_by*: number`; and a `where:` line under a copy.
- Settled before (25 November, LANGUAGE.md 3.9): a claim whose `where:` facts no value can have, such as
  a train that is both fast and slow, is refused. Nothing checks it yet.
- Settled (the person, 23 December): no new form says "there is" on a `claim:` line. `count in 1..` says
  that there is at least one, so a rule looks for something in a list and counts what it finds, as
  Every_Use_Defined does with the lines above that give a name. Where the file holds no such list, as
  with the reasons for a claim's step, the rule lists everything that fits a type (7.15).
- Another way for order not to matter. LANGUAGE.md 4.6 lets in only one of the orders of a list, with
  `unique:` and `ordered_by:`. Geometric logic can also say that two lists are the same whenever each has
  the items of the other (S. Vickers, Issues of logic, algebra and topology in ontology, 2008, section
  5.1: https://sjvickers.github.io/Ontology.pdf). Then a set is no longer a text, and each type that uses
  one has to show that it cannot tell the orders apart. Keeping the order costs nothing in what rules can
  say: on a text whose places are in order, rules with no "not" decide all that can be decided in
  polynomial time (Papadimitriou, 1985; proved in the appendix of https://arxiv.org/pdf/1907.09820).
- Settled (the person, 23 December): numbers from digits came before these rules (7.13). Claude had said
  that the seven number rules of 3.8 would then become claims that a step cites. Tried, that is worse: in
  binary_conversion.etale the step `division.number_without_left_over <= division.number` would be a line
  of 114 characters, past the limit of 100, that no longer shows the fact. So they stay kinds of step, each
  with its proof in LANGUAGE.md 4.7.

### 7.19 Found on 23 and 24 December, with the rules on values

- Until then nothing checked a value but its name: 28 wrong files, such as a station plus a number, an average of no
  stops, a day of 0 hours as a divisor and a network given where a station is asked for, all got past the rules. All
  of them are refused now (LANGUAGE.md 4.6).
- Claude's readings, to change at review:
  - A divisor has to be above 0, and not only other than 0 (LANGUAGE.md 3.9).
  - A reason that LANGUAGE.md 4.6 does not list has to be written as a `where:` line of the type. So
    `total / count_of_late_stops` asks for `where: [late_stops].count in 1..` in the type, or in a named type.
  - `.min` and `.max` give an item of the list, so the smallest of some stations is a station.
  - Only a calculation has an `in:` line. A copy, `shown: average_delay` with `in: 0..120` under it, was allowed before,
    and is refused now, since nothing but a calculation gives a number places that it did not have.
  - A call to a choice of named types is tried for every value that the type's stars may have, and not only for what
    this call gives. So a gap is refused at the first line that calls the type. The types of such a choice may work out
    their value each in its own way, with a `where:` line of its own that says when: a Small_Fee and a Large_Fee.
- What the reasons leave out, so that a `where:` line has to say it, until a file needs one:
  - A number with a point fits a star when it comes from the star's own type, or a line puts it in the star's very
    range. So a price of 0.00..99.99 does not fit 0.00..9999.99 by itself: that takes a rule that counts places.
  - A difference has a least number only where what is left over is taken away, and a sum of a list has none.
  - A text of one type does not fit a star of another, also where each text of the one is a text of the other, as each
    Letter is a Text.
- Not checked yet, and used by no proof: a `where:` line of a type that never refuses (LANGUAGE.md 3.9).

## 8. Later

Nothing here is in version 1. "After the GUI" waits until the GUI works; "later" has no time
set; "not decided" still needs a decision on what it should be.

Forms and data:

- HTTP framing, the driving example for networking: a body framed by its Content-Length, and
  chunks with sizes in hex. It left version 1 on 25 November, since carriage returns were
  refused. Input texts may hold them again (17 December), so it needs a way to name one
  (LANGUAGE.md 3.5), with the names `Return` and `Character`, `base`
  after a text position, and a list's count taken from a field read before it. Later. The
  example is at commit 0c1f420 (examples/http_framing.etale).
- Types that hold each other, for JSON, XML and bracketed expressions. Later. Needs the
  positive-only rule (3.7) and a rule that a type reads at least one character before coming
  back to itself (about the engine finishing, not about meaning), and an exception to names
  before use, preferably only where the later type uses the earlier one in return. The
  exception would change the base, where only `[ ]` repeats (LANGUAGE.md 4.1).
- Unicode (3.5), character ranges such as `"A".."Z"`, exact fractions, binary64, bytes and
  binary files (including bytes as a second shape on a record), text operations
  (case-insensitive compare, join, split, search, replace), sorting, and lookups by a text key
  or a unique key without a full scan. Later.
- Type intersection, one text read as two types at once. Not decided.
- Reachability: the rule loop can work it out, but no form lets a file state it. Not decided.
- Reading a list from its last item, and the levels of isomorphism. Not decided.
- Names that share values (decided 11 December). Types with the same values go on one line,
  their names joined by `|`, at most 7, as in `Minute|Second: 0..59`. The names are one type:
  a value goes wherever it fits, as now, and the check that refuses a type with exactly the
  same texts as another does not apply between them. Past 7, a line whose definition is only
  a type's name gives more names for that type, as in `Volume|Storage_Used: Percent`. It may
  name only a type whose own line holds the values, and only once that line has 7 names, so
  each set of names is written one way; a further line likewise waits until the one before it
  has 7 (Claude's reading, to change at review). Names always come before the colon, never
  `0..59: Minute | Second`, and are never indented under a line. Enters version 1 when an
  example needs it.
- A built-in name for the quote character (decided 15 December). A quoted text ends at the
  next quote, so no quoted text can hold a quote, just as none can hold a newline. The quote is
  named `Quote`, as the newline is named `Newline`, so a text position or a choice of
  characters can name it. No version 1 form reads a quote yet, as none reads a tab (3.5). The
  name is Claude's choice, to change at review. Enters version 1 when an example needs it.

Reuse and organizing code:

- Types that take a type ("a ledger over any Money"), together with abstract theories and
  models: a sort would be a starred field whose value is a type, and a model the call that
  fills it in; its claims need step proofs, since there are no values to try. The 23 October
  rule that a model's link to its theory is a data text stands for then. Later.
- A list given to a call, imports, private names, a library file, packages, and citing claims
  across files. Later.

Proofs and correctness:

- Proof search; rewriting and reasoning by equality (with theories); machine-made tests
  (every short text, random texts, print then read); which facts still hold as a text grows.
  Later.
- Intent tools: witnesses and near misses, a plain-language read-back, examples kept in the
  file, what changed in meaning on each edit, refusals for unrelated units, the interview to
  completion, the goal graph, and assumptions retracted by version. Later.
- The proof player, proof traces, the Claims view, and "can" and "can't" for each case of a
  type. After the GUI.
- Export to Lean. Not decided: Etale's meaning is now written in Etale, in language.etale.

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

Decided against: confidentiality (proven physical paths are preferred to encryption); warnings
(every check refuses); grapheme clusters in the engine; ranges written as `0_to_59`
(11 December: it changes no meaning, every range would change, and `to` is already a field
name); limits declared on types and applied to every record whose fields include those types
(11 December: a record's limits would come from lines it never names, where a type that asks
for its partners, 7.10, keeps a limit in one place); a list marked by `(s)` after its type,
which reads as a call (`Leg(s)` above `Leg(from: start, network: network)`), or by `*` after
its name, which already marks a starred input (14 December, 7.11); and a number's width written
as zeros in its range (`Month: 01..12`), or one `shape:` word for its width and its places,
since zeros in front never change a value and places do (15 December, 7.11); and square
brackets for a call (`Leg[from: start, network: network]`), since a call's inputs are named,
not in order, and it would look like the list `[Leg]` above it (15 December, 7.11); and a way
to write a quote inside a quoted text (15 December: the quote has a built-in name instead, as
the newline has).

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
- Case tables, a field's values listed under it, each with the facts that give it, as in
  `"late": delay_minutes in 2..9` (to 21 December): replaced by named types. At commit a114d14.
- `impossible:` and a fact that no value of a type has, as in `impossible: balance_after < 0` (25 November
  to 23 December): replaced by a `where:` line of the type with the opposite fact, since every fact has
  one. The language before it said the same as a need, `{Needs} (day <= month_length.days)`. At commit
  79cf1bf.
- True and False as the values of a field, and two facts on one `impossible:` line, joined by a
  comma (to 22 December): no file used them once cases became named types. At commit 7a8ff90.
- Comments, with the Simplified Technical English writing rules (11 November): refused since
  24 November. The plain-English sentences live in section 6.
- Chains with `otherwise`, where a lower line wins (23 November); the walk
  `train on_time_up_to stop` (replaced by a filter, 24 November); case tables outside their
  types, context paths such as `Train.max_delay`, a range ending at a worked-out field
  (`day: 1..days_in_month`), a list given to a call, abstract theories and models in version
  1, and the 20-line and 100-character limits (all replaced on 25 November).
