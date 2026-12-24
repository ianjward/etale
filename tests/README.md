# The tests

Section 6 of the plan: what each example must accept and refuse, and what the rules give
on the corpus. tests/test_list.txt holds every test with its verdict. PLAN.md is the
plan's core and says which file holds each section.

Not yet true on 15 December: the examples moved to the one scheme for every line that day
(LANGUAGE.md 3.3). Every text here should read and print as before, since no change of form
changed what a type accepts, but the mistakes, the line numbers in the verdicts and the forms
this file quotes are those of the examples before it (commit 7ef66de), until the tests catch up
(PLAN.md, section 2). On 21 December cases became named types (LANGUAGE.md 3.2), again with no
change to what a type accepts. The 24 mistakes that were about case tables themselves are gone,
and the last part of this file lists the mistakes in named types that take their place.

## 6. The corpus: what each example must do

These are phase 0's tests. The plain-English sentences say what each type means; since
comments are refused, they live here and not in the files. A text in quotes is one the type
must accept.

Every text and mistake below is a file in tests/, and tests/test_list.txt gives each test
with its verdict, grouped by example in this order (done 25 November). Its lines, with one
space between words:

- `examples/dates.etale accepted`: the file is accepted (exit value 0).
- `tests/train_hour_runs_on.etale refused at 11`: the file is refused at its line 11 (exit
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
- Mistakes it must refuse: February_2023's second step as `date.is_leap is True`, which does
  not follow (dates_wrong_step); and February_2023 without its first step, so
  `date.is_leap is False` would need the built-in fact 2023 `not_divisible_by` 4 and the case
  at once (dates_unwritten_built_in_fact, 1 December). February_2023 has had no steps since
  21 December, so when the tests catch up, both are made again from Late_Start_Refund in
  train.etale.

### train.etale

- The file: a train and its stops, as in "R10 fast 60", with one line for each stop after it.
- Time: a clock time, as in "09:20". Line_Code: a line, as in "R10". Spaced_Letter: a space
  and a letter. Name_Character: a letter or a spaced letter. Station_Name: a letter, then up
  to 19 letters or spaced letters, so a name never ends in a space (3 December; until then a
  name's characters were spaces or letters, which a stop's space after the name ran into).
- Stop: one stop, as in "Drammen 09:20 +4": the station, when it is due, and how many minutes
  late. A stop is late from 2 minutes, and very late from 10. Otherwise it is on time.
- Every_Stop_Has_A_Kind: every stop is on time, late or very late.
- Train: a train, as in "R10 fast 60", then its stops in the order it calls at them. No late
  stop is later than its train allows.
- Refund_Train: a fast train with a late stop gives a refund. No other train is said to.
- Very_Late_Refund: a very late stop on a fast train gives a refund.
- Late_Start_Refund: a fast train whose first stop is 30 minutes late gives a refund, since
  30 minutes is very late.
- Accepts a fast train with a late stop ("R10 fast 60", a stop 4 minutes late: a refund), and
  a slow train ("R11 slow 30", a stop 12 minutes late: no refund). Refuses the fast train
  with a delay of 121, and the first text with a line "---" after its stops, which does not
  read, at the first letter of a station name (train_line_does_not_read, 3 December).
  Very_Late_Refund and Late_Start_Refund hold.
- Mistakes: a step that does not follow (Very_Late_Refund without its first step, so
  `stop in (train.late_stops)` would need the status case and the list rule at once); a
  built-in fact that does not hold (Late_Start_Refund's first stop 5 minutes late, so its step
  `stop.delay_minutes in 10..120` does not follow: train_built_in_fact_fails, in place of
  citing Very_Late_Refund for that stop, 1 December); and a claim one step short
  (Very_Late_Refund without its last step, so every step follows but the claim would need the
  count's list rule and the refund case at once, refused at its claim line:
  train_claim_one_step_short, 1 December). Three seams that are not exact (3 December), each
  refused at its list's or number's line: the station names before 3 December, whose spaces a
  stop's space after the name runs into (train_station_name_runs_on); a time whose hour has no
  `digits`, so it runs into the minute's digits (train_hour_runs_on); and the same hour
  followed by a point, which it would read as its own (train_hour_runs_on_a_point).

### timetable.etale

- The file: a timetable: trains with their stops, then an index of the stations in name
  order. Time, Spaced_Letter, Name_Character, Station_Name and Line_Code are as in the
  train.
- Index_Entry: one index line: a station name.
- Stop: one stop, as in "Drammen 09:20 +4". It arrives after its delay, past midnight if need
  be. A stop that arrives before the day starts arrives at night, and any other by day.
- Every_Stop_Is_Night_Or_Day: every stop arrives at night or by day.
- Train: a train, as in "R10 60", then its stops in the order it calls at them. No stop is
  later than its train allows (written as the most delay since 17 December, to keep Train
  within 10 items).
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

- Refuses: a station missing from the index; an index entry with no stop; a stop past its
  train's max_delay_minutes; stops out of time order; a station twice on one train; an index
  out of alphabetical order (Oslo S above Oslo). Each is the text above with one change:
  Drammen left out of the index; Lier added to it; R10's max_delay_minutes 10, below Drammen's
  20; R10's two stops swapped; a second Asker on R10 at 23:55; and a stop at Oslo on R11,
  listed below Oslo S. Refuses Drammen's time as 23:5x, which does not read, at the minute's
  `digits 2`, where reading got furthest, not at the "---" it tried last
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
  how a call comes from outside is open (7.3). Its four claims hold. A number of more than 64
  binary digits is refused at the `count:` line of its divisions (22 December).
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

## What the rules give on the corpus

This is what language.etale gave on the examples as they were before 17 December. It names the
24 mistakes about case tables, which are in the history (commit a114d14).

What they gave then: every line of the eight examples reads as its form, and every definition
and fact is read. On the corpus, the eight examples are accepted, and section 6's three
case-table mistakes are refused at their lines: dates_two_answers at 18, dates_no_answer at
6, train_refund_cases_overlap at 55. Six mistakes were added for the rules' own checks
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
under a type, `legs: Leg` (forms_loop_under_a_type), a `False:` case under a field whose one value
is True, `refund: True` (forms_cases_under_one_value; since 17 December a field may have one
value, so it is refused at the `False:` case, a value not in its field's choice), `unique` under a field that is not a list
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
same text (section 6). The corpus gives 125 passed, and the engine's own tests 59 passed (283 until the rules
became one file, language.etale, checked as one test in place of 223, and the limits on
types in a file and words in a name were dropped).
The corpus takes about 3,730 seconds of one core, run as two halves side by side in 35 and
28 minutes; dates.etale takes about 20 seconds, train.etale 24 and timetable.etale 20, and
reading timetable.txt about 155, since every member of a choice is now tried.

### language_new.etale's checks on names (17 December, run again on 21 to 24 December)

Run by checks/etale-checks.py, language_new.etale refuses each of these at the line given, by the
rule named above it. Each is an example with one change, or the script's own file ACCEPTED with one, which that
script makes until the tests move to change files. Every rule has one here that no other rule refuses. They show
that each rule fires, and no more than that: that the rules are enough is proved (LANGUAGE.md 4.6). The script asks
every rule of every line, so what rests on a refused line is refused there too, where an engine passes over it
(LANGUAGE.md 3.9).

A name is used only below its definition:

- xor: `ab_c` written on the line above `ab`, which it uses: refused at 28.
- xor: `ab: Xor(left: a, right: left)`, `left` being a field of Three_Bits: refused at 28.
- xor: `a: Bits`, a name defined nowhere: refused at 25, and so are the calls that give `a`, at 28 and 31.
- bank_account: `balance_after: balance_after + amount`, a field used on its own line:
  refused at 7.
- bank_account: Starting_Balance moved below Bank_Account: refused at 12, and so is the call at 15.
- timetable: `Day_Start_Hour: 6` moved below `Day_Starts`: refused at 4.
- dates: Leap_Year moved below Date, though Leap_Day uses it: refused at 36.
- dates: `text: [year, "-", month, "-", day, days]`: refused at 23.
- dates: `Date: Long_Month_Date | Short_Month_Date | February_Date | Leap_Days`, a kind of date
  defined nowhere: refused at 42.
- train: `step: stops.delay_minutes in 10..120`, a path whose owner is not defined: refused at
  89.
- train: `where: delay_minutes > Train.max_delay_minutes`, a field of Stop used in Train:
  refused at 62.
- trip: `first: Legs(from: start, network: network)`: refused at 34.
- binary_conversion: Result_Not_Bigger moved below the claim that cites it: refused at 34.
- dates: `copy: text_european` in Written_Date, a text's name where a part belongs: refused at 25.

The name of a type starts with a capital letter, and the name of a part with a small one. A file with
another name does not read, so it is refused where reading got furthest:

- train: Time's part minutes_since_midnight named Minutes_Per_Hour, as the constant above it is:
  refused at 13.
- train: `train_kind: "fast" | "slow"`, a type with a small letter: refused at 50.
- train: `where: kind in line` in Train, a part where `in` asks for a type: refused at 63.
- xor: `ab_c: ab(left: ab.out, right: c)`, a call to a part: refused at 29.

No name is given twice:

- train: a second `station: Station_Name` in Stop, below `due`: refused at 34.
- dates: Written_Date's `text_european:` written `text:`, a second text of that name: refused
  at 24.
- train: a second Hour, `Hour: 1..12`, below Minute: refused at 9.
- timetable: `Hours_Per_Day: 12` on the line below `Hours_Per_Day: 24`: refused at 3.
- timetable: `Digit: 5`, a built-in name, below `Hours_Per_Day: 24`: refused at 3, also when the
  file has a type named Etale_File, as the language file does.

No path starts with another type's name:

- trip: `where: each.from is Nonstop_Link.from` in Leg: refused at 24.
- dates: `where: Date.year is 2023` under `date: Date`, the type's name in place of the part's:
  refused at 46.

In a filter, no part of the type the line is in stands bare:

- train: `where: each.delay_minutes > max_delay_minutes`: refused at 62.

A step's call names a claim:

- binary_conversion: `step: Division(number: before.result, divided_by: Base)` in place of the
  citation: refused at 44.
- binary_conversion: `step: Positive_Number(division: before)`, a one-line definition: refused
  at 44.

A path names a part that every value there has, and so do the names on `unique:` and
`ordered_by:` lines:

- timetable: `due_plus_delay: due.hours + delay_minutes`, where Time has an `hour`: refused at 44.
- timetable: `where: each.stations in [Timetable.index_stations]`: refused at 86.
- timetable: `indexed_stops: [all_stops, trains]`, where a Train has no station, and
  `[all_stops, "---"]`: refused at 86. A part may join two lists, so the check asks every entry.
- bank_account: `previous.balance` in place of `previous.balance_after`: refused at 18.
- train: `late_lines: [late_stops.start_line]` under the late stops, and then
  `late_stations: [late_lines.station]`, where a line number has no parts: refused at 62.
- train: `large_places: [stops.station]` with `where: each in "Oslo" | "Bergen"` above the train's own
  `where:` line, and then `where: [large_places.size].count is 0`, where a text has no parts: refused at 65.
  Also when the rules are made to pass over such a filter, so that they find nothing that it keeps.
- xor: `where: each.start_line is 1` in Only_Right, where an Xor has no text and so stands on no
  line: refused at 19.
- binary_conversion: `[number_to_convert.left_over]`, a part of a number: refused at 18.
- timetable: `unique: line` under the stops: refused at 65.
- timetable: `ordered_by: due.hours`: refused at 66.
- language_new.etale: `given_above: [file.name_lines, block.fields]` in Name_Use, where only a block
  that is a Type has `fields`: refused at that line.

A call names a type, and gives each of its starred parts by name, once, and no other. A step's
call gives the parts of its claim in the same way:

- trip: `first: Leg(from: start)`: refused at 34.
- trip: `first: Leg(from: start, network: network, to: start)`: refused at 34.
- trip: `first: Leg(from: start, from: start, network: network)`: refused at 34.
- trip: `first: Leg(from: start, network: network, network: network)`: refused at 34.
- trip: `then: Station_Name(from: previous.to, network: network)`, a one-line definition: refused
  at 35.
- xor: `ab: Xor(left: a, left: b)`: refused at 28.
- binary_conversion: `step: Result_Not_Bigger(divided_by: before)`: refused at 44.
- binary_conversion: `step: Next_Division_Fits(binary: binary)` under the last claim: refused at
  52.

A part of its own type stands only in one of Etale's own checks, where a `where:` line puts it on a
line further up:

- train: `next_stop: Stop` in Stop, below `delay_minutes` and at the end of its `text:`, with
  `where: next_stop.delay_minutes < delay_minutes`: refused at 35, since Stop has a text.
- binary_conversion: `before: Division` in Division, with `where: before.number < number`:
  refused at 7, since Division has starred parts.
- binary_conversion: `number: binary.number_to_convert` in that claim, and then
  `other: First_Division_Fits` with `where: other.number < number`: refused at 33.
- language_new.etale: the part `next` of Holds without
  `where: next.line_number < use.line_number`, or with `<=` in it: refused at `next`.

Every value has a source (23 December):

- train: `other: Station_Name` in Stop, and not on its `text:` line: refused at 35.
- train: `delay_minutes` left out of Stop's `text:` line: refused at 34.
- train: `stops` left out of Train's `text:` line: refused at 57.
- trip: `legs: [Leg]` without its `first:` and `then:` lines, so that nothing gives `from` and
  `network`: refused at 32.
- trip: `legs` without its `then:` line, with two of them, or with both lines twice: refused at 32.
- binary_conversion: `until: previous.result is 0` twice: refused at 13.
- bank_account: `first: Payment(balance_before: starting_balance)` in a list of Transactions, with
  Payment a type of its own above: refused at that line.
- trip: Nonstop_Link's `text:` with `from` in it twice: refused at 10; with `to` twice: at 11.
- binary_conversion: `text: [divisions]` in Binary_Conversion, where a Division has no text: refused
  at 19.
- trip: `last_leg: Leg(from: start, network: network)` in Trip, whose text would stand nowhere:
  refused at 36.
- trip: `more_legs: [Leg]`, a loop that ends at an `until:`, for the same reason: refused at 36.
- bank_account: `First_Payment: Transaction(balance_before: Nothing)` above Bank_Account, with `Nothing: 0`, for the
  same reason: refused at 13. trip: `First_Leg: Leg(from: Newline)` above Trip, with `network` left out too: at 29.
- trip: `Two_Legs: [Leg, Leg]` above Trip, where no call gives a Leg its stars: refused at 29. The same
  for `Leg` on Trip's `text:` line: at 36.
- trip: `first: Leg(from: Station_Name, network: network)`, a type where a value belongs: refused at 34.
  The same through a second name, `Place: Station_Name`: at 36. With `Alphabetical`: at 34.
- timetable: `trains: [Train]` with no `count:`: refused at 76. train: `every_stop: [Stop]` in
  Every_Stop_Has_A_Kind, with a `where:` line and no count, which only one of Etale's own rules may have: at 48.
- language_new.etale: `every_field: [Field]` in a type with a star, or in one with a `text:`: refused at that
  line.
- train: `others: [stops, Stop]` and `others: [Stop].count` in Train: refused at 63, and so are
  `where: Stop in [too_late_stops]` and `where: kind is Train_Kind`.
- timetable: `Day_Starts: Digit * Minutes_Per_Hour`: refused at 5.

A line stands only where it means something (LANGUAGE.md 3.3; 23 December):

- bank_account: `count: 2` or `where: balance_after >= 0` under `balance_after`, a calculation: refused
  at 8.
- train: `in: 0..60` under a stop's `delay_minutes`, which is read and not worked out: refused at 35. The same
  under a call, `ab: Xor(left: a, right: b)` in xor: at 29; and under a list word in timetable, `[stops.station].first`
  or `[stops.delay_minutes].max`: at 68 and 70. Only a calculation has an `in:` line.
- train: `copy: hour` in Time with `where: copy < 12` under it, a copy being worked out: refused at 13.
- train: `where: each in Late_Stop` under `stops: [Stop]`, below its count: refused at 59. A second
  `count:` there: refused at 57.
- train: `in: 0..9` under late_stops, a list: refused at 60. `text_length: 2` under a stop's
  `delay_minutes`: at 35. `count: 2` under Train's `text:` line: at 65.
- train: a `step:` under Train's own `where:` line: refused at 64. A `where:` line under the `claim:` of
  Every_Stop_Has_A_Kind: at 49.
- train: `where: each < 60` under the range Delay_Minutes: refused at 30. `Small_Number: 0 | 1` with a
  `text_length:` under it, above Stop: refused at 32.
- train: `count: 2` under `Late_Stop: Stop`: refused at 41.
- trip: `count: 2` under Station_Name, whose brackets hold a run of two: refused at 8. So is
  `where: each is "Oslo"` there.
- trip: `Name_Characters: ["a"]` with its count, where a type's name belongs: refused at 5.
- binary_conversion: `first_two: [divisions]` with `count: 2`, a part where a type's name belongs:
  refused at 20.
- train: `due.hour`, a path, on Stop's `text:` line: refused at 35.
- xor: `five*: 5` in a type above Xor_Associativity, a star on a number: refused at 25. binary_conversion:
  `divided_by*: number`, a star on a copy: refused at 6.
- train: `text: [stop]`, or a star on `stop`, in the claim Every_Stop_Has_A_Kind: refused at 46.
- xor: Xor_Associativity's `claim:` twice: refused at 24.

Each sign and each list word gets what it can work on (LANGUAGE.md 3.9 and 4.6; 23 December):

- timetable: `due_plus_delay: due.minutes_since_midnight + station` or `due + delay_minutes`: refused at 44.
  `[stops.station].sum`: at 68.
- dates: `where: date divisible_by 2`: refused at 47. train: `where: each.due in 2..9` or
  `where: each.station in 2..9`: at 41.
- timetable: `where: [stops] <= max_delay_minutes`, a list with no word after it: refused at 72.
- timetable: `where: each.due < Day_Starts`, `where: each.station < Day_Starts` or
  `where: each.delay_minutes < "6"`: refused at 49. `ordered_by: due`: at 66. Station_Name with no
  `compared_by:`: at 80, where the index is ordered by it.
- train: `most: [stops.station].max` in Train, where no order is given: refused at 63. The same for
  `where: "a" < "b"` and `where: kind < "slow"` there.
- timetable: `where: each.arrives < each.delay_minutes`, since `arrives` wraps: refused at 49.
  `ordered_by: arrives`: at 66.
- timetable: `average_delay: total_delay / stops.delay_minutes`, a path that starts at a list, or a divisor that
  holds the list `[stops.delay_minutes]`: refused at 70. The same through `delays: [stops.delay_minutes]`, on either
  side: at 71.
- trip: `first: Leg(from: start, network: network.links)`, a list given to a call: refused at 34.
- xor: a type with four starred parts above Xor_Associativity: refused at 24.
- language_new.etale: `where: number is [front, old_digit, ends]`, where an item of `ends` has no text: refused at
  that line.
- dates: `year: 0..9999` in Written_Date, a range with no name of its own: does not read at 20. bank_account:
  `balance_before*: 0..`: at 5.

A list that is asked for an item has one, a divisor is above 0, and a quotient has an end:

- train: `[late_stops].last` or `[late_stops.delay_minutes].min` in Train, where no stop may be late: refused at
  63. `[too_late_stops].last` with `where: [late_stops].count in 1..` below it, which is about another list: at 63.
  Through a copy of the list, `copied_stops: late_stops`: at 64.
- train: `where: [each.late_stops].last in Very_Late_Stop` in Refund_Train under `where: [each.late_stops].count in
  0..`: refused at 69, and in a named type with no other line: at 67. `[each.too_late_stops].last` beside
  `where: [each.late_stops].count in 1..`: at 69.
- bank_account: `[transactions].last`, where `count: 0..` lets the list be empty: refused at 19. timetable:
  `[indexed_stops.station].first`, the first of those that a filter keeps: at 89.
- timetable: `Hours_Per_Day: 0`, a day that is 24 hours less 60, `due_plus_delay % delay_minutes`, or
  `Minutes_Per_Day % due_plus_delay`: refused at 45. A divisor that is `due.hour * delay_minutes`: at 46.
- dates: `where: each divisible_by 0`: refused at 11. decimals: `line_total: units % price`: at 16. bank_account:
  `left_over: balance_before % amount`: at 7. train: `max_delay_minutes % late_count`, with a count that may be 0: at 64.
- timetable: `average_delay: total_delay / stop_count` with no `in:`: refused at 70.
- binary_conversion: `result: number / divided_by`, `number_without_left_over / number`, or the quotient as it is with
  `left_over: divided_by % number` or `divided_by - left_over` above it: refused at 9. With `in: 0..` under
  `left_over`, which rounds it: at 10. Where the number taken away is not what is left over, nothing says that the
  result is 0 or more, so the call that gives it is refused too, at 16 or 17.
- ACCEPTED: `where: order.total >= 0` in place of `> 0`, where `order.total` is a divisor: refused at 213.
- train: `Delay_Minutes: 120..0`, `count: 5..2`, `text_length: 2..1` or `where: each.delay_minutes in 9..2`, ranges that
  hold no number: refused at 29, 58, 4 and 41.
- timetable: `arrives: delay_minutes % Minutes_Per_Day`, which never wraps, since a delay is at most 120: refused at 45.

A value fits the star that a call gives it to:

- trip: `first: Leg(from: network, network: network)`, a network for a station: refused at 34.
- bank_account: Transaction without its `where:` line, so its balance may be below 0: refused at 17. With
  `where: amount >= -5` instead: at 18. With `Amount: -1000.00..1000.00`, so the balance has a point: at 18.
- bank_account: `Starting_Balance: -5..1000000`: refused at 17.
- binary_conversion: `until: previous.result is 1`, or `until: previous.left_over is 0`, so the next number may be 0:
  refused at 16. `where: before.result >= 0` in place of `> 0`: at 41.
- ACCEPTED: `total`, a sum of prices, with no `where:` line, or with one for a wider range: refused at 189. The same sum
  where a percent is asked for: at 190.
- ACCEPTED: `Small_Percent: 0..99`, so with 2 more it may be 101, or 0.5 more in place of 2: refused at 192.
- ACCEPTED: `less` without `where: less >= 0` or without `where: less <= 100`: refused at 199.
- ACCEPTED: `in: 0.0..100.0` or `in: 0..` where a whole number up to 100 is asked for: refused at 202. `in:` with three
  places where two are asked for: at 211.
- ACCEPTED: a count of lines without `where: order.line_count <= 9`: refused at 212.
- ACCEPTED: `free_line: Order_Line`, any line for a Free_Line: refused at 222; for a star that asks for a Free_Line or
  another named type of a line: at 225.
- ACCEPTED: a digit for a letter: refused at 223. `where: line.percent in 0..9`, so there may be none where at least one
  is asked for: at 224.
- language_new.etale: `left: left.value` where Least_From_Both_Sides asks for a number: refused at that line.

A type's own name stands before a dot only in a filter, for a part whose lines are all above, and
no list is used on its own lines:

- train: `where: [Train.too_late_stops].count is 0`: refused at 63.
- train: under late_stops, `where: [Train.late_stops].count is 0`,
  `where: each in [Train.late_stops]` or `where: each in [Train.too_late_stops]`, a list further
  down: refused at 60.
- trip: Leg's part `to` below matching_links, whose line `where: each.to is Leg.to` uses it: refused
  at 24.
- binary_conversion: `until: [divisions].count is 5` under divisions, with 0 allowed as a number to divide: refused at 18.

A type's own name never stands alone on its own lines, but for an earlier item of its own list:

- train: `where: each in Late_Stop` under `Late_Stop: Stop`: refused at 41.
- train: `where: each is Train` in a filter: refused at 62.
- binary_conversion: `step: Result_Not_Bigger(division: division)` in that claim: refused at 28.
- language_new.etale: `where: name in Written_Part` in Written_Part: refused at that line.

`each` stands only in a filter or under a one-line definition, and `previous` only in a loop's
`then:` and `until:` lines:

- trip: `then: Leg(from: each.to, network: network)`: refused at 35.
- dates: `where: each.year is 2023` under `date: Date`: refused at 46.
- train: `where: each in Train` as the first line under `stop: Stop` in Very_Late_Refund: refused
  at 74.
- decimals: `line_total: each * price`: refused at 16.
- trip: `first: Leg(from: previous.to, network: network)`: refused at 34.
- trip: `where: previous.from is Leg.from`: refused at 24.

Alphabetical is the only order, so a file with another does not read:

- timetable: `compared_by: Numerical`: refused at 27.

No part's name is a reserved word or a text's name, and no path names one. A file with one does not
read, so it is refused where reading got furthest:

- train: Time's part minutes_since_midnight named `count`: refused at 13.
- train: the same part named `text_minutes`, as only a text may be: refused at 13.
- dates: `where: date.text_european is 2023`: refused at 46.
- train: `max: 10 | 30 | 60` in place of Max_Delay_Minutes: refused at 51.
- train: `where: each.delay_minutes > last.max_delay_minutes`: refused at 62.
- train: `hours_as_minutes: count * Minutes_Per_Hour`: refused at 12.
- train: `stop in On_Time_Stop | Late_Stop | last`: refused at 48.
- dates: `claim:` in place of `February_2023:`: refused at 44.

### Claims, and calls to a choice (21 to 24 December)

checks/etale-checks.py asks of any file what LANGUAGE.md 3.8 asks of its claims, and tries a call to a choice of named
types for every value that its stars may have (LANGUAGE.md 3.9). Each mistake below is made as above, and is refused
at the line given:

- train: Late_Stop with `each.delay_minutes in 3..9`, so a stop 2 minutes late has no kind:
  refused at the claim of Every_Stop_Has_A_Kind, 48, with `delay_minutes 2`.
- train: Very_Late_Stop with `each.delay_minutes in 121..130`, which no stop has: refused at
  its line, 43.
- train: `step: stop in Late_Stop` in Very_Late_Refund: refused at 77. The same for a step there that
  cites Every_Stop_Has_A_Kind, which is tried on every value and not proved by steps.
- train: Very_Late_Refund without its three steps, which can be neither tried nor shown by halves:
  refused at its claim, 76. Without `train.kind is "fast"`: refused at its claim, 75.
- train and binary_conversion: any one step left out: something then does not follow.
- timetable: Day_Stop with `each.arrives > Day_Starts`, so a stop that arrives as the day
  starts is neither: refused at the claim of Every_Stop_Is_Night_Or_Day, 56.
- dates: Leap_Day without its `each.year in Leap_Year`, so 2023-02-29 would be a date: refused
  at the claim of February_2023, 47, with `day 29`.
- xor: Only_Right with `each.out is 0`: refused at the claim of Xor_Associativity, 32, with
  `a 1, b 0, c 1`.
- xor: Only_Right left out of Xor, so no Xor has left 0 and right 1: refused at `ab`, 28.
- xor: Only_Left without its `each.right is 0`, so two Xors have left 1 and right 1: refused at
  `ab`, 27.
- xor: `ab: Three_Bits(left: a, right: b)`, where nothing says what `out` is: refused at 28.
- ACCEPTED: a fee for less than 50 percent and one for more than 50, or two for 50: refused at the call, 241.
- binary_conversion: `claim: division.result < division.number` in Result_Not_Bigger: refused at 22.
- binary_conversion: `Positive_Number: 0..`, so that no step gives `division.number >= 1`: refused at 23.
- binary_conversion: `step: division.left_over >= 1`: refused at 24.
- binary_conversion: `in: 0..` under `left_over`, or under `result`, which would round it: refused at the
  step that rests on it, 27 or 29.
- binary_conversion: Next_Division_Fits without `before.number <= binary.number_to_convert`: refused at
  its claim, 41.
- binary_conversion: `until: previous.result is 1`, so that the second half's `before.result > 0` is not
  what the loop gives: refused at the claim of Divisions_Fit, 51. The same with another base in the first
  half's call.

### Numbers (23 December)

checks/etale-checks.py runs the types for numbers in language_new.etale from their own lines, on small numbers, and
compares them with plain arithmetic. That finds a line changed by mistake, and proves nothing: the proofs are in
LANGUAGE.md 4.7. Each change to language_new.etale below is noticed:

- `Digits_In_Order: "0123465789"`: 6 comes after 4.
- Digit_Goes_Up with `next is [front, new_digit, ends.old]`: 139 comes after 129.
- All_Nines with `next is ["1", "0", ends.new]`: 1000 comes after 99.
- Below_Zero_Goes_Up with `above.number` and `above.next` in each other's place: -6 comes after -5.
- One_More without Up_To_Zero: nothing comes after -1.
- Addition without its line on the two counts: 9 + 3 is any number from 9 up.
- Multiplication with `first: Addition(left: left, right: left)`: 4 * 2 is 12.
- Division with `up_to_divisor.low is left_over`: 6 / 3 is 2, and also 1 with 3 left over.
- Number_With_Zeros with `number is [counted, zeros]`: 007 is no number, and 70 is also 7.
- Number_With_A_Point with `digits.number is [after_point, before_point]`: 19.99 is 9919 hundredths.
- Number_With_A_Minus with no minus on `counted`: -5 is 5.

### Order (23 December)

checks/etale-checks.py compares Characters_In_Order with the characters sorted by their codes, a small letter right after
its capital, and runs Alphabetical from its own lines on every two of 11 texts, such as Oslo, OSLO, Oslo S and Track 5.
That finds a line changed by mistake, and proves nothing: the proofs are in LANGUAGE.md 4.8. Each change to
language_new.etale below is noticed:

- `SsRr` in place of `RrSs` in Letters_In_Order, or `oO` in place of `Oo`.
- Ends_First with `earlier is [later, rest]`: OSLO S comes before OSLO.
- Alphabetical without Same_In_Capitals: OSLO and Oslo tie.
- Same_In_Capitals without its line on the two texts in capitals: OSLO comes before Osaka.
- Small_To_Capital with `old` and `new` in each other's place: a gets B in place of A.
