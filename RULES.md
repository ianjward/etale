# The rules

Section 5.7 of the plan: language.etale, Etale's rules, part by part. What they give on the
corpus is in tests/README.md, and what comes next for them is in PLAN.md. PLAN.md is the
plan's core and says which file holds each section.

language.etale reads the examples in the one scheme for every line (LANGUAGE.md 3.3): each line
is a head, a colon and its entries, which the engine hands over as facts (ENGINE.md 5.3). Its
own lines are still in the forms before 15 December, until they move (PLAN.md, section 2). It
still checks case tables, which version 1 replaced with named types on 21 December.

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
2. classes: each word's class, and each line's head. A mark's class is its text, a number's
   is "number" and a quoted text's "quoted". A reserved word's class is the word itself,
   except that `divisible_by` and `not_divisible_by` are both "divides", and `count`, `sum`,
   `min`, `max`, `first` and `last` are all "list word"; True and False are classes of their
   own. Every other name is "name", `previous`, `each`, Letter, Digit, Newline and
   Alphabetical among them, or "text name" when it starts with `text_`, so a second text such
   as `text_european` is told from a field: the name gaps list the 26 gaps between the
   reserved words in the order of their characters, two of them for names that start with
   `text_`. A line's head has a class too: a head of one word has its word's class, but a
   list word heads a line as itself (`count:`, `first:`); a name with `*` after it is
   "starred"; any other head of two words is "long head", which no line may have; and a head
   of three words or more is refused.
3. terms: every term an entry can hold: a word (a number, a quoted text or a name), a path
   (`date.year`), a list used (`[stops]`, `[train.stops]`) and a list use (`[stops].count`,
   `[train.stops].first`), each as a Term with its first and last word. A Term is made for
   every place one could start, and the line around it decides which is meant: in
   `date.year is 2023` only the path is followed by a fact word. Term_Use and Name_Use mark
   the terms and names a definition or fact uses.
4. definitions: an entry, or the right side of a fact, as a Definition from its first word to
   its last: a term, a range, an open range (`1..`) or a choice, whose members are found by a
   walk along the `|` marks. A list in square brackets with one name in it reads the same
   whether it is declared or used, so the lines under it decide: it is a list declared
   (`[Stop]`) when its line has `count:` first under it, and a list used (`[stops]`) when its
   line has nothing under it or anything else first, or when it holds a path
   (`[trains.stops]`). A list used is a Term_Definition; at the top of a file square brackets
   are a type's positions, never a list used.
5. compounds: a calculation (`hour * Minutes_Per_Hour`, and `%`, what is left over after
   dividing), a list declared (`[Stop]`, its count the Definition on the `count:` line under
   it) and a call, with its inputs found by a walk along the commas.
6. facts: a fact as its left term, its fact word and a Definition for its right side.
7. blocks: a type's line, a record type (a name with lines under it) or a type that is only a
   text (its positions in square brackets on its line); a one-line definition; a field
   (starred or not, with its Definition); `impossible:` and texts such as `text:` and
   `text_european:`; and a claim.
8. fact_lines: where facts stand: each entry of a case, each entry of an `impossible:` line,
   after `where:` and `until:`, in a claim, with or without steps, and in a `step:` line. A
   `where:` line is a given when it sits under a part (its field's definition starts with a
   name), and a filter when it sits under a list used (with `[`).
9. settings: `in:`, `unique:`, `ordered_by:`, `first:` and `then:` under a field;
   `text_length:` under a number's range; `compared_by:` under a type that is only a text.
10. positions: a text's positions, in square brackets on a `text:` line or on the line of a
    type that is only a text, found by a walk along the commas, each with its place. A type
    such as `Sku_Letters: [Letter]` with `count: 3` under it has one position, the whole list.
    A type whose positions are more than one entry may not have `count:` under it.
11. uses: which names a term uses (the name, a path's first name, a list's inside), and
    a refusal for a path with two dots.
12. name_search and name_steps: a name is defined above where it is used. The
    search walks up the items of the name's own type, then the type's line, then the lines
    at the top of the file, and refuses the name if it reaches the first line without
    meeting it. True, False, Letter, Digit, Newline, Alphabetical, `previous` and `each` are
    not searched. The search starts at the item the name is in, so a field that names itself
    inside its own cases is not refused yet. Field_Use, Type_Use and Constant_Use link a name
    to the field, type or constant it means.
13. name_types, path_types, field_search, list_keys, call_names
    and call_inputs: what type a name means, and the names a path, a list's settings
    and a call give (30 November). A definition, or a term, has the type whose fields its
    values have: a type's name (`due: Time`), a call (`ab: Xor(...)`), the item of a declared
    list (`[Stop]`), or the type of what a name, a path or a list used names, so
    `all_stops: [trains.stops]` holds Stops. Inside a type, a name has the type of the field
    it names; `previous` and `each` have the item of the list whose line they sit under; and
    a type's own name, as in `where: each.delay_minutes > Train.max_delay_minutes`, is that
    type. A path's second name must be a field of that type: a search walks down the type's
    items from the first, and refuses the path at the last one if none has the name, or where
    the one that has it is a text such as `text_european:`. A path through a list names a
    field of its items, so `[stops.delay_minutes]` is every stop's delay. The name on a
    `unique:` or `ordered_by:` line is searched for among the fields of the list's items the
    same way, and in `ordered_by: due.minutes_since_midnight`, `minutes_since_midnight` is
    then searched for in `due`'s type. A call in a field's definition or in a loop is checked both
    ways: each starred field of the type it calls is looked for among its inputs, walking
    along the commas, and each input is searched for among the type's fields and must be a
    starred one. A step's call cites a claim and gives the claim's parts, which are not
    starred, so it waits for the claims (3.8).
14. values and operands: the value of a number, a quoted text, True or False,
    and of each one-line constant, worked out from numbers and constants above it
    (Day_Starts is 360), `%` among them.
15. The case tables, in case_facts, case_ranges, boundaries, starts, multiples,
    representatives, case_tests, choice_tests, case_walks, case_answers, case_overlaps,
    case_combinations and case_gaps. Each field a case reads is an input of the field worked out by cases: a
    field of the same type, or a list's count. Each input gets representative values: the
    members of its choice (or of a one-line choice it names, as Bit); for a range (its own,
    or one it names, as `year: Year`, and 0 up to the divisor for a value worked out with
    `%`), its low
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
16. The reading of entries and the layout list, in states, reading, definition_ways,
    list_ways, call_ways, fact_ways, step_ways, text_ways, limit_ways, layouts,
    definition_forms, name_forms, holders and moves. The head of a line is not read word by word: what it may
    be depends only on the line it sits under, as LANGUAGE.md 3.3 lists. So the list of which
    head may sit under which is a table of its own, the layout list: each kind of line that
    holds others lists, in the order of their characters, the classes of the heads that may
    sit under it, each with the state its entries are read from. The kinds are the top of the
    file, a record type, a type that is only a text, a one-line range, a claim, a field by
    its definition's form (a choice or a range, a value worked out, a list declared, a list
    used, a part) and a leaf, which holds nothing: a one-line definition other than a range,
    `impossible:`, a text, a call or a value, and every line two steps deep. A head whose class
    is not listed under its line's kind is refused (Head_Not_Listed and Head_Above_The_Top), so
    a `where:` under a value worked out, a case under a list, or a `step:` outside a claim is
    refused at its line. A field's kind comes from its definition's form (definition_forms
    and name_forms): "range" (an open range too), "choice", "calculation", "call", "declared
    list", and for a term its kind: "number", "quoted", "path", "list" (a list used) or "list
    use"; a name takes the form of what it names: "field" for a field, "type" for a type, and
    for a one-line constant the form of the constant's own definition, so `out: Bit` is a
    choice; Letter and Digit are a choice, and True, False and Newline a "value".
    Each entry is then read word by word from that state, and every word must fit: the
    reading is in one of 59 states, and the next word's class decides where it goes. Each
    state's table lists the classes that may come next, in the order of their characters,
    each with the state it leads to, and the class "end" where the entry may end. Each row
    names the class listed before it, so a word whose class falls between two listed
    classes, or after the last, is refused at its line (Not_Listed and Above_The_Top in
    moves), and so is an entry that ends where "end" is not listed. This is how a rule sees
    that an entry reads as no form, since nothing is absent in a match. The states read only
    what is inside an entry: a definition, a list, a call, a fact, a step, a text's
    positions, a count, an `in:` range or a `text_length:`.
17. line_shapes and list_orders: a type's line with nothing under it, a line under a type
    with no entries, a line with no head, and a line with more than one entry whose head
    takes one (all but a case and `impossible:`) are refused. Under a list, `count:` comes
    first, `then:` right after `first:`, `until:` right after `then:`, and nothing but the
    loop's lines after `first:` (3.4).
18. item_ranks, field_ranks, list_ranks and paragraphs: the paragraph order of 3.4. Each
    item of a type is ranked a starred part, a part read from the text, a value worked out,
    `impossible:`, the claim, or a text. A field's rank comes from its definition: a range, a
    choice, a type, a constant, a number, a quoted text or a declared list is a part; a
    calculation, a call, a path, a copy of a field, a list used or a list use is worked out,
    and so is a field worked out by cases. A declared list whose last line under it is
    `until:` is worked out, as binary_conversion's divisions, since no text ends it; one
    without is read from the text, as the trip's legs. Of two items one after the other, the
    lower may not be of an earlier kind, a starred part may not follow a part that is not
    starred, and two kinds never share a paragraph. A field worked out by cases, and each
    text, is a paragraph of its own.
19. code_checks: the checks of 3.9 that need nothing but the lines: no raw number in a
    calculation; at most three starred fields, which come first, so a fourth stands at place
    4; a name a file defines may not be a built-in name (Letter, Digit, Newline,
    Alphabetical, `previous` or `each`); and a part, starred or read from a text, is typed by
    a name, so `units: 1..10` with no cases under it is refused.
20. under_fields: a list used whose name is a type's, as `stops: [Stop]` with no `count:`
    under it, a list declared whose item is a field, and a `where:` beside cases are refused.
21. value_holds, term_holds, list_holds, list_values,
    value_wraps, value_uses, value_marks, comparisons and
    value_checks: what a value holds, and the checks of 3.9 that need it
    (30 November). Each definition and each term holds a number, a text, an alphabetical
    text (one in Alphabetical order), a quoted text, a truth (True or False), or a record. A
    range, a calculation, a count and a sum hold a number; a call, and a type with fields, a
    record; a type that is only a text, a text, or an alphabetical one if it has
    `compared_by: Alphabetical` under it; a choice what its members hold, a quoted member counting as a
    text; and a name, a path, a list used, `first`, `last`, `min` and `max` hold what they
    name. A list holds what its items hold, and is marked as a list: a list declared or
    used, a name or a path for one, and a path through one. A field worked out with `%`
    wraps, and so does a copy of it, a path to it and a list of it. The checks: a path's
    first name holds a record; what arithmetic uses holds a number; a comparison's sides are
    two numbers, two alphabetical texts, or an alphabetical text and a quoted one; what
    `min`, `max` or `ordered_by:` compares is a number or an alphabetical text, and does not
    wrap; a side that wraps is compared only with a fixed value; no list is used as one
    value; and a field with an `in:` line holds a number and is not a list.
22. The claims (2 December), in 59 parts: claim_values, name_values and definition_values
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
    statement. What is known: the givens (the `where:` lines under a claim's parts) and the
    steps above a step. A question walks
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
    along the cases. The number rules that read a field (a range's low end, a remainder
    with `%`, a calculation) find it in the type of the claim's part or field that the fact starts
    with. Views see a fact written in one
    type's names in a claim's names: a case's facts from the claim's part (`year
    divisible_by 4` seen from `date` is `date.year divisible_by 4`), a filter's `where`
    facts from the item and the list's holder (`each.status` seen from `stop` is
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
    Induction: a claim with no steps whose part is given `in` a list built with `first:` and
    `then:` looks for each half by walking the types above it in order, with a search of each
    type's items by name. A type is a half when its claim says the same as the whole claim,
    it has a field with the name of the whole claim's item, made by the loop line's call
    (each input compared in the loop's own names, so the half's other part of the item's
    type stands for `previous`), and its given lines are only those allowed: none in the
    first half, and in the second only the claim about the part standing for `previous`,
    and the opposite of the `until:` fact (Claude's reading of 3.8). With no half for one of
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
23. Texts (3 December), in 66 parts. Reading: text_holders, text_classes, text_others,
    text_class_misses, text_code_misses, text_reads, text_steps, text_positions,
    text_quotes, text_quote_reads, text_numbers, text_digits, text_digit_runs,
    text_number_ends, text_fractions, text_lists, text_items, text_item_ends, text_members,
    text_type_reads, text_choices, text_choice_members, text_choice_ends,
    text_choice_steps, text_choice_outcomes and text_unread. Values: text_used,
    text_instances, text_nested, text_list_used, text_list_values, text_choice_values,
    text_loops, text_calculations and case_trial_ins. Lists worked out:
    text_spans, text_span_ends, text_filters, text_filter_steps, text_where,
    text_where_values, text_where_spans, text_where_ins, text_joins, text_join_steps,
    text_in_lists and text_in_list_ends. Refusals: text_places, text_ranges, text_checks,
    text_member_ends, text_impossible, text_impossible_ins, text_uniques, text_orders,
    text_alphabetical and text_alphabetical_steps. Printing: text_sizes, text_size_steps,
    text_print_steps, text_prints, text_print_numbers, text_print_decimals,
    text_print_children, text_print_ends and text_print_lists.
    Reading (lazy since later on 3 December, 3.9): a type reads with its `text:` line, or
    with the positions on its line if it is only a text. The type Input_Text names is
    wanted at the first character, and a type wanted at a place reads its positions in
    order, each wanted where the one before it ended. Every want ends in one of two facts:
    what it read, and where that ends, or that it does not read. A quoted text matches
    character by character. A field that is a number takes a minus if one is there, then
    every digit it can, up to exactly as many as its type's `text_length:` says, and fails
    with fewer than it needs; with no `text_length:` it then takes a point and the digits
    after it, when a digit follows the point. `Letter`, `Digit` or `Newline` is one
    character of that class. A field whose type has a text reads that type there, and so
    does a position that names a type that is only a text, as `Sku_Letters` in `Sku`. A choice, of quoted texts for a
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
    places, the places of its range's end with more of them, so 19.99 in `0.00..9999.99` is
    1999; a field read as a quoted text holds the text;
    a field whose type has a text holds that type's Instance; and a type that is only a
    text is an Instance whose value is its text: two such values are the same when their
    characters are, compared one by one. A list keeps its items in order, with a count. A
    loop's `first:` line gives the first item its starred fields, worked out on the list's
    owner, and the `then:` line gives each later one its own, `previous` being the item
    before it. A calculation asks its two sides of the instance, and `+`, `-`, `*`, an
    exact `/` and `%`, the remainder, give its value. Fields worked out by cases
    are tried as in item 24, now with `in` a choice, a range or an open range too. A
    filter keeps, in order, the items of its list for which every `where:` fact holds, and
    drops one when a fact fails, so its count is known: a fact compares two values, a
    value with a choice's members, or a text with each text of a list, and a path in it
    names the list's item as `each`, or the value the line is in by its type's name.
    `[trains.stops]` joins every train's stops in order, `[index.station]` is each entry's
    station, and
    `.count` is asked of a list in facts.
    Refusals, each naming the Etale line and the character where the refused value starts
    (3.9): a number outside its field's range (its ends scaled to the field's places), with
    other places than its field's, or not one of its field's choice; an `impossible:`
    line whose facts all hold; under `unique:`, a second item with the same value; and
    under `ordered_by:`, an item whose key comes before the one above it, numbers by value
    and texts in Alphabetical order (3.6: a space before any letter, a capital and a small
    letter counting the same, and a name that starts a longer one first).
    Printing: an accepted text is printed with the text Input_Text names (`text` unless the
    command line names another, such as `text_european`), and each value inside it with its
    type's `text:` line: a quoted text, a number with leading zeros up to its type's
    `text_length:` and a point at its places, `Newline`, a text that was read as it was read,
    and a list item by item. Each piece is a Printed_Character at its place in the printed
    text, worked out by a walk through the positions in order.
    Not yet (still to come, below): a worked-out value is not rounded to its places, and
    arithmetic on values with places does not scale them, so `average_delay` is not right;
    and `.sum`, `.min`, `.max`, `.first` and `.last` are not worked out for texts. None of
    these is in a verdict of section 6.
24. What a refusal shows (3 December), in shown_values, shown_inputs and shown_names,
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
25. Seams (3 December), in 15 parts: text_sites, text_choice_sites, text_atom_kinds,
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
    list with no set count, a number with no `text_length:`, or two members of a choice, in each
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
| 2 | classes | One |
| 3 | terms | Term_Kind |
| 4 | definitions | Choice_Word |
| 5 | compounds | Operator_Word |
| 6 | facts | Order_Word |
| 7 | blocks | Type_Depth |
| 8 | fact_lines | Case_Classes |
| 9 | settings | Setting_Line |
| 10 | positions | Text_Holder |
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
| 35 | case_values | Scaled_Word |
| 36 | case_members | Member_Walk |
| 37 | case_outputs | Number_Miss |
| 38 | case_divisors | Case_Read |
| 39 | case_climbs | Divisors_Clash |
| 40 | case_climb_steps | Climb_To_Value |
| 41 | case_member_walks | Fail_Through |
| 42 | states | One_Line |
| 43 | reading | Next_Word |
| 44 | definition_ways | In_One_Line |
| 45 | list_ways | In_List_Open |
| 46 | call_ways | In_Call_Open |
| 47 | fact_ways | In_Fact |
| 48 | step_ways | In_Step_Fact |
| 49 | text_ways | In_Positions |
| 50 | limit_ways | In_Counting |
| 51 | layouts | Under_Top |
| 52 | definition_forms | Ranges |
| 53 | name_forms | Built_In_Choices |
| 54 | holders | Holder_Kind |
| 55 | moves | Move |
| 56 | line_shapes | Empty_Type |
| 57 | list_orders | Count_Not_First |
| 58 | item_ranks | Starred_Order |
| 59 | field_ranks | Setting_Low |
| 60 | list_ranks | Declared_List_Rank |
| 61 | paragraphs | Rank_Pair |
| 62 | code_checks | Max_Starred_Inputs |
| 63 | under_fields | List_Of_A_Type |
| 64 | value_holds | Text_Kind_Held |
| 65 | term_holds | Term_Definition_Holds |
| 66 | list_holds | Count_Holds |
| 67 | list_values | Term_Definition_Is_List |
| 68 | value_wraps | Field_Wraps |
| 69 | value_uses | Key_Wraps |
| 70 | value_marks | Calculation_Uses |
| 71 | comparisons | Compared_Side |
| 72 | value_checks | Head_Not_A_Record |
| 73 | claim_values | Million |
| 74 | name_values | Built_In_Types |
| 75 | definition_values | List_Name_Value |
| 76 | statements | Statement |
| 77 | lookups | Value_Pair |
| 78 | look_steps | Lower_Line |
| 79 | checks | By_Case |
| 80 | verdicts | Ways_Start |
| 81 | proofs | Proof_Walk |
| 82 | views | Fixed_Kinds |
| 83 | view_results | Back_View |
| 84 | head_views | Plain_Kept |
| 85 | other_views | Where_Item_Moved |
| 86 | premises | Choice_Place |
| 87 | premise_members | Premise_Members_Start |
| 88 | case_ways | Case_Way |
| 89 | case_proofs | Case_Search_End |
| 90 | case_ends | Case_Fact_Blocked |
| 91 | searches | Line_Search |
| 92 | call_steps | Call_Way |
| 93 | fixed_tests | Fixed_Test |
| 94 | member_tests | Member_Start |
| 95 | fixed_values | Fixed_Way |
| 96 | inside_values | Fixed_Fails |
| 97 | same_values | Inside_Tested |
| 98 | same_facts | Same_Facts_Start |
| 99 | chains | Chain_Way |
| 100 | field_steps | Chain_Missed |
| 101 | remainder_steps | Remainder_Field |
| 102 | calculation_steps | Taking_Away_Unfit |
| 103 | own_remainders | Own_Fit |
| 104 | step_results | Dividing_Result |
| 105 | filter_steps | Filter_Way |
| 106 | filter_ends | Filter_Unsourced |
| 107 | where_ends | Where_Met |
| 108 | end_items | End_Item_Way |
| 109 | count_steps | Count_Use |
| 110 | citations | Citation |
| 111 | cited_givens | Cited_Given_Seen |
| 112 | citation_verdicts | Citation_Follows |
| 113 | item_finds | Item_Find |
| 114 | citation_names | Cited_Type |
| 115 | unknown_heads | Check_Left_Head |
| 116 | induction | First_Half |
| 117 | half_tests | Claim_Piece |
| 118 | half_calls | Half_Not_Called |
| 119 | half_arguments | Argument_Walk_Start |
| 120 | half_givens | Half_Before |
| 121 | half_expected | Hypothesis |
| 122 | half_ends | Given_Against_Hypothesis |
| 123 | half_verdicts | Half_Walk_On |
| 124 | instances | Base_Eight |
| 125 | trials | Trial_Part |
| 126 | evaluations | Instance_Argument |
| 127 | outcomes | Evaluated_Outcome |
| 128 | case_trials | Case_Trial_Fact |
| 129 | tried_claims | Tried_Claim |
| 130 | claim_kinds | Not_Tried |
| 131 | claim_kind_ends | Alone_Past |
| 132 | definition_uses | Definition_Use |
| 133 | text_holders | Reading_Holder |
| 134 | text_classes | Upper_Code |
| 135 | text_others | Control_Code |
| 136 | text_class_misses | Class_Want |
| 137 | text_code_misses | Code_Want |
| 138 | text_reads | Furthest_Read |
| 139 | text_steps | Through_Next |
| 140 | text_positions | Position_Content |
| 141 | text_quotes | Quote_Want |
| 142 | text_quote_reads | Quote_Miss |
| 143 | text_numbers | Max_Count_For_An_Open_Range |
| 144 | text_digits | Zero_Code |
| 145 | text_digit_runs | Digit_Run_Want |
| 146 | text_number_ends | Exact_End |
| 147 | text_fractions | Fraction_Run |
| 148 | text_lists | List_Position |
| 149 | text_items | List_Through |
| 150 | text_item_ends | List_Ended |
| 151 | text_members | Class_Item_Want |
| 152 | text_type_reads | Type_Position |
| 153 | text_choices | Choice_Want |
| 154 | text_choice_members | Member_Got |
| 155 | text_choice_ends | Choice_Got |
| 156 | text_choice_steps | Scan_Got_Further |
| 157 | text_choice_outcomes | Choice_Position_Got |
| 158 | text_unread | Text_Unread |
| 159 | text_sites | Number_Atom |
| 160 | text_choice_sites | Choice_Item_Site |
| 161 | text_atom_kinds | Digit_Atom |
| 162 | text_member_shapes | Quoted_Member_Shape |
| 163 | text_position_shapes | Member_Position_Last |
| 164 | text_holder_shapes | Ends_After |
| 165 | text_holder_ends | Holder_Empty |
| 166 | text_entry_steps | Max_Occurrence_Depth |
| 167 | text_walks | Atom_In_Occurrence |
| 168 | text_walk_steps | Ahead_Quote |
| 169 | text_seam_starts | Choice_Seam_Before |
| 170 | text_choice_rests | Choice_Rest |
| 171 | text_seam_ends | Seam_End |
| 172 | text_pairs | Item_Reads |
| 173 | text_runs_on | List_Runs_On |
| 174 | text_used | Used_Whole |
| 175 | text_instances | Read_Instance |
| 176 | text_places | Max_Decimal_Places |
| 177 | text_ranges | Read_Number |
| 178 | text_checks | Wrong_Places |
| 179 | text_member_ends | Not_In_Choice |
| 180 | text_nested | Nested_Value |
| 181 | text_list_used | Used_List_Through |
| 182 | text_list_values | Instance_List |
| 183 | text_choice_values | Quoted_Member |
| 184 | case_trial_ins | Case_Trial_In_Fact |
| 185 | text_loops | Loop_Argument |
| 186 | text_calculations | Calculated_Field |
| 187 | text_spans | Span_Compare |
| 188 | text_span_ends | Span_Lengths_Differ_Above |
| 189 | text_filters | Filtered_Field |
| 190 | text_filter_steps | Filter_Kept_Step |
| 191 | text_where | Where_Fact |
| 192 | text_where_values | Item_Path_Value |
| 193 | text_where_spans | Where_Span_Holds |
| 194 | text_where_ins | Where_In_Choice |
| 195 | text_joins | Path_List_Field |
| 196 | text_join_steps | Join_Item_Step |
| 197 | text_in_lists | In_List_Fact |
| 198 | text_in_list_ends | In_List_End |
| 199 | text_uniques | Unique_Item_Key |
| 200 | text_orders | Path_Order_Inner |
| 201 | text_alphabetical | Upper_Offset |
| 202 | text_alphabetical_steps | Alphabetical_Later_First |
| 203 | text_impossible | Impossible_Try |
| 204 | text_impossible_ins | Impossible_In_Fact |
| 205 | text_sizes | Printed |
| 206 | text_size_steps | Negative_Size_Start |
| 207 | text_print_steps | Print_Root |
| 208 | text_prints | Print_Quoted |
| 209 | text_print_numbers | Plain_Size_Want |
| 210 | text_print_decimals | Print_Decimal_Number |
| 211 | text_print_children | Child_Print |
| 212 | text_print_ends | Block_Child_End |
| 213 | text_print_lists | List_Print |
| 214 | shown_values | Shown_Refusal |
| 215 | shown_inputs | Upper_Read_Shown |
| 216 | shown_names | Climb_Stops |
