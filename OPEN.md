# Etale: open questions, later work, and what was retired

Sections 7, 8 and 9 of the plan. PLAN.md is the plan's core and says which file holds each
section.

## 7. Open questions

### 7.1 Before phase 1

Phase 1 is done (5.6). All settled on 25 November: the test engine (5.4); how the core is written, and how a rule
refers to itself (section 4); what the rules see, and which rules check a file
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
- Settled for the scheme of 7.11 (15 December): a number's width is a `text_length:` line
  under its named type, so a text position never takes it.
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
  which fields it pairs. Liked on 11 December, not decided. No example yet makes a single
  field with a call and reads the rest of it from the text: Trip and Bank_Account do that
  only inside loops. Moving a case table into a type of its own, so that its starred fields
  name its inputs, puts its result one step deeper: a filter or claim that reads it from
  outside, as Train's do with Stop's `status`, would need a path with two dots, or a line to
  bring it back up, as in `status: delay_status.status` (found 15 December).

### 7.11 One scheme for every line (14 and 15 December)

Version 1's lines come in 17 kinds: one-line definitions and fields; heads with lines under
them (a type, `impossible:`, `text:`, a case); six words that start a line with no colon
(`where`, `given`, `wrap_at`, `unique`, `ordered by`, `until`); numbered text positions, claim
steps and loop lines; the claim line; and fact lines. The person found this the bigger issue
with the forms: they are not one scheme. The scheme talked through on 14 December:

- Every line is a head, a colon, then its entries, separated by commas. Entries that do not
  fit on the line go on lines under the head, one a line.
- A head is a name being defined (or names that share values, joined by `|`), a word, or a
  case's value.
- A fact is a list of words, as now (3.1).

Chosen on 14 and 15 December:

- Calls keep their brackets: `ab: Xor(left: a, right: b)`. A bracket holds a smaller list in
  the same shape, so a call is a line inside a line, the only nesting left on a line.
- Loops use `first:` and `then:` in place of `1.` and `2...`, with `until:` under `then:`.
  `first` already means a list's first item; `next` is a field of Word, so it is not free.
- Square brackets hold every run of items in order: a field that is a list
  (`late_stops: [stops]`, `index_stations: [index.station]`), a type repeated as many times
  as its `count:` line says (`stops: [Stop]`), and positions in order, in a type that is only
  a text and on every `text:` line (`Spaced_Letter: [" ", Letter]`,
  `text: [station, " ", due, " +", delay_minutes, Newline]`). Inside brackets a comma means
  "followed by"; in a case it means "and". Inside a text's brackets, a field
  that is a list is written by its name alone, so brackets never go inside brackets (3.7):
  `text: [starting_balance, Newline, transactions]`. Round brackets then mean only a call,
  and no `...` is left in the language (14 and 15 December).
- A list's count is a line under it, beside its other limits: `stops: [Stop]` with
  `count: 1..` under it, then `unique: station`. Without a `count:` line, each entry appears
  once, so `[Letter]` alone is one letter, and anything that repeats says its count
  (15 December).
- A list in a text is named first: `Sku_Letters: [Letter]` with `count: 3` under it, then
  `Sku: [Sku_Letters, "-", Sku_Digits]`.
- A number's places are shown in its range, since they are part of its values and round
  them: `Price: 0.00..9999.99`. A worked-out value that needs places takes a range on a line
  under it, which the engine also checks: `average_delay: total_delay / stop_count` with
  `in: 0.0..120.0` under it (15 December).
- A number's width in a text is a `text_length:` line under its type: `Month: 1..12` with
  `text_length: 2` under it, so February is written 02. Zeros in front never change a value,
  so the width belongs to the text, not the range. It counts every character of the number's
  text, and it takes the place of `digits`, which goes. A number has one width in every text
  it is in (15 December).
- Each `where:` line holds one fact, so a part or a list narrowed by two facts has two
  `where:` lines under it, as `given` and `where` lines do in version 1 (15 December).
- Starred inputs keep `*`.

So a range says which values a type holds, places included, and every other limit is a line
under the thing it limits. In the scheme, but not yet chosen one by one: `given` goes, and a
part is narrowed by `where:` lines under it, as a list is; the words that start a line under
a field take a colon (`where:`, `wrap_at:`, `unique:`, `ordered_by:`, `until:`); a list word
comes before its list (`count [late_stops] in 1..`); and the facts of a case or an
`impossible:` block, and the positions of a text, go on one line when they fit
(`text: [year, "-", month, "-", day]`). Written this way, with every part typed by a name
(3.9), the eight examples go from 463 lines to 398.

Still open:

- A part's `where:` facts name the part (`stop.delay_minutes`) or use bare names
  (`delay_minutes`). Bare names need a rule for a name that both the part and the type have,
  as in language.etale's `last.line is line` (about 600 of its 3,584 facts), and a way to
  state a fact about the part itself, as in `stop in [train.stops]` (1,051 of them).
- Entries go on the line whenever they fit, or where the writer puts them.
- How a field worked out by cases shows which fields its cases read, which today a reader
  finds only by scanning the cases. Its inputs in round brackets on its name
  (`days_in_month(month, is_leap): 28..31`), required on every such field, were chosen and
  then dropped on 15 December; a type of its own whose starred fields are the inputs is 7.10.
- Whether a case's facts also go one a line, under the case as in version 1. A comma would
  then only ever appear inside brackets: "followed by" in a text, or between a call's
  inputs. It costs 12 lines in the examples, where six cases have two facts.
- A list word comes before its list, or after it as in version 1 (`[late_stops].count`),
  which the brackets allow again.
- A claim's steps are lines under `claim:`, with no numbers.
- `ordered by` is written `ordered_by:`, so that a head is one word.
- Whether `text_length` also fixes the width of a number with places, so a length of 7 writes
  12.5 as 0012.50. Version 1 never does: a number with `digits` never reads a point.
- Whether the engine can show that a worked-out value stays in its `in:` range when each
  term's own range is not enough: `average_delay` stays in 0.0..120.0 only because its total
  is at most 120 for each stop it counts.
- The 216 fields of language.etale named with words that 3.6 reserves (7.12) would each start
  a line the way the head word does: `claim: Claim_Item` reads like a claim. They need other
  names before language.etale moves to the scheme.

The scheme enters version 1 as a change to the examples (3.1), with the tests that copy them,
language.etale's reading tables and the test engine's reader. With it, binary_conversion's
names become plainer (chosen 15 December), so a division reads as "7 divided by 2 is 3, with
1 left over": `divided_by` for `divisor`, `left_over` for `remainder`,
`number_without_left_over` for `multiple`, `result` for `quotient`, and Result_Not_Bigger for
Quotient_Not_Bigger, along with the step LANGUAGE.md quotes from it. Time's worked-out fields
become `hours_as_minutes` (was `hour_minutes`) and `minutes_since_midnight` (was `minutes`).

### 7.12 Found on 15 December

- Reading caps a number at 1,000 digits, and LANGUAGE.md does not say so. language.etale
  reads a number with no `digits` up to `Max_Count_For_An_Open_Range` (1,000) digits, and
  tells a number with `digits` from one without by whether its limit is below 1,000. So
  `digits 1000` is read as a number with no set width, which takes a point; `digits 1001` or
  more never ends, so the text does not read; and nothing refuses such a `digits`. The fix is
  a refusal for a width of 1,000 or more, or a mark for "no set width" that is not a number.
- language.etale names 216 fields with words that 3.6 reserves: `count` 52, `first` 48,
  `last` 38, `claim` 31, `text` 16, `places` 13, `until` 6, `digits` 5, `unique` 4, `where` 2
  and `wrap_at` 1. Nothing checks it, since the core rules are not written yet (7.9).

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

Decided against: confidentiality (proven physical paths are preferred to encryption);
warnings (every check refuses); grapheme clusters in the engine; ranges written as `0_to_59`
(11 December: it changes no meaning, every range would change, and `to` is already a field
name); limits declared on types and applied to every record whose fields include those types
(11 December: a record's limits would come from lines it never names, where a type that asks
for its partners, 7.10, keeps a limit in one place); a list marked by `(s)` after its type,
which reads as a call (`Leg(s)` above `Leg(from: start, network: network)`), or by `*` after
its name, which already marks a starred input (14 December, 7.11); and a number's width
written as zeros in its range (`Month: 01..12`), or one `shape:` word for its width and its
places, since zeros in front never change a value and places do (15 December, 7.11); and
square brackets for a call (`Leg[from: start, network: network]`), since a call's inputs are
named, not in order, and it would look like the list `[Leg]` above it (15 December, 7.11);
and a way to write a quote inside a quoted text (15 December: the quote has a built-in name
instead, as the newline has).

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
