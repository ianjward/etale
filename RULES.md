# The rules

Section 5.7 of the plan: language.etale, Etale's rules, part by part. What they give on the
corpus is in tests/README.md, and what comes next for them is in PLAN.md. PLAN.md is the
plan's core and says which file holds each section.

language.etale reads the examples as they were before 15 December (commit 7ef66de), in the
forms this file quotes. The examples moved to the one scheme for every line that day
(LANGUAGE.md 3.3), and the reading parts catch up later (PLAN.md, section 2).

## 5.7 The rules (phase 2, started 26 November)

language.etale, at the top of the repo, holds every rule in one file that builds up in order:
each type uses only names defined above it, so the rules read from the first line to the
last. Every line keeps to the limits of 3.4, and the file is checked by its own
first part, the limits (tested in the engine's test list). A part is a run of types that do
one job; parts have no headings, since Etale has no comments, so the table at the end gives
the first type of each, in order. The parts and the names below are Claude's, to change at
review; the person has not reviewed them.

The parts:

1. limits: the limits of 3.4 (phase 1).
2. terms: every term a line can hold: a word (a number, a quoted text or a name), a path
   (`date.year`), a list used (`(stops)`, `(train.stops)`) and a list use (`(stops).count`,
   `(train.stops).first`), each as a Term with its first and last word. A Term is made for
   every place one could start, and the line around it decides which is meant: in
   `date.year is 2023` only the path is followed by a fact word. Term_Use and Name_Use mark
   the terms and names a definition or fact uses.
3. definitions: what follows a colon, or the right side of a fact, as a Definition
   from its first word to its last: a term, a range, an open range (`1..`) or a choice, whose
   members are found by a walk along the `|` marks.
4. compounds: a calculation (`hour * Minutes_Per_Hour`), a list declared
   (`(Stop... 1..)`, its count a Definition of its own) and a call, with its inputs found by
   a walk along the commas.
5. facts: a fact as its left term, its fact word and a Definition for its right side.
6. definition_ends and blocks: a type's line, a one-line definition, the items of
   a type, a field (starred or not, with its Definition), `impossible:` and texts such as
   `text:` and `european:`, and a claim. A definition after a colon ends at its line's last
   word, or just before `places` and its number (30 November).
7. fact_lines: where facts stand: under a case, under `impossible:`, after `given`,
   `where` and `until`, in a claim, with or without steps, and in a step.
8. settings: `places` at the end of a field's line, and the lines `wrap_at`, `unique`,
   `ordered by`, and the loop's `1.` and `2...`.
9. positions: a text's numbered positions, with `digits` or without, and a step that is
   a call.
10. uses: which names a term uses (the name, a path's first name, a list's inside), and
    a refusal for a path with two dots.
11. name_search and name_steps: a name is defined above where it is used. The
    search walks up the items of the name's own type, then the type's line, then the lines
    at the top of the file, and refuses the name if it reaches the first line without
    meeting it. True, False, Letter, Digit, Newline, Alphabetical and `previous` are not
    searched. The search starts at the item the name is in, so a field that names itself
    inside its own cases is not refused yet. Field_Use, Type_Use and Constant_Use link a name
    to the field, type or constant it means.
12. name_types, path_types, field_search, list_keys, call_names
    and call_inputs: what type a name means, and the names a path, a list's settings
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
13. values and operands: the value of a number, a quoted text, True or False,
    and of each one-line constant, worked out from numbers and constants above it
    (Day_Starts is 360).
14. The case tables, in case_facts, case_ranges, boundaries, starts, multiples,
    representatives, case_tests, choice_tests, case_walks, case_answers, case_overlaps,
    case_combinations and case_gaps. Each field a case reads is an input of the field worked out by cases: a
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
    Then case_values, case_members and case_outputs (30 November): a case's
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
    Then case_divisors, case_climbs, case_climb_steps and case_member_walks (30
    November): a case that no value can reach is refused at its line. Since each fact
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
15. classes and name_gaps: each word's class, which the reading of a line (16)
    goes by. A mark's class is its text, a number's is "number" and a quoted text's
    "quoted". A reserved word's class is the word itself, except that `divisible_by` and
    `not_divisible_by` are both "divides", and `count`, `sum`, `min`, `max`, `first` and
    `last` are all "list word"; True and False are classes of their own. Every other name
    is "name", `previous`, Letter, Digit, Newline and Alphabetical among them: name_gaps
    lists the 25 gaps between the reserved words in the order of their characters, and a
    name in a gap is a plain name.
16. states, reading, contexts, moves, and eleven tables: line_ways,
    item_ways, under_ways, definition_ways, term_ways, list_ways, call_ways, content_ways,
    fact_ways, left_ways and right_ways. A line is read word by word, and
    every word must fit. The reading is in one of 77 states, and the next word's class
    decides where it goes. Each state's table lists the classes that may come next, in the
    order of their characters, each with the state it leads to, and the class "end" where
    the line may end. Each entry names the class listed before it, so a word whose class
    falls between two listed classes, or after the last, is refused at its line (Not_Listed
    and Above_The_Top in moves). This is how a rule sees that a line reads as no form,
    since nothing is absent in a match. Where a line's reading starts depends on its depth
    and on the line it sits under (contexts): the top of a file, the items of a type,
    the lines under a field, under `impossible:`, under a text, under a claim, under a case,
    and under a `2...` line. A colon may follow a fact and end the line, and it is refused
    on a line that does not start with `claim`, so a claim with steps needs no states of
    its own. In the same way `places` and its number may end any definition or fact, and
    are refused on any line but a field's (Places_Outside_A_Field), so a field needs no
    states of its own (30 November).
17. line_shapes: which lines must have lines under them (a type's name line,
    `impossible:`, a text, a case, and a claim ending in a colon) and which may have none
    (a one-line definition, a position, `ordered by`, a claim with no colon, and every line
    under a field but a case and `2...`).
18. numbering: a numbered line's number is its place among the lines under the line it
    sits under, or one less after `ordered by`; and a loop is a `1.` line first under its
    field, then a `2...` line.
19. text_types: a type that is only a text holds only numbered positions, after an
    `ordered by` line if it has one, in one paragraph.
20. item_ranks, field_ranks, list_ranks and paragraphs: the paragraph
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
21. code_checks: the checks of 3.9 that need nothing but the lines: no raw number in a
    calculation, and at most three starred fields, which come first, so a fourth stands at
    place 4. And a name a file defines may not be a built-in name: Letter, Digit, Newline,
    Alphabetical or `previous` (True and False are already refused by the reading).
22. definition_forms, name_forms and under_fields: which lines may sit
    under which fields (3.3). Each definition gets one form, a text: "range" (an open range
    too), "choice", "calculation", "call", "declared list", and for a term its kind:
    "number", "quoted", "path", "list" (a list used) or "list use". A name takes the form of
    what it names: "field" for a field, "type" for a type, and for a one-line constant the
    form of the constant's own definition, so `out: Bit` is a choice and `x: Day_Starts` a
    calculation. Of the built-in names, Letter and Digit are a choice, and True, False and
    Newline a "value" (Claude's choice). A name that names nothing has no form, and is
    refused by the name search instead. Then under_fields refuses a line under a field
    whose form does not allow it, by the order of the forms' characters as the reading
    tables do (item 16): `where` under any form but "list"; `unique` and `ordered by` under
    any but "declared list" and "list"; a `1.` or `2...` line under any but "declared list";
    a case under any but "choice" and "range"; and `given` under a field ranked a value
    worked out (item 20). Under a field with a case under it, any line that is not a case
    is refused, whichever line comes first (Line_Beside_Cases, 30 November). On the eight
    examples every field gets exactly one form, checked with `made`.
23. value_holds, term_holds, list_holds, list_values,
    value_wraps, value_uses, value_marks, comparisons and
    value_checks: what a value holds, and the checks of 3.9 that need it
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
24. The claims (2 December), in 59 parts: claim_values, name_values and definition_values
    (what a fact says); statements, lookups and look_steps (what is known above a step);
    checks, verdicts and proofs; views, view_results, head_views and other_views; premises
    and premise_members; the fifteen ways, in case_ways, case_proofs, case_ends, searches,
    call_steps, fixed_tests, member_tests, fixed_values, inside_values, same_values,
    same_facts, chains, field_steps, remainder_steps, calculation_steps, own_remainders,
    step_results, filter_steps, filter_ends, where_ends, end_items and count_steps;
    citations, cited_givens, citation_verdicts, item_finds, citation_names and
    unknown_heads; induction, half_tests, half_calls, half_arguments, half_givens,
    half_expected, half_ends and half_verdicts; and instances, trials, evaluations,
    outcomes, case_trials, tried_claims, claim_kinds and claim_kind_ends.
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
25. Texts (3 December), in 67 parts. Reading: text_holders, text_classes, text_others,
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
    text_print_children, text_print_ends and text_print_lists.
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
26. What a refusal shows (3 December), in shown_values, shown_inputs and shown_names,
    read by the engine as 5.6 says. A field with two answers shows the two
    answers and, for each input either case reads, the values where both cases hold, which
    is exact, since each fact reads one input. A field with no answer shows the values its
    gap walk picked, followed back through the walk; where the walk's merged states have
    several paths into one state, the values of all of them are shown together, which can
    name more combinations than have no answer (none in the corpus; Claude's choice). A
    case no value reaches shows its input, and a claim tried on every value shows each try
    that fails, by its parts. The joint of two overlapping cases now also keeps each value
    where both hold (Both_Hold, in case_answers), and an Instance's `claim` is now
    its `from`, a claim or the text read.
27. Seams (3 December), in 15 parts: text_sites, text_choice_sites, text_atom_kinds,
    text_member_shapes, text_position_shapes, text_holder_shapes, text_holder_ends,
    text_entry_steps, text_walks, text_walk_steps, text_seam_starts, text_choice_rests,
    text_seam_ends, text_pairs and text_runs_on. A formatting is turned into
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

## Where each part starts

The parts of language.etale in order, each by its first type or constant.

| | Part | First line |
|---|---|---|
| 1 | limits | Max_Characters_In_A_Line |
| 2 | terms | Term_Kind |
| 3 | definitions | One |
| 4 | compounds | Operator_Word |
| 5 | facts | Order_Word |
| 6 | definition_ends | Definition_End |
| 7 | blocks | Type_Depth |
| 8 | fact_lines | Under_Item_Depth |
| 9 | settings | Field_Places |
| 10 | positions | Position |
| 11 | uses | Name_Term_Use |
| 12 | name_search | Built_In_Low |
| 13 | name_steps | Item_Step |
| 14 | name_types | Definition_Type |
| 15 | path_types | Previous_Type |
| 16 | field_search | Field_Search |
| 17 | list_keys | Setting_Key |
| 18 | call_names | Called_Type |
| 19 | call_inputs | Input_Search |
| 20 | values | Representative_Value |
| 21 | operands | Operand |
| 22 | case_facts | Use_Code |
| 23 | case_ranges | Constant_Right |
| 24 | boundaries | Boundary |
| 25 | starts | Start |
| 26 | multiples | Multiple |
| 27 | representatives | Multiple_Step |
| 28 | case_tests | Fact_Result |
| 29 | choice_tests | Range_Test |
| 30 | case_walks | Miss_End |
| 31 | case_answers | Joint |
| 32 | case_overlaps | Upper_Next |
| 33 | case_combinations | Combination |
| 34 | case_gaps | Failed_Now |
| 35 | case_values | Field_Definition |
| 36 | case_members | Member_Walk |
| 37 | case_outputs | Number_Miss |
| 38 | case_divisors | Case_Read |
| 39 | case_climbs | Divisors_Clash |
| 40 | case_climb_steps | Climb_To_Value |
| 41 | case_member_walks | Fail_Through |
| 42 | classes | Kept_Low |
| 43 | name_gaps | Name_Gap |
| 44 | states | Top_Line |
| 45 | reading | Next_Word |
| 46 | line_ways | In_Top_Line |
| 47 | item_ways | In_Item_Colon |
| 48 | under_ways | In_Places |
| 49 | definition_ways | In_After_Number |
| 50 | term_ways | In_Final_Name |
| 51 | list_ways | In_List_Close |
| 52 | call_ways | In_Argument |
| 53 | content_ways | In_Value |
| 54 | fact_ways | In_Fact |
| 55 | left_ways | In_Left_Path |
| 56 | right_ways | In_In_Number |
| 57 | contexts | Lines_Context |
| 58 | moves | Move |
| 59 | line_shapes | Empty_Type |
| 60 | numbering | Numbered_Line |
| 61 | text_types | Item_Family |
| 62 | item_ranks | Starred_Order |
| 63 | field_ranks | Ranges |
| 64 | list_ranks | Bare_List |
| 65 | paragraphs | Rank_Pair |
| 66 | code_checks | Max_Starred_Inputs |
| 67 | definition_forms | Definition_Form |
| 68 | name_forms | Built_In_Choices |
| 69 | under_fields | Given_Outside_A_Part |
| 70 | value_holds | Text_Kind_Held |
| 71 | term_holds | Term_Definition_Holds |
| 72 | list_holds | Count_Holds |
| 73 | list_values | Term_Definition_Is_List |
| 74 | value_wraps | Field_Wraps |
| 75 | value_uses | Key_Wraps |
| 76 | value_marks | Calculation_Uses |
| 77 | comparisons | Compared_Side |
| 78 | value_checks | Head_Not_A_Record |
| 79 | claim_values | Million |
| 80 | name_values | Built_In_Types |
| 81 | definition_values | List_Name_Value |
| 82 | statements | Statement |
| 83 | lookups | Value_Pair |
| 84 | look_steps | Lower_Line |
| 85 | checks | By_Case |
| 86 | verdicts | Ways_Start |
| 87 | proofs | Proof_Walk |
| 88 | views | Fixed_Kinds |
| 89 | view_results | Back_View |
| 90 | head_views | Plain_Kept |
| 91 | other_views | Where_Item_Moved |
| 92 | premises | Choice_Place |
| 93 | premise_members | Premise_Members_Start |
| 94 | case_ways | Case_Way |
| 95 | case_proofs | Case_Search_End |
| 96 | case_ends | Case_Fact_Blocked |
| 97 | searches | Line_Search |
| 98 | call_steps | Call_Way |
| 99 | fixed_tests | Fixed_Test |
| 100 | member_tests | Member_Start |
| 101 | fixed_values | Fixed_Way |
| 102 | inside_values | Fixed_Fails |
| 103 | same_values | Inside_Tested |
| 104 | same_facts | Same_Facts_Start |
| 105 | chains | Chain_Way |
| 106 | field_steps | Chain_Missed |
| 107 | remainder_steps | Remainder_Field |
| 108 | calculation_steps | Taking_Away_Unfit |
| 109 | own_remainders | Own_Fit |
| 110 | step_results | Dividing_Result |
| 111 | filter_steps | Filter_Way |
| 112 | filter_ends | Filter_Unsourced |
| 113 | where_ends | Where_Met |
| 114 | end_items | End_Item_Way |
| 115 | count_steps | Count_Use |
| 116 | citations | Citation |
| 117 | cited_givens | Cited_Given_Seen |
| 118 | citation_verdicts | Citation_Follows |
| 119 | item_finds | Item_Find |
| 120 | citation_names | Cited_Type |
| 121 | unknown_heads | Check_Left_Head |
| 122 | induction | First_Half |
| 123 | half_tests | Claim_Piece |
| 124 | half_calls | Half_Not_Called |
| 125 | half_arguments | Argument_Walk_Start |
| 126 | half_givens | Half_Before |
| 127 | half_expected | Hypothesis |
| 128 | half_ends | Given_Against_Hypothesis |
| 129 | half_verdicts | Half_Walk_On |
| 130 | instances | Base_Eight |
| 131 | trials | Trial_Part |
| 132 | evaluations | Instance_Argument |
| 133 | outcomes | Evaluated_Outcome |
| 134 | case_trials | Case_Trial_Fact |
| 135 | tried_claims | Tried_Claim |
| 136 | claim_kinds | Not_Tried |
| 137 | claim_kind_ends | Alone_Past |
| 138 | definition_uses | Definition_Use |
| 139 | text_holders | Text_Holder |
| 140 | text_classes | Upper_Code |
| 141 | text_others | Control_Code |
| 142 | text_class_misses | Class_Want |
| 143 | text_code_misses | Code_Want |
| 144 | text_reads | Furthest_Read |
| 145 | text_steps | Through_Next |
| 146 | text_positions | Position_Content |
| 147 | text_quotes | Quote_Want |
| 148 | text_quote_reads | Quote_Miss |
| 149 | text_numbers | Max_Count_For_An_Open_Range |
| 150 | text_digits | Zero_Code |
| 151 | text_digit_runs | Digit_Run_Want |
| 152 | text_number_ends | Exact_End |
| 153 | text_fractions | Fraction_Run |
| 154 | text_lists | List_Position |
| 155 | text_items | List_Through |
| 156 | text_item_ends | List_Ended |
| 157 | text_members | Class_Item_Want |
| 158 | text_type_reads | Type_Position |
| 159 | text_choices | Choice_Want |
| 160 | text_choice_members | Member_Got |
| 161 | text_choice_ends | Choice_Got |
| 162 | text_choice_steps | Scan_Got_Further |
| 163 | text_choice_outcomes | Choice_Position_Got |
| 164 | text_unread | Text_Unread |
| 165 | text_sites | Number_Atom |
| 166 | text_choice_sites | Choice_Item_Site |
| 167 | text_atom_kinds | Digit_Atom |
| 168 | text_member_shapes | Quoted_Member_Shape |
| 169 | text_position_shapes | Member_Position_Last |
| 170 | text_holder_shapes | Ends_After |
| 171 | text_holder_ends | Holder_Empty |
| 172 | text_entry_steps | Max_Occurrence_Depth |
| 173 | text_walks | Atom_In_Occurrence |
| 174 | text_walk_steps | Ahead_Quote |
| 175 | text_seam_starts | Choice_Seam_Before |
| 176 | text_choice_rests | Choice_Rest |
| 177 | text_seam_ends | Seam_End |
| 178 | text_pairs | Item_Reads |
| 179 | text_runs_on | List_Runs_On |
| 180 | text_used | Used_Whole |
| 181 | text_instances | Read_Instance |
| 182 | text_places | Max_Decimal_Places |
| 183 | text_ranges | Read_Number |
| 184 | text_checks | Wrong_Places |
| 185 | text_member_ends | Not_In_Choice |
| 186 | text_nested | Nested_Value |
| 187 | text_list_used | Used_List_Through |
| 188 | text_list_values | Instance_List |
| 189 | text_choice_values | Quoted_Member |
| 190 | case_trial_ins | Case_Trial_In_Fact |
| 191 | text_loops | Loop_Argument |
| 192 | text_calculations | Calculated_Field |
| 193 | text_wraps | Unwrapped_Value |
| 194 | text_spans | Span_Compare |
| 195 | text_span_ends | Span_Lengths_Differ_Above |
| 196 | text_filters | Filtered_Field |
| 197 | text_filter_steps | Filter_Kept_Step |
| 198 | text_where | Where_Fact |
| 199 | text_where_values | Item_Path_Value |
| 200 | text_where_spans | Where_Span_Holds |
| 201 | text_where_ins | Where_In_Choice |
| 202 | text_joins | Path_List_Field |
| 203 | text_join_steps | Join_Item_Step |
| 204 | text_in_lists | In_List_Fact |
| 205 | text_in_list_ends | In_List_End |
| 206 | text_uniques | Unique_Item_Key |
| 207 | text_orders | Path_Order_Inner |
| 208 | text_alphabetical | Upper_Offset |
| 209 | text_alphabetical_steps | Alphabetical_Later_First |
| 210 | text_impossible | Impossible_Try |
| 211 | text_impossible_ins | Impossible_In_Fact |
| 212 | text_sizes | Printed |
| 213 | text_size_steps | Negative_Size_Start |
| 214 | text_print_steps | Print_Root |
| 215 | text_prints | Print_Quoted |
| 216 | text_print_numbers | Plain_Size_Want |
| 217 | text_print_decimals | Print_Decimal_Number |
| 218 | text_print_children | Child_Print |
| 219 | text_print_ends | Block_Child_End |
| 220 | text_print_lists | List_Print |
| 221 | shown_values | Shown_Refusal |
| 222 | shown_inputs | Upper_Read_Shown |
| 223 | shown_names | Climb_Stops |
