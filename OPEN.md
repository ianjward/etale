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
  a starred part and no text.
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
  `divisible_by` and `not_divisible_by` as each other's. `> 0` is the opposite of `is 0`
  only for values that are never below 0, as a quotient is here, and nothing checks that
  yet. LANGUAGE.md 4.3 has it in full since 22 December: less, or more.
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
  instead (LANGUAGE.md 3.2), so no example needs this.

### 7.11 One scheme for every line (14 and 15 December)

From 15 December version 1's lines follow one scheme: every line is a head, a colon, then
its entries, and the lines under a head limit it in the same shape (LANGUAGE.md 3.3). The
examples and LANGUAGE.md use it; the tests and language.etale catch up later (PLAN.md).
Names that share values, on one head joined by `|`, are later work (section 8). Still open:

- Whether `text_length:` also fixes the width of a number with places, so a length of 7
  writes 12.5 as 0012.50. No example gives a number with places a `text_length:`.
- Whether the engine can show that a worked-out value stays in its `in:` range when each
  term's own range is not enough: `average_delay` stays in 0.0..120.0 only because its total
  is at most 120 for each stop it counts.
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

- In the base only `[ ]` repeats, but the core's part of Etale lets a type call itself one step
  on (LANGUAGE.md 4.4, 25 November). Whether such walks become lists is open (7.15).
  language.etale has many, and language_new.etale none.
- Settled (the person, 22 December): a name given twice is refused, since a name is one thing
  wherever it is used (LANGUAGE.md 3.4).
- Numbers are not built from the base yet: `+`, `<` and the rest are facts the engine gives,
  and 02 and 2 are the same number but not the same text. They could be built from digits. Not
  decided.
- `is` between two texts is given by the engine too, since no form reaches the character at
  each place of a text (LANGUAGE.md 3.6).

### 7.14 Found on 22 December

With the table of opposites (LANGUAGE.md 4.3):

- Settled (the person, 22 December): train.etale keeps On_Time_Stop and Every_Stop_Has_A_Kind.
  The filter late_stops no longer needs them to know which stops to leave out, but the claim
  notices a gap, such as a Late_Stop from 3 minutes, which leaves a stop 2 minutes late with no
  kind (tests/README.md).
- The rule that a path names a part every value there has (LANGUAGE.md 3.9) has no check yet. It
  waits on 7.15, and has to know that `where: each in Type` leaves only Types in a list.

### 7.15 Found on 22 December, with the checks on names

- Open, and the last three rules on names wait on it: may a type in Etale's own checks be built
  from another of itself? The rules are that a call gives each starred part of its type by name,
  once, and no other; that `unique:` and `ordered_by:` name a part of the list's items; and that
  a path names a part every value there has. Each needs to know what a name holds, and that can
  take any number of steps. In train.etale, `each.delay_minutes` under
  `too_late_stops: [late_stops]` is a part of a Stop, because late_stops is `[stops]` and stops
  is `[Stop]`. A loop gives only `previous`, so it can follow one chain of names, but not every
  way a choice such as Xor goes, nor a path, where what the name before the dot holds has to be
  found first.

  LANGUAGE.md says both things. The rules may have a type that calls itself one step on (4.4,
  25 November), but in the base only `[ ]` repeats (4.1, 21 December), and the list is the only
  self-reference (3.7).

  Claude suggests that a type with no `text:` may have a part of its own type, when `where:`
  lines put that part on a line further up. The base builds a list the same way, from a smaller
  one of itself, and nothing in it is an opposite. Tried on a copy: about 120 lines, all in forms
  version 1 already has, find the types that each name holds in the eight examples, in
  programs/, in language_new.etale and in the copy itself, the same ones that a separate program
  finds. Only this type uses itself:

  ```
  Holds:
    step_up: Step_Up
    owner: Holds_Itself | Holds
      where: owner.line is step_up.start
      where: owner.line_number < step_up.line_number
    given: Name_Given
      where: given.scope is owner.type
      where: given.name is step_up.part_name
    next: Holds_Itself | Holds
      where: next.line is given.line
      where: next.line_number < step_up.line_number
    line: step_up.line
    line_number: step_up.line_number
    type: next.type
  ```

  A step up is a line and a name on it that says what the line holds. The name is looked up in
  the line's own type, in the file or, after a dot, in what the name before the dot holds
  (`owner`). It is given on some line further up (`given`), and the line holds whatever that one
  does (`next`). A type holds itself. Without the two `<` lines, checking the copy never ended.

  The other way, a loop that reaches every item before it and not only `previous`, needs a new
  word, and a list given to a call (section 8). No program needs it so far. A log of several
  programs at once, where each line needs the last line above it about the same program, is read
  with a second pass (programs/programs_log.etale): once the log is read, a loop makes one check
  for each line, and the check keeps the lines whose `start_line` is less. A second pass sees
  what is written on the lines above, but not what was worked out for them, which is what these
  three rules need. What it costs is the refusal, which names the log's first line and not the
  line at fault.

  Nothing refuses a type that uses itself yet, as `next: Stop` in Stop would. A rule can say so
  once this is settled.
- A step's call names a claim, but nothing checks yet that it gives that claim's parts by name,
  each of them once and no other. It goes with the rule on calls above, which compares the same
  things.
- Suggested by Claude, not decided: a part that joins two lists, such as
  `names: [block.names, later_blocks.names]` in Etale_File. LANGUAGE.md 3.3 already says what it
  means, since a list in square brackets adds all its items, and the grammar reads it, but no
  file uses it, so it is not in version 1 (3.1). A file's first block, a call's first input and
  a choice's first item are each read apart from the ones after them, so a rule on all of them
  is written twice, as First_Block_Use and Later_Block_Use are. On a copy with that one line,
  language_new.etale is 7 lines shorter and refuses the same mistakes.

### 7.16 Found on 22 December, with the proof viewer and programs/

- Open, for when stage 5 reaches claims: may a step use an `impossible:` line? No kind of step in
  LANGUAGE.md 3.8 does, so a claim that rests on one cannot be shown, though reading and the
  check on ranges already count such a line as a fact about every value (3.7 and 3.9). In
  train.etale, Train's `impossible: [too_late_stops].count in 1..` says that no late stop is later
  than its train allows. So this claim is true, and without that line it would be false:

  ```
  Late_Stop_Is_Allowed:
    train: Train
    stop: Stop
      where: stop in [train.late_stops]
    claim: stop.delay_minutes <= train.max_delay_minutes
      step: [train.too_late_stops].count < 1
  ```

  Claude suggests two kinds of step. They need no new word or form, and both rest on the table of
  opposites (LANGUAGE.md 4.3):

  1. A value has the opposite of each `impossible:` fact of its type. That gives the step here.
  2. When a filter with one `where:` line keeps no item, each item it looked at has the opposite
     of that line's fact. That gives the claim here.

  The first is enough to show that a balance is never below 0, `transaction.balance_after >= 0`
  in bank_account.etale. Tried on a copy of a throwaway checker, neither step was wrong for any
  value tried. LANGUAGE.md 3.8 adds a kind of step when an example needs it, so these would come
  in with this claim in train.etale.
- Claude's readings, which programs/programs_log.etale rests on, to change at review: a type with
  a `text:` may also have a loop that is not in that text, as Programs_Log has `checks`; and a
  quoted text may stand before `in`, as in `"ready" in [each.states_here]`. The examples, the
  other programs and language_new.etale have neither.

### 7.17 Found on 22 December, with files made to get past the checks

Eleven files that should be refused get past every check so far (checks/etale-checks.py). Each is
a file here with one change.

- Open: what refuses a thing that rests on itself? LANGUAGE.md 3.7 says that a type never refers to
  itself through an opposite, an `impossible` or an absence, and that an opposite is only taken of a
  type that is fully defined, which follows from names being defined before use. It does not
  follow, since the lines under a name are below it and so may use it. In train.etale, this keeps a
  stop only when no stop is kept, so a train with any stop has no answer:

  ```
    late_stops: [stops]
      where: [Train.late_stops].count is 0
  ```

  The rule still to come, that a path names a part every value there has (7.15), would accept it
  too, since a Train does have a part late_stops. The others of this kind: `where: each in [Train.late_stops]` in the same place, and
  `where: each in Late_Stop` under `Late_Stop: Stop`, which fit both when everything is kept and
  when nothing is; `until: [Binary_Conversion.divisions].count is 5` under
  `divisions: [Division]`, the count of a list that the loop is still making; and
  `impossible: name in Written_Name` in language_new.etale's Written_Name.
- Open: what refuses a claim that cites itself? In binary_conversion.etale,
  `step: Result_Not_Bigger(division: division)` in place of Result_Not_Bigger's six steps gets
  through, and so does the same step under a false claim, `division.result > division.number`.
  LANGUAGE.md 3.8 says that defining names before use rules out claims that prove each other in a
  circle, which leaves out one that proves itself. The older rules would not refuse it either: they
  leave a step unchecked when it cites a claim that is not proved (read in RULES.md, not run). It
  belongs with stage 5's claims.
- Open: where may `previous` and `each` stand? No rule says. In bank_account.etale these get
  through: `first: Transaction(balance_before: previous.balance_after)`, though the first item has
  none before it; `balance_after: previous.balance_after + amount`, with no loop; and
  `impossible: each < 0`, with no filter. So does `where: each.delay_minutes in 10..120` under
  `stop: Stop` in train.etale's Very_Late_Refund, where the part should be named (LANGUAGE.md 3.3).

Claude suggests three rules. A plain search of the lines with them refuses all eleven, and none of
the 16 files in examples/, programs/ and language_new.etale:

1. A type's own name never stands alone on the type's own lines, only before a dot, as in
   `Train.max_delay_minutes`. If a type in Etale's own checks may have a part of its own type
   (7.15), that part is an exception.
2. A path from the type's own name, such as `Train.late_stops`, names a part whose own lines are
   all above it.
3. `previous` stands only on a `then:` or an `until:` line, and `each` only on a `where:` line
   under a list used or a named type.

A local model can look for more, for a night at a time: checks/etale-overnight.py. Run it before
these rules are added, since the model reads language_new.etale, and what it finds by itself of the
eleven says whether it is worth another night.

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
- True and False as the values of a field, and two facts on one `impossible:` line, joined by a
  comma (to 22 December): no file used them once cases became named types. At commit 7a8ff90.
- Comments, with the Simplified Technical English writing rules (11 November): refused since
  24 November. The plain-English sentences live in section 6.
- Chains with `otherwise`, where a lower line wins (23 November); the walk
  `train on_time_up_to stop` (replaced by a filter, 24 November); case tables outside their
  types, context paths such as `Train.max_delay`, a range ending at a worked-out field
  (`day: 1..days_in_month`), a list given to a call, abstract theories and models in version
  1, and the 20-line and 100-character limits (all replaced on 25 November).
