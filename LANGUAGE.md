# Etale version 1: the language

Sections 3 and 4 of the plan: the forms of version 1, what they mean, how claims are proved
and what is checked, and the frozen core every form is sugar for. What each example must
accept and refuse is in tests/README.md (section 6). PLAN.md is the plan's core and says
which file holds each section.

## 3. The language, version 1

### 3.1 The examples and Etale's own file are the definition

Version 1 is the eight files in examples/ and Etale's definition of itself,
language_new.etale, exactly as written (the person, 22 December). A form that none of them uses
is not in version 1, but for `.min` and `.last`, which stay as the partners of `.max` and
`.first`. A change to a form starts as a change to an example. What each example means, and
what it must accept and refuse, is in section 6.

Why it can be small: every geometric rule has one shape, given some facts, then what follows. A
file stands for a restricted Lisp: a type is a list of lines, a line is a head and its entry, and
a fact is a list of words. Every line has one shape too, a head, a colon, then one entry, and
the lines under a head limit it in the same shape (3.3, chosen 14 and 15 December). Indentation
stands for the brackets between lines one to one, as wisp does for Scheme. On a line, square
brackets hold a run of items in order and round brackets a call, and brackets never go inside
brackets. So what a person reads is exactly what is checked.

Not yet true on 16 December: the examples moved to the scheme on 15 December, with the test
engine's reader, and language.etale reads them from 16 December, but the mistakes in tests/
that copy them still use the forms before it, so the corpus fails until they catch up
(PLAN.md).

### 3.2 Blocks

- A one-line definition: a value (`Minutes_Per_Hour: 60`), a calculation of constants
  (`Minutes_Per_Day: Hours_Per_Day * Minutes_Per_Hour`), a range (`Units: 1..1000`), a choice
  (`Name_Character: Letter | Spaced_Letter`), or a type that is only a text, its positions in
  square brackets (`Spaced_Letter: [" ", Letter]`). Square brackets are only for lists: a
  single quoted text has none, as in `Space: " "` (the person, 17 December).
- A one-line definition may have limit lines under it (3.3): `Month: 1..12` with
  `text_length: 2`, `Sku_Letters: [Letter]` with `count: 3`, and
  `Station_Name: [Letter, Name_Characters]` with `compared_by: Alphabetical`.
- Cases are named types (the person, 21 December, in place of case tables). A type's name with
  `where:` lines under it, as `Very_Late_Stop: Stop` with
  `where: each.delay_minutes in 10..120`, keeps the values of that type whose facts hold, each
  named `each`. It makes no new values: a Very_Late_Stop is still a Stop. A choice joins such
  types, as in `Leap_Year: Fourth_Leap_Year | Century_Leap_Year`. Only the cases that are
  needed are written: Refund_Train says which trains give a refund, and nothing has to say
  which do not.
- A type: `Name:` with lines under it, at most 10 items and no blank lines (3.4).
- A claim type: a type with a `claim:` line, its parts narrowed by `where:` lines if any (3.8).
- Refused: an empty type (a name with nothing under it), and comments (`#`). Nothing below a
  type, or in another file, can add to it.

### 3.3 Lines

Every line is a head, a colon, then one entry (chosen 14 and 22 December), with no exception: a
claim's steps are `step:` lines, and a line fits in 100 characters (both chosen 15 December). A
fact too long for that is split by naming a type for part of it first. A text too long for it
is split by moving some of its fields into a part of their own, whose text prints in their
place, as a stop's `due: Time` prints with Time's text. A head is a name being defined, or a
word. The lines under a head limit it, in the same shape, one step deeper. A line has at most
one colon outside a call's brackets and its quoted texts.

In a type:

- A field, `name: definition`. A starred field, `name*: definition`, is given by whoever makes the
  type with a call, so its definition is a type's name or a choice, and never something worked out.
  A part, starred or read from a text, never has a bare range: it is `year: Year`, not
  `year: 0..9999` (3.9). A part that is a list names its item type in square brackets, with its
  count on a line under it: `stops: [Stop]` with `count: 1..`.
- `where:` and one fact that every value of the type has: `where: balance_after >= 0` (the person,
  23 December, in place of `impossible:` and the opposite fact). A text without it does not fit the
  type, so it is refused. Each line stands alone. What holds only in some cases is said with named
  types, as Date says which days a month has (the person, 22 December). No fact says that two things
  differ, but a list does: in language_new.etale a part's name is none of the reserved words, since
  `taken: [name]` with `where: each in Reserved_Word | Text_Name` under it has
  `where: [taken].count is 0`.
- `text:`, or a second text whose name starts with `text_`, such as `text_european:`, and
  its positions in square brackets: `text: [year, "-", month, "-", day]`. A field whose name
  starts with `text_` is a text, so a second text that is only a list,
  `text_transactions: [transactions]`, is not read as a list used (chosen 15 December).
- `claim:` and a fact, alone or with its steps under it, each a `step:` line:
  `step: date.year not_divisible_by 4`. A step is a fact, or a call to a proved claim above
  it: `step: Result_Not_Bigger(division: before)` (3.8).
- Inside a type, a bare name is the type's own field.

Under a field or a one-line definition, a word, a colon and one entry:

- `count:` and a range or a number: how many items a list has (`count: 1..`, `count: 3`).
  A type alone in square brackets is a list, so it always has a `count:` line (the person,
  22 December): one letter is `Letter`, not `[Letter]`. Only one of Etale's own rules may leave it
  out (3.7). In a run of several entries, as in
  `[" ", Letter]`, each appears once.
- `where:` and one fact. Under a list used it is a filter, a smaller list inside each value:
  `each` is the item it looks at, and a type's name is the value of that type the line is in,
  as in `where: each in Late_Stop | Very_Late_Stop` and
  `where: each.delay_minutes > Train.max_delay_minutes` (chosen 15 December). Under a type's
  name in a one-line definition it makes a named type for a case, and `each` is the value it
  looks at (3.2, 21 December). Under a part it keeps only the values where it holds, and names
  the part, not its type, since two parts can share a type: `where: date.year is 2023` (chosen
  25 November, written `where:` from 15 December). A part or a list narrowed by two facts has
  two `where:` lines, and a `where:` that ties two parts together goes under the later one.
  Neither refuses a text: the one leaves items out, and the other narrows what a claim is about. In
  version 1 files only claim types narrow their parts; language_new.etale does too.
- `unique:` and a field of the list's items: `unique: station`. `ordered_by:` and a field or
  a path of the list's items, which must come in that order: `ordered_by: station`,
  `ordered_by: due.minutes_since_midnight`.
- `compared_by:` and an order, under a type that is only a text: how two of its texts
  compare, as `Station_Name: [Letter, Name_Characters]` with `compared_by: Alphabetical`
  (chosen 15 December, so `ordered_by:` only ever asks that a list be in order). Alphabetical
  is the only order (3.6), so a line with another does not read.
- `in:` and a range, under a calculation that needs places:
  `average_delay: total_delay / stop_count` with `in: 0.0..120.0` under it. The value rounds
  to the range's places, and the engine checks that it stays in the range (15 December). Only a
  calculation gives a number places that it did not have, so nothing else has an `in:` line
  (Claude's reading, 24 December, to change at review).
- `text_length:` and a number or a range: how many characters a text takes, not counting a
  newline at its end. Every text is a list of characters, so any type has a length: the line
  goes under a type that is only a text, or under the `text:` line of a type with parts, as in
  `text_length: 1..100` (16 December). Under a number's range it is the number's width
  (Numbers, below).
- `first:` and `then:`, each with a call, and `until:` and a fact beside them, under the
  list (a loop): `first: Division(number: number_to_convert, divided_by: Base)`, and
  `until: previous.result is 0` (moved up from under `then:`, 15 December).
- Which line each may sit under, as the examples use them: `count:` only under a list declared;
  `where:` only in a type, or under a list used, a part, or a type's name in a one-line definition,
  never under a value worked out; `unique:` and `ordered_by:` only under a list, declared or used;
  `compared_by:` only under a type that is only a text; `in:` only under a calculation;
  `text_length:` only under a type that is only a text, a number's range or a `text:` line; a loop
  only under a list declared; and `step:` only under `claim:`. A list has one `count:`. Anywhere else
  such a line would mean nothing, so it is refused (4.6).

Definitions:

- A range: `0..9999`, `1..`, `-1000..1000`, `0.00..9999.99`. A number's places are shown in
  its range, since they are part of its values: `0.00..9999.99` holds numbers with two
  places (15 December). When its two ends show different places, the end with more places
  gives them, so `0..9.99` holds numbers with two places, as `0.00..9.99` does (chosen
  15 December).
- A choice of values or type names, with `|`. A type name.
- A call: `Xor(left: a, right: b)`. It names a type, never a part, and gives each of the type's
  starred fields by name, once, and no other. What it gives is a name or a path with one dot,
  never a list. Round brackets hold only a call.
- A list declared: its item type in square brackets, `[Stop]`, with a `count:` line under it.
  The item must be a named type.
- A list used: `[stops]`, `[stops.delay_minutes]`, `[network.links]`. `[trains.stops]` is
  every train's stops, joined in order. Several lists in the same brackets are joined too:
  `[block.name_lines, later_blocks.name_lines]` holds the name lines of a file's first block, and
  then those of the others (the person, 23 December). A list word goes after it: `.count`, `.sum`,
  `.min`, `.max`, `.first` or `.last`, as in `[stops].count` (chosen 15 December).
- Positions in order, in square brackets, in a type that is only a text and on every `text:`
  line: `[" ", Letter]`, `[station, " ", due, " +", delay_minutes, Newline]`. Inside square
  brackets a comma means "followed by"; between a call's inputs it means "and". Inside
  a text's brackets a field that is a list is written by its name alone, so brackets never go
  inside brackets (3.7): `text: [starting_balance, Newline, transactions]`.
- Inside square brackets, a field that is a list adds all its items, in order (agreed
  21 December), so brackets have one meaning. `[late_stops]` is the late stops,
  `[trains.stops]` is every train's stops, `stop in [train.stops]` says that the stop is one of
  them, and a text has every stop where it names `stops`. A list never holds lists.
- One of `+ - * /` or `%` between two values, one a line: `%` gives what is left over
  after dividing, so a value wraps round, as `arrives: due_plus_delay % Minutes_Per_Day`
  does at midnight (chosen 15 December, in place of a `wrap_at:` line under the field). A
  path with one dot.

Facts: `is`, `in` (a choice, a range, a list, or a type, as in `name in Reserved_Word`: one of
its texts, 16 December, or `stop in Very_Late_Stop`: one of its values, 21 December),
`divisible_by`, `not_divisible_by`, `<`, `<=`, `>`, `>=`. A filter's `where:` fact names the
item as `each` and the value the line is in by its type's name, as in
`where: each.from is Leg.from`, so a part of that type never stands bare in it. No path, in a
filter or out of one, starts with the name of another type. A filter keeps an item where the
fact holds and leaves it out where the fact's opposite does, so it takes only a fact that has an
opposite in 4.3's table (the person, 22 December).

Square brackets after `is` say that the text on its left is these pieces, one after another, as they
do on a `text:` line (the person, 23 December): `where: number is [before_point, ".", after_point]`.
A list among them gives all its items, and a path what each item gives, as `ends.new` does in
`next is [front, new_digit, ends.new]`. So one line puts a text together, or takes a known one apart.

Text positions: a field; a text in quotes; `Letter`, `Digit` or `Newline`; a type that is
only a text; a field that is a list, by its name. A list inside a text is named first, as a
type of its own with its count: `Sku_Letters: [Letter]` with `count: 3` under it, then
`Sku: [Sku_Letters, "-", Sku_Digits]` (15 December).

Loops: `previous` is the item before the one being made; `last` means only a list's last
item. `until:` is checked on `previous` before each item after the first, and the list ends at
the first item where it holds. A loop whose count runs out before that is refused (the person,
22 December): a number of 65 binary digits has no Binary_Conversion, whose divisions have
`count: 1..64`. The file itself is not refused for it, since only a given number shows how many
items the loop needs (Claude's reading, to change at review). A list read from a text has no
`until:`: the text ends it. Nor has a loop whose length a fact settles, as in language_new.etale's
Counting, where a fact says how high it goes or how many numbers it has (4.7).

Numbers: a minus right before a number belongs to it. A value read from a text has exactly
its range's places. A worked-out value that needs places has an `in:` line and rounds to its
range's places, a tie to the even one. `%` gives a remainder too:
`left_over: number % divided_by`. A quotient the engine proves exact needs no `in:` line. A
number's width in a text is a `text_length:` line under its type: `Month: 1..12` with
`text_length: 2` under it, so February is written 02. Zeros in front never change a value,
so the width belongs to the text, not the range. It counts every character of the number's
text, and a number has one width in every text it is in (15 December).

### 3.4 Layout and limits (chosen 25 November)

- A type has no blank lines inside it, and at most 10 items (the person, 17 December): an item
  is a line one step under the type's name, with the lines under it. A type too long for that
  is split, by moving some fields into a part of their own.
- A type's items come in this order: parts (starred inputs first, then what is read from the
  text, or in a claim type what the claim is about), each with its lines one step under it;
  then the values worked out, each after what it uses; then the type's own `where:` lines; then
  the claim with its steps; then the texts.
- A blank line around every type, and around every one-line definition with lines under it;
  other one-line definitions may stand together (Claude's choice for the definitions with
  lines under them, 15 December, to change at review). Never two blank lines together.
- Under a list, its `count:` line comes first, then its `unique:`, `ordered_by:` and `where:`
  lines, then a loop: `first:`, `then:` and `until:` (Claude's choice, 15 December, to
  change at review).
- A range holds only fixed values. A limit that depends on another part is a `where:` line of the
  type, below it, as with a Transaction's `balance_after`, or a named type for each case, as with
  Date's day.
- No name is used above its definition, between types or inside one. No exception. A list is not
  defined until the lines under it are done, so none of them uses the list: under late_stops,
  `where: [Train.late_stops].count is 0` would keep a stop only when it keeps none.
- A type's own name stands before a dot only in a filter, where it is the value the line is in
  (3.3), and names a part whose lines are all above; no file uses it anywhere else (Claude's
  reading, 22 December, to change at review). It stands alone only for an earlier item of its own
  list, in one of Etale's own checks (3.7). So no type, named type or claim rests on itself.
- Every value has a source (the person, 23 December; the first proof in 4.6 needs it):
  - In a type with a `text:` line, a part stands on that line, once, or has a star, or is made: worked
    out, copied from another part, a list used, or a loop that ends at its `until:`.
  - What stands on a `text:` line, or in a type that is only a text, has a text of its own.
  - A type with a star is read only as the item of a loop, whose calls give what the star asks for. So
    a loop has `first:` and `then:` once each, both make items of the list's own type, and `until:`
    stands only beside them. And no whole text is read as a type with a star.
  - What a call makes for a part or a one-line name, and the items of a loop that ends at its `until:`,
    have a type with no `text:`, since that text would stand nowhere.
  - A value is made only from values, and never from a type: both sides of a calculation, what a call
    gives, and a list used. A value is a part, or a one-line name for a number, a text in quotes or
    something worked out. So `[Stop].count` is refused, since Stop is no list of stops but all that a
    stop can be. The same goes for both sides of a fact. Only one of Etale's own rules may list all that
    fits a type (3.7).
  - A claim's parts need no source, since a claim is about any value.
- The name of a type, and of any other block, starts with a capital letter, and the name of a part, a
  text's among them, with a small one (the person, 23 December). So a name shows which of the two it
  is: `[Stop]` is all that a stop can be, and `[stops]` is a list of stops. After `in`, in a choice and
  before a call's brackets stands a type, so a small name does not read there.
- No name is given twice (the person, 22 December): not to two blocks of a file, and not to two
  parts of a type, its texts among them. Two types may each have a part of the same name, as
  Stop and Index_Entry each have a `station`.
- Limits, each one a refusal: at most 10 items in a type, 7 choices in a union, 7 one-line
  definitions together, 7 lines directly under any line in a type; at most 100 characters in a
  line, so a call with long names still fits on one line; and indentation 2 steps deep, so a
  line is a definition, a type's item or a line under a one-line definition, or a line under an
  item (chosen 15 December, when steps took `step:`, `until:` moved up and long cases were
  split). A file may hold any number of types, so that Etale's rules are one file,
  language.etale, that builds up in order, and a name any number of words, so a name can say in
  full what it means, as Max_Characters_In_A_Line does (all three decided 8 December).

### 3.5 Characters (decided 25 November)

- Etale reads restricted ASCII (the person, 17 December): the 95 printable ASCII characters,
  the space among them, and three control characters, a tab, a newline and a carriage return.
  The language file names the whole set Restricted_Ascii, given to every file. An input text
  may hold any ASCII character, and the other 30 control characters can be named too, but
  only in a quoted text, so only a type that names one accepts it, as a NUL-separated list
  names `"\NUL"`; none is in Restricted_Ascii, so a free-text field never takes one by
  accident.
- An Etale file holds only printable ASCII characters and newlines. A tab or a carriage
  return is refused there, where it would clash with indentation and line ends.
- Lines end with a newline. A carriage return in an input text is an ordinary character,
  read only where a type accepts it.
- Control characters are written in quotes after a backslash (the person, 17 December): a
  newline as `"\n"`; five by name, `"\NUL"`, `"\TAB"`, `"\CR"`, `"\ESC"` and `"\DEL"`; and
  the other 27 by their code in three digits, `"\001"` to `"\031"`. Each character has one
  spelling, so `"\009"` is refused, since a tab is `"\TAB"`. A space is `" "`.
- Characters are ordered by their code number, so a range such as `"A".."Z"` keeps its meaning
  when Unicode comes.
- Later: a character is a Unicode code point read from UTF-8, and text not in the standard
  form is refused. Every text version 1 accepts is already in that form, so its meaning and
  hash do not change. Grapheme clusters never go in the engine. Until then, accented letters
  and non-English text from outside are refused.
- Inside quotes a backslash starts an escape: `\n`, one of the five names, a three-digit
  code, `\"` for a quote mark, or `\\` for a backslash. Any other backslash is refused. So
  every ASCII character can be written in quotes, and the language file defines
  `Newline: "\n"`, `Quote: "\""` and `Backslash: "\\"` like any other name (16 December).

### 3.6 Reserved words and built-in names

- Words: `claim`, `step`, `text`, `where`, `first`, `then`, `until`,
  `previous`, `last`, `count`, `sum`, `min`, `max`, `unique`, `ordered_by`, `compared_by`,
  `in`, `text_length`, `is`, `divisible_by`, `not_divisible_by`.
- Names: `each` (the item a filter looks at, or the value a named type does) and `previous` are
  words of the language. `each` stands only on a `where:` line under a list or a one-line
  definition, and `previous` only on a loop's `then:` and `until:` lines. `Letter`, `Digit`,
  `Newline`, `Quote`, `Backslash`, `Restricted_Ascii`, `Character`, `Text` and the order
  `Alphabetical` are defined in the language file and given to every file (16 December;
  Restricted_Ascii 17 December; Character and Text 23 December). They count as given above the
  first line of every other file, so a file that gives one again, as in `Digit: 5`, gives a name
  twice (3.4; Claude's reading, 22 December, to change at review). Which file is the language file
  is for whoever runs the checks to say, and never for the file itself (23 December).
- Characters: `:`, `|`, `..`, `.`, `( )` around a call's inputs, `[ ]` around a run of items,
  `,` between a call's inputs and between items in square brackets, `"`,
  `*` after a starred field's name, `+ - * / %`, `< <= > >=`, a minus before a number, and a
  point in a decimal.
- Alphabetical is a type in language_new.etale, so nothing is built in but the characters (4.8). Two
  names compare at the first place where they differ, a capital and a small letter counting the same.
  A space comes before any letter, and letters go from A to Z. A name that is the start of a longer
  one comes first, so Oslo comes before Oslo S. Where two names differ only in capitals, the capital
  comes first: OSLO, Oslo, oslo (the person, 23 December). So two different names never tie.

### 3.7 Meaning (decided 25 November)

- Every form is sugar for the frozen core (section 4).
- A type may refer to itself only through positive forms, the base's four signs (4.1): never
  through an opposite, or a fact that something is absent, such as
  `[matching_links].count is 0`. A definition built only from positive forms always has a
  meaning: the smallest set of texts that fits it.
- Nothing may depend on whether a refusal happened. A type's own `where:` line says a plain fact
  about the value's own parts, so reading may use it (the person, 22 December): `each` holds the same
  characters as a reserved word, so it is no Part_Name, and `Written_Name | Item_Word` reads it in one
  way. The checks on texts (3.9) likewise take a type's texts to be the ones its `where:` lines allow
  (Claude's reading, 22 December, to change at review).
- An opposite is only taken of a type that is fully defined. In version 1 this follows from names
  being defined before use, and from no line asking about the type or the list it is part of (3.4).
- A list is the only self-reference in version 1: one item (or none, where its `count:` allows
  it), or a shorter list and one more item (4.1). A loop (`first:`, then `then:` built from
  `previous`) is a list with these two halves written out. It is positive, and the shortest
  list grounds it.
- In Etale's own checks, an item of a list may be made from any item before it, found by its
  number, and not only from `previous` (the person, 22 December). `Holds`, in language_new.etale,
  says what each line of a file holds, such as a Stop. That is a list with an item for each line,
  and an item's number is its line: in timetable.etale, `all_stops: [trains.stops]` on line 82
  needs what was found at lines 76 and 63. It is written as a part of its own type, with a
  `where:` line that puts that part on a line further up:

  ```
    owner: Holds_Itself | Holds
      where: owner.line is use.start
      where: owner.line_number < use.line_number
  ```

  So each item rests only on lines above its own, and the file's first line ends it. A part of its
  own type is refused anywhere else: in a type with a `text:`, a starred field or a `claim:`, and
  where no `where:` line under it has `<`. That the line compares the two numbers is not checked
  yet (7.15).
- In Etale's own checks, a type's name alone in square brackets is everything in the file that fits the
  type (the person, 23 December), so that a rule can count what it finds. A rule says something of each
  value it has, so where it finds none it says nothing. With a count it does:

  ```
  Path_Followed:
    part_use: Any_Part_Use
    found: [Part_Looked_Up]
      where: each.part_use is Path_Followed.part_use
    there: [found]
      where: each in Part_There | Line_Number_There

  Leads_To_A_Part: Path_Followed
    where: [each.found].count in 1..
    where: [each.there].count is [each.found].count
  ```

  A file ends, so its pieces are a list that ends, and so are the ways to choose a type's parts from
  them. In any other file such a line means nothing and is refused: there `[Stop]` is a list read from the
  text, with its `count:`. The rules tell the language file by its own line for `Character`, which no
  other file may give again (3.6).
- Version 1 has no types that hold each other (trees such as JSON, XML or bracketed
  expressions). Etale does not need them to read itself: brackets never go inside brackets,
  and a calculation's terms are only paths and numbers.
- A list item cannot be the empty text.
- Every value read from a text has the line it starts on and the line it ends on, counted
  from 1, so "above" is an earlier line (16 December).
- Why the forms are geometric: 4.3 says what each one is short for, and gives each fact that a
  form turns round its opposite, which is a plain fact too.

### 3.8 Claims and proofs (decided 24 and 25 November, and 1 and 2 December)

- A claim is its own type, with one `claim:`, no star and no `text:`. Its fields name what it is
  about, `where:` lines narrow them, and `claim:` and a fact is what holds for every value left.
- `claim:` marks a fact proved once, for every value. Every other line is a requirement,
  tested on each text.
- The steps under the claim, each a `step:` line, each follow from its parts' `where:` facts
  and the steps above by exactly one of these:
  - one named type, each of whose facts is a `where:` fact or a step above:
    `stop in Very_Late_Stop` from `stop.delay_minutes in 10..120`, and `train in Refund_Train`
    from its two facts (21 December, in place of one case of a case table);
  - one line of a type's own: a value has each fact on its type's `where:` lines, so a Transaction
    gives `transaction.balance_after >= 0` (23 December);
  - one call: a value made by a call has each starred field the call gives it, so
    `division: Division(number: before.result, divided_by: Base)` gives
    `division.number is before.result` (chosen 2 December);
  - one built-in fact about what a given or a step above says of fixed values:
    `stop.delay_minutes in 10..120` from `stop.delay_minutes is 30`, and a range inside a
    range;
  - one number rule, for numbers that are not fixed (chosen 2 December; each is proved in 4.7):
    1. same value: from `a is b`, `a <= b`, and any fact about `b` holds for `a`. A claim's part
       that is another by a second name, as `size: box.size`, says `size is box.size`;
    2. chain: from `a <= b` and `b <= c`, `a <= c`;
    3. range: a field is at least the low end of its range, so `division.divided_by >= 1`
       from `divided_by*: Positive_Number` with `Positive_Number: 1..`;
    4. remainder: a remainder from `%` is 0 or more;
    5. taking away: `x - y` is no more than `x` when `y` is 0 or more;
    6. a number less its own remainder is 0 or more, when the number is 1 or more;
    7. dividing: `x / y` is no more than `x` when `x` is 0 or more and `y` is 1 or more.

    Rules 5 to 7 read a field's calculation, and neither the field nor the remainder that rule 6 reads
    has an `in:` line, since such a line rounds: 0.6 divided by 1, with `in: 0..10` under it, is 1,
    which is more than 0.6 (found 23 December, when the rules were proved, 4.7). Result_Not_Bigger's
    third step, `division.number_without_left_over <= division.number`, uses
    `number_without_left_over: number - left_over` with its second step, `division.left_over >= 0`.
    These are the rules the examples use; one is added when an example needs it, as the list rules
    are;
  - one list rule: an item is in a filter when it is in the list and the `where:` fact holds;
    a list's first and last items are in it; a list with an item in it has a count of 1 or
    more;
  - one citation of a proved claim (below).

  The named type, the type's own line, the call and the filter are one rule: a definition read from its
  parts to the whole, or from the whole to a part (4.1, 21 December).
- Nothing is worked out unwritten: a built-in fact that a named type or a list rule needs is a
  step of its own (chosen 1 December). So Late_Start_Refund writes
  `stop.delay_minutes in 10..120` before `stop in Very_Late_Stop`. A value meets a choice it is
  a member of with no step, since `in` a choice says only that it is one of these:
  `stop in Very_Late_Stop` meets the filter's `each in Late_Stop | Very_Late_Stop` (chosen
  2 December).
- The claim follows from the givens and the steps by one more step, so it is not repeated as
  a step, and that last step is never a citation: Late_Start_Refund writes out its own steps
  rather than ending with a citation of Very_Late_Refund, which would give the claim with
  nothing more (chosen 1 December). The last step may be any step but a citation
  (2 December): First_Division_Fits ends in a number rule, from `is` to `<=`.
- A claim with no steps is tried on every value of the parts it reads, as Xor_Associativity is
  on its three bits, Every_Stop_Has_A_Kind on a stop's delay and not its station's name, and
  February_2023 on the days (Claude's reading, 21 December, to change at review). This is also
  how a file says that its cases leave no gap, as Every_Stop_Has_A_Kind does. All the numbers that
  no fact tells apart give the same answer, so they are tried as one (4.6).
- Induction (chosen 2 December): a claim about every item of a list built with `first:` and `then:`
  is shown the way the list is made. The list is the smallest one its two lines can make (3.7), so a
  fact holds for every item when the item the `first:` line makes has it, and the item the `then:`
  line makes has it whenever the item before it does. Each half is an ordinary claim above the whole
  one, with the loop's own call as a worked-out field: First_Division_Fits makes the `first:` line's
  division, and Next_Division_Fits makes the `then:` line's from a part `before`, which stands for
  `previous` (a file cannot name a part `previous`). That part has the claim as a `where:` fact, and
  may also have the opposite of the `until:` fact, here `before.result > 0`, since the loop makes a
  next item only while `until:` does not hold. The opposite of `is 0` is less or more (4.3), and one
  of the two is enough here only because the next item is made from that number and asks for a
  Positive_Number. The whole claim, Divisions_Fit, has a part narrowed to the list,
  `where: division in [binary.divisions]`, and no steps: the engine finds its two halves by their
  calls, which are the loop's two lines in the claim's names. No new word and no new form.
- A step may cite another claim by its name, inside a proof only, never as its last step
  (chosen 2 December). Only claims in the same file, and only proved ones, not claims tried
  on some values. Defining names before use rules out claims proving each other in a circle, and a
  claim never cites itself, since its own name does not stand on its lines (3.4).
- A step cites a claim by calling it, giving its parts by name, as Next_Division_Fits's step
  `Result_Not_Bigger(division: before)` does (chosen 25 November). The parts it gives are those
  with only a type's name or a choice after the colon, since the claim works out the others, as
  Next_Division_Fits works out its `division` (Claude's reading, 22 December, to change at
  review). The engine checks that the cited claim's `where:` lines hold for those values, and
  its claim then holds for them: a fact about every Division is proved once, then used where it
  is needed. A claim that makes one of its parts with a call is not cited: for some values there may
  be no such part, and then the claim says nothing of them (found 23 December, with the proof in 4.6).
- No proof search: someone writes the steps, or the engine tries every value.

### 3.9 Checks (decided 25 November)

Every check refuses. There is no warning level.

How the code is written (the forms parts of language.etale, 5.7):

- Arithmetic and `<`, `<=`, `>`, `>=` only on numbers. A calculation gives a number, never a
  text or a record. Two texts compared with `<` must use the same order.
- `<` and the like between two values are refused when either one wraps, as a value worked
  out with `%` does, unless the other is a fixed value: a constant cannot wrap, so the
  timetable's `arrives < Day_Starts` is allowed (chosen 25 November).
- What these cover (Claude's reading, 30 November, to change at review). Arithmetic is a
  calculation, `.sum`, `divisible_by` and `not_divisible_by`, and `in` a range. A comparison
  is `<`, `<=`, `>` or `>=`, and `.min`, `.max` and `ordered_by:`, which compare a list's
  items with each other, so their values must not wrap. A text is in an order when its type
  has a `compared_by:` line, as the timetable's Station_Name has Alphabetical, the one order
  version 1 has. A quoted text may be compared with such a text, but not with another quoted
  text, and a choice of quoted texts, such as a train's kind, is in no order. A fixed value
  is a number, a quoted text or a constant; a field, a path and a list vary. A list is never
  one value: it is not added or compared, and has no `in:`. Square brackets after `is` are one text,
  and not a list (3.3).
- No raw numbers in calculations: a number in a calculation is a named constant.
- No bare ranges on parts (decided 11 December): a part, starred or read from a text, never has
  a range written on it, as in `year: 0..9999`; the range is a named type, as in `year: Year`
  with `Year: 0..9999` above it, so a number's places are in its named range, as in
  `Price: 0.00..9999.99`. A part may still be a choice, as in `owner: Written_Name | Item_Word`
  (narrowed 17 December: the rule was meant for ranges, not choices). A range stays bare in a
  list's `count:` line, an `in:` line and a fact. Not yet true on 15 December: the tests that
  copy the examples, and language.etale, still give parts bare ranges (section 2).
- At most three starred fields in a type.
- A type alone in square brackets, in a field or a one-line definition, has a `count:` line (the
  person, 22 December).
- A path names a part that every value there has (the person, 22 December), so a part is never
  quietly missing. Where a value may be one of several types, as a Block is a Type, a
  Limited_Definition or a Definition_Group, each of them must have the part, or a filter first
  picks the ones that do: `own_type: [block]` with `where: each in Type` under it, and then
  `[own_type.named_lines]`. The names on a `unique:` or an `ordered_by:` line are parts of the
  items that the list keeps, in the same way.
- Which parts a value has (Claude's readings, 22 December, to change at review). In a filter,
  `each` is any item of the list in the brackets, so a part that only some of them have waits
  for the next list, as above. A named type has the parts of the type it is made from, whatever
  its `where:` lines say. A one-line definition in square brackets is a text, with a `count:` line
  or without one, so it has no parts. A `text:` is not a part, so no path names one. Only a value
  read from a text has a `start_line` and an `end_line`, so a type with no `text:` has neither.
  That a number worked out has none is not checked yet (7.15).
- A list item cannot be the empty text.

Values (the values parts, using induction for claims about whole lists):

- A divisor that might be 0. It has to be above 0, since dividing by a number below 0 is so far only in words
  (OPEN.md 7.13; Claude's reading, 23 December, to change at review). 4.6 says what counts as a reason.
- A list word that needs an item, `.first`, `.last`, `.min` or `.max`, where the list might be
  empty. A list with `count: 0..` is either empty or has `count: 1..`, so the word may be used
  only where the list is known to have an item: by its declared count, as `most_delay` in
  timetable.etale with `stops` counted `1..`; by another fact of the same part or named type,
  `[each.late_stops].count in 1..`; or by a claim step above it (agreed 17 December). The same
  holds for a divisor that is a list's count. 4.6 lists the reasons, and one is added when a file needs it.
- A quotient that might not be exact and has no `in:` line. It is exact when it divides a number less what is
  left over of it by the same divisor, as in binary_conversion.etale.
- A value that might not fit the star that a call gives it to: a network where a station is asked for, a
  Stop where a Late_Stop is, or a number that might be outside the star's range. A type's own `where:`
  lines are facts about every value of it, so the bank account's `previous.balance_after`, which every
  Transaction keeps at 0 or more, fits `balance_before*: Balance` with `Balance: 0..` (chosen
  25 November). 4.6 lists the reasons, and one is added when a file needs it.
- A worked-out value that might be outside its `in:` range. No rule asks this yet, and the text is refused
  instead (OPEN.md 7.11).
- A `where:` line of a type that never refuses, since every value has its fact anyway. No rule asks this yet either.
- A `%` that never wraps.
- A type no value can have: whatever it reads from a text or is given by a call, its ranges,
  `where:` lines leave nothing. This covers a text shape no text can
  match, a range such as `9..2`, a type no call could make, a named type that keeps no value, and a claim whose
  `where:` lines leave nothing, which would otherwise pass whatever it claims (chosen
  25 November).

Named types for cases (from 21 December, in place of the checks on case tables; Claude's
readings, to change at review):

- A call to a choice of named types that finds no value, or more than one.
  `Xor(left: a, right: b)` is the one Xor whose left is a and whose right is b. The type answers for every
  value that its stars may have, also for one that no call gives it yet, and is tried on all of them, as a
  claim with no steps is (3.8); where they are too many to try, it is refused. So is a type with a part that
  nothing gives, as the `out` of Three_Bits (Claude's readings, 24 December, to change at review).
- Gaps and overlaps are not refused by themselves. The engine used to check that a case table
  gave every value exactly one answer. Named types may leave values out, as Refund_Train does
  on purpose, and may share some. Where every value must have one, a claim says so, as
  Every_Stop_Has_A_Kind does (3.8).

Texts (the texts parts):

- Reading is lazy (decided 3 December): a text is read from the top, each position once,
  and nothing read is taken back. A number takes every digit it can (exactly as many
  characters as its `text_length:` says), and a number with no `text_length:` takes a point
  and the digits after it when a digit follows the point; a list takes items until one does
  not read, or until it has as many as its count allows; a choice tries every member and
  takes the one that reads furthest, the first of them when two read as far, passing over a
  member without the facts of its type's own `where:` lines (3.7). So a text reads in at most one way.
- Named types of one type have the same texts, so a choice of them reads as that type, and then
  at least one of them must hold. 2023-02-29 reads as a Written_Date, but none of Date's four
  kinds holds of it, so it is refused. They make no new values, so a text that two of them hold
  of is still read as one value (Claude's reading, 21 December, to change at review).
- A text that does not read is refused where reading got furthest (decided 3 December).
- Seams (decided 3 December): where reading has a choice to make, the formatting must make it
  exact, so that lazy reading never stops in the wrong place. What follows a list with no set
  count must never begin with a whole item. What follows a number with no `text_length:` must
  never begin with a digit, or with a point and a digit. A choice may hold members that start
  alike, such as `"hi" | "hire"`, since the text tells them apart; what is refused is strings
  put together that cannot be told apart (decided 3 December): a member and what follows the
  choice reading the whole of a longer member, as `"hi"` then `"re"` reads `"hire"`, or two
  members reading the same text, as `Letter | "x"` do, unless they are named types of one type,
  as above. When two such parts could read the same characters side by side, they need a set
  length (`text_length: 2`, or `count: 4` under Sku_Digits), a character between them that
  cannot belong to the first, or a type that makes the end exact: Spaced_Letter is a space only
  before a letter, so a station name never ends in a space, and the space after it in a stop is
  always the end of the name. A list item or a member that can be empty is refused too, since
  it can always be read. The check follows both formattings a character at a time, through
  every type they use and back out to the place each was used from, to the end of the text.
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
- A refusal also shows the values that break its rule, where its rule names them: the values a
  claim tried on every value fails on (`a 1, b 0, c 1`, or `delay_minutes 2` for a stop of no
  kind), and what a call gives when it finds no value, or two (`left 0, right 1`). It is shown
  once for each different set of values (Claude's choice, 3 December, to change at review;
  5.6).
- Tests compare verdicts and lines, never wording (16 November). A test of an accepted text
  also compares what it prints.

Which line a refusal names (Claude's defaults, set with the test list on 25 November, to
change at review):

- A named type that keeps no value: its line. A call that finds no value, or more than one: the
  first line that calls that type (Claude's readings, 21 and 24 December).
- A claim step that does not follow, or that calls a claim whose `where:` lines do not hold
  for what it gives: the step's line. The steps below it and the claim rest on it, so they
  are not checked.
- A claim with no steps that fails: its `claim:` line.
- A claim whose steps all follow, but which does not follow from them by one more step: its
  `claim:` line, since the claim is the fact that fails (chosen 1 December).
- A claim about every item of a list built with `first:` and `then:` when the file has no
  claim for one of its halves: its `claim:` line. When a half is refused, the whole claim
  rests on it, so it is not checked (Claude's reading, 2 December).
- A step that cites a claim rests on it: when the cited claim is refused, the step, the steps
  below it and its claim are not checked, and nor is a whole claim that rests on that claim
  as a half (Claude's reading, 2 December).
- A step whose call names a type with no claim, leaves out one of the cited claim's parts,
  or gives a name that is not one of them: the step's line. A claim with no steps that can
  be neither tried on every value nor shown by its halves: its `claim:` line (Claude's
  readings, 2 December, 7.7).
- A line under a field whose definition does not allow it (3.3): a `count:`, `where:`,
  `unique:`, `ordered_by:`, `compared_by:`, `in:`, `text_length:` or `step:` line names itself.
  A loop names the field's line, since it is several lines and it is the field's definition
  they do not fit (30 November; the lines new on 15 December by Claude's reading, to change at
  review).
- A name given twice: the second line that gives it. A path that starts with another type's
  name, a part that stands bare in a filter, a list used on its own lines, and `each`, `previous`
  or a type's own name where it may not stand: the line it is on (22 December).
- A path whose second name is not a field of the first name's type, or of each of its types
  where it may be one of several, and a `unique:` or `ordered_by:` line whose name is not a
  field of the list's items: the line the name is on.
  A call that leaves out a starred field of the type it calls, or gives a name that is not
  one: the call's line, a field's or a loop's (30 November). The same for a call that gives a
  name twice, or that names a part and not a type (22 December).
- A part of its own type where 3.7 does not allow one: the part's line (22 December).
- A part with no source, one that stands on its `text:` line twice, one that is read though no call
  gives a star of its type, one that is made though its type has a `text:`, and one with a star that is
  worked out: the part's line. A loop with a half missing or twice, and a second `count:`: the field's
  line. A loop's call to another type: the call's line. A type where a value belongs, a path in a text's
  brackets, and something there that has no text, or a star that no call gives: the line it is on. A
  claim with a `text:`, a star or a second `claim:`: the type's line (23 December).
- A value that arithmetic or a comparison cannot use, and a path whose first name is not a
  record: the line it is used on, a calculation's, a fact's, a list use's or an
  `ordered_by:` line. `in:` under anything but a calculation: that line
  (30 November; `in:` from 15 December).
- A refused text names two lines: the line of the Etale file that refused it (a part's line,
  for its range; a list's `count:` line; a `unique:` or `ordered_by:` line; a type's own
  `where:` line; or a choice of named types when none of them holds of it), and the line of the text
  where the refused value starts. For `unique:` and `ordered_by:`, that value is the item that
  breaks it: the second item with the same value, or the first item that comes before the one
  above it. A text that does not read names the line holding the position being read where
  reading got furthest (when two got as far, the one read later), and the line of the text
  there; a place past the end of the text counts as its last character. A text that goes on
  after its type has been read in full names the `text:` line, or the type's line for a type
  that is only a text, at the line where the rest starts, unless reading got further inside
  (3 December; the `count:` line and the line holding a position by Claude's reading,
  15 December, since positions are no longer lines of their own).
- A seam that is not exact (3 December): the line holding the list's or the number's
  position, a `text:` line or a type's that is only a text, or, for a choice, the choice's
  line.
- A type alone in square brackets with no `count:` line: the line with the brackets; and a loop
  whose count runs out before its `until:` fact holds: its `count:` line (Claude's readings,
  22 December, to change at review).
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

The engine understands the base below and never learns another form. Every Etale form is
shorthand for it.

### 4.1 The base (the person, 21 December, and from the characters up 23 December)

Everything is made from characters. Two things are given, and nothing further down can add to them:

1. There are 128 characters, and no two are the same.
2. A text is one character, or a shorter text and one more character. Nothing else is a text.

language_new.etale says both, once it has named every character:

```
Character: Printable_Character | Control_Character

Text: [Character]
  count: 1..
```

No text is empty, so a text cut in two gives two shorter ones, and cutting comes to an end, which
the proofs in 4.6 rest on. Where a list may have no items, as a bank account's transactions,
`count: 0..` is short for an or: the text with the list, or the text without it.

A piece is any run of a text's characters, so it is a text too. It has two sides:

- what it says: its characters;
- where it stands: its first place and its last.

A value that is worked out was made and not read, so it says something but stands nowhere. An Etale
file is a text as well, and Etale's own rules read it as any other.

Numbers come from digits, and so from characters too (4.7). The engine works them out at once, as a
shortcut to be proved.

Four signs build everything else:

- `:` names. A part's name says there is such a thing, and wherever the name is used it is the
  same piece, in the same place. A type's name stands for the whole that its parts make up.
- `|` is or.
- `[ ]` repeats: one after another, each starting where the one before it ends, so order comes
  with it.
- Everything else is and.

Every definition reads both ways:

```
Refund_Train: Train
  where: each.kind is "fast"
  where: [each.late_stops].count in 1..
```

- From the whole to its parts: a Refund_Train is a Train, it is fast, and it has a late stop.
- From the parts to the whole: whenever a Train is fast and has a late stop, it is a
  Refund_Train. With `|`, any one option makes up the whole.

The second is the "whenever this, then that" of geometric logic, so it needs no sign of its
own. A claim is the same reading, starting from parts the definition does not list, so its
steps have to show that they make up the whole:

```
Very_Late_Refund:
  train: Train
    where: train.kind is "fast"
  stop: Stop
    where: stop in [train.stops]
    where: stop.delay_minutes in 10..120
  claim: train in Refund_Train
    step: stop in Very_Late_Stop
    step: stop in [train.late_stops]
    step: [train.late_stops].count in 1..
```

`where:` marks the parts a claim starts from, and `claim:` the whole it ends at.

`[ ]` makes an ordered list, the one kind of thing built from a smaller one of itself. A list
of stops, `stops: [Stop]` with `count: 1..`, is one stop, or a shorter list and one more stop:

```
One_Stop:
  last_stop: Stop
  total_delay: last_stop.delay_minutes

Longer_Stops:
  shorter: Stops
  last_stop: Stop
  total_delay: shorter.total_delay + last_stop.delay_minutes

Stops: One_Stop | Longer_Stops
```

- The order is in the names: `shorter` holds every stop before, and `last_stop` comes after it.
  In a text, `last_stop` also starts at the place where `shorter` ends, and
  `[hour, ":", minute]` is three parts that each start where the one before it ends.
- `.sum` is a part of this type, as total_delay is here, and so are `.count`, `.min`, `.max`,
  `.first` and `.last`.
- `first:` and `then:`, written under a `[ ]`, are its two halves: `first:` is One_Stop,
  `then:` is Longer_Stops, and `previous` does the job of `shorter`. A plain `[Stop]` has them
  too, but they only hand on the place, so they are not written.
- Only `[ ]` can repeat. The other three signs build from names above them, so all they build
  has a largest size. The type above gets round that by using Stops before it is defined, which
  a file may not do. Only a check of Etale's own may, for a list whose items are found by their
  number (3.7).

A fixed run such as `[hour, ":", minute]` does not repeat, so there `[ ]` is only short for the
order.

`( )` is short for facts about one thing's parts. `ab: Xor(left: a, right: b)` says that ab is
an Xor, its left is a and its right is b, which can also be written out:

```
  ab: Xor
    where: ab.left is a
    where: ab.right is b
```

Two things with the same parts say the same, so giving the parts is enough to say which one is
meant. The inputs have names, so they have no order, and nothing repeats. `first:`,
`then:` and `step:` lines cannot have lines under them, so there the brackets are the only way.

The other signs add nothing either:

| Sign | What it is |
|---|---|
| `*` after a name | a mark: this part has to be given, not read from the text |
| `.` as in `train.kind` | a part's name, used from outside its type |
| `..` as in `0..9` | short for `\|` |
| `" "` | short for a fixed run: `"late"` is `["l", "a", "t", "e"]` |
| `,` | inside `( )`, and; inside `[ ]`, the next one |
| `+ - * / %` and `< <= > >=` | counting up (4.7); between two texts, which one comes first (4.8) |

Two things are the same when their parts are the same, name by name. Two lists are the same
when their last items are the same and their shorter lists are the same. No sign says "not".

So `is` asks what two things say, and never where they stand (told apart 23 December). Two stops
with the same characters on lines 2 and 5 are the same stop, though `start_line` is 2 for one and 5
for the other, and programs/checksums.etale finds a file of its second list in its first that way.
From `a is b`, whatever b says a says too, but not where b stands. A name used twice says more: it is
one piece. Where one of Etale's own rules means that, it uses a name or a path, or asks for the same
`start_line` as well.

### 4.2 What geometric logic needs, and what says it

| What it needs | What says it in the base |
|---|---|
| starting facts | the characters, and that a text is one of them or a shorter text and one more (4.1) |
| and | everything else: lines, and facts side by side |
| or, endless if need be | `\|`, and `[ ]` where there is no end |
| there is | `:`, the first use of a part's name |
| the same | `:`, every later use of the name, which is the same piece; `is`, where two things say the same |
| whenever this, then that (a sequent) | `:`, a definition read from its parts to the whole |
| true, an "and" of no facts | no condition to meet: no `where:` lines |
| false, an "or" with no options | a type that no value fits |

True and false are both here, but neither is a word in Etale (the person asked, 22 December):

- False would be a type that no value fits, and such a type is refused (3.9). That something never
  happens is said by its opposite, which every fact has (4.3): in bank_account.etale,
  `where: balance_after >= 0` says that a balance is never below 0 (the person, 23 December).
- True is having no condition to meet. In train.etale, Every_Stop_Has_A_Kind has no `where:`
  line, so its claim holds for any stop.
- The words `True` and `False` would be something else: two values a field could have, the way a
  train's kind is "fast" or "slow". Etale has no such values. What is so or not so is said with a
  named type, as dates.etale says `each.year in Leap_Year`, and not with a field `is_leap` that is
  True or False.

So the base adds nothing to geometric logic. It leaves one thing out: geometric logic allows
any "or" with no end, and the base has only one, a list. A range with no top comes from it: `1..` is every
number that counting up from 1 gets to (4.7).

### 4.3 Every form and what it is short for (the person read it and said it is fine, 22 December)

Etale stays geometric because a file can only be written in forms that are each short for the
base: there is no way to write anything else, so no file needs checking for it. So no form
enters the language without its row here, and a form's row is checked once, not file by file. A
form whose row is at risk is not settled until its translation stays positive or the form
changes (the person, 17 December; into the four signs, 21 December). That whatever is made in the
base is geometric is proved in 4.6. That each form is short for what its row says is still read, since
the rows are in English (OPEN.md 7.18).

| Form | What it is short for | Geometric |
|---|---|---|
| a one-line name, `Minutes_Per_Hour: 60`, and a worked-out value | `:`, a name for what is on its right | yes |
| a path, `train.kind` | `:`, a part's name used from outside its type; every value there has the part (3.9) | yes |
| `is` | what two things say is the same | yes |
| square brackets after `is`, `number is [zeros, counted]` | the text is these parts, each starting at the place where the one before it ends | yes |
| a range, `0..9999` | `\|`: 0, or 1, and so on | yes |
| a choice, `A \| B` | `\|` | yes |
| `in` a choice, a range or a type | the same as one of these | yes |
| `in` a list | there is an item that is the same | yes |
| a type's parts | `:`, there is one thing for each part; a `*` marks one that a call gives | yes |
| a type's own `where:` lines, and `where:` on a part | and | yes |
| a named type, `Very_Late_Stop: Stop` with `where:` lines | and: a Stop, and these facts | yes |
| a call, `Xor(left: a, right: b)` | and: an Xor, its left is a, and its right is b | yes |
| followed by, `[A, B]`, and a quoted text | parts, each starting at the place where the one before it ends | yes |
| `text:`, and a second text, `text_european:` | `:`, a name for the run on its right: the type's parts in the order they are read or printed | yes |
| `text_length:` | a `count:` of the text's characters, leaving out a newline at its end | yes |
| `compared_by: Alphabetical` | an order for a type's texts, Alphabetical in language_new.etale: at the first place where two of them differ in capitals, or else as they are, the one with the earlier character comes first, or the one that ends (4.8) | yes |
| the number of the line where a value read from a text starts, `use.start_line`, or ends, `use.end_line` | a number: how many newlines come before the value's first character, or before its last, plus 1 | yes |
| a list with `count:` | `[ ]`, stopping at a length in its count | yes |
| a list used, `[stops.delay_minutes]` or `[trains.stops]`, and lists joined, `[file.name_lines, own_type.fields]` | `[ ]` again: what each item gives, one after another | yes |
| an earlier item by its number, `owner: Holds_Itself \| Holds` with a `where:` line that puts it further up | `[ ]` with its items numbered: each is made from ones before it, and not only from the last (3.7) | yes |
| everything that fits a type, `found: [Part_Looked_Up]` with no `count:`, in Etale's own rules | `[ ]`: each way to choose the type's parts from the pieces of a file, one after another (3.7) | yes |
| a filter, `[stops]` with `where:` lines | `[ ]` again: each item is kept where the facts hold, and left out where their opposite does | yes |
| `unique: station` | each item's station differs from that of every item before it | yes |
| `ordered_by: station` | each item's station comes after that of the item before it, or counts the same | yes |
| a loop, `first:` and `then:` | `[ ]`, with its two halves written out | yes |
| `until:` | the loop ends at the first item where the fact holds, and at each item before that the fact's opposite holds; if its count runs out first, it makes up nothing | yes |
| `.count`, `.sum`, `.min`, `.max`, `.first`, `.last` | parts of the list type, each a running value read at the last item | yes |
| a count of 0, `[matching_links].count is 0` | a fact about a number: a list is finished before it is counted, so it has one count, and that is 0 when it has no items | yes |
| a calculation, `%`, a comparison, `divisible_by` | counting up, as the table in 4.7 says for each | yes |
| `not_divisible_by` | `\|` of the possible remainders | yes |
| `in: 0.0..120.0` | facts about numbers: the value rounded to as many places as the range shows, so 4.333 is 4.3, and inside the range; a value exactly halfway goes to the even digit, so 3.25 is 3.2 | yes |
| `claim:` | whenever these parts, then this fact: a definition read from its parts to the whole, shown by steps, by trying every value or, for a list's items, by its two halves (3.8) | yes |

Opposites. No form says "not". A filter and the lines `unique:` and `until:` need the opposite of a
fact, and so does refusing a value that lacks one. Each takes it from this table, as another plain
fact. A fact that has no row here cannot be turned round (the person, 22 December).

| Fact | Its opposite |
|---|---|
| `a < b` | `a >= b`, and the other way round |
| `a > b` | `a <= b`, and the other way round |
| `a is b`, for numbers | `a < b`, or `a > b` |
| `a in 2..9` | `a < 2`, or `a > 9` |
| `[late_stops].count in 1..` | `[late_stops].count < 1`, so it is 0 |
| `a divisible_by b` | `a not_divisible_by b`, and the other way round |
| `a is b`, for texts | at some place one holds one character and the other holds another, or one of them ends first |
| `a in Reserved_Word`, a type of texts | however the type's pieces are laid along a's places, at some place a holds another character, or one of them ends first |
| `a is b`, for values with parts | one of their parts differs, or they are of different types |
| `a in Type`, where a may be one of several types | a is one of the others |
| `a in Late_Stop`, a named type | one of the facts that make it a Late_Stop has its opposite: `a.delay_minutes < 2`, or `a.delay_minutes > 9` |
| `a in B \| C` | the opposite for B, and the opposite for C |
| `a in [list]` | a differs from each item, one after another |
| two `where:` facts, both needed | the opposite of one, or the opposite of the other |

- An opposite can be a plain fact because what it is about is finished: a number, or a text or a
  list that has ended. So a value always has the fact or its opposite, never both and never
  neither. A "not" that only means "nothing found yet" has no row, since more could be found.
- "And" turns into "or", and "or" into "and", so only the facts at the bottom are left: which character
  a place holds, and where a text ends. Which of two numbers is less comes from these (4.7).
- A named type's opposite comes from its own facts, not from the named types beside it. Those may
  overlap, and then a filter would both keep and leave out the same item. So a filter needs no
  claim such as Every_Stop_Has_A_Kind.

### 4.4 How the core is written

The rules are written in a small part of Etale itself (chosen 25 November), using only forms
the examples already use: a type with its parts, `where:` lines on a part or under a type's
name, a choice, and `claim:` (18 December). A field worked out by cases was one
of them until 21 December, and language.etale still uses it. The facts the engine gives itself,
its atoms, are a value's field, a character at a place and, as a shortcut, the facts about numbers (4.7)
and about which of two texts comes first (4.8).

Two things differ from version 1 files. First, a type's values are every match among the facts
the engine holds, not texts read from outside: an unstarred part is matched among those facts,
and a starred part is given by a call, as in version 1. Second, a check may look at any line
further up by its number, so a rule can walk through a file's lines (3.7; chosen 25 November, and
in this form 22 December). That is a list too, so the list stays the only way to repeat, and the
rules define the loop on top of it. language.etale walks with a type that calls itself instead,
as in `earlier: Name_Above(name: name, line: line.above)`, until language_new.etale takes its
place. The file being checked comes in as built-in types, as Letter and Digit are built in (5.3).

New forms come only as rules that rewrite them into the base. The engine never grows, and the
chain stays one step: Rust is built from source one release after another, and Go pins an old
version, but here the pin is total.

### 4.5 The core is checked (decided 4 December)

The whole project is built from a checked core: nothing is trusted because someone is expected
to read it, but the seed and the semantics and spec that the engine's proof is measured against
(ENGINE.md 5.1).

1. The engine: small enough to read in full, and proved, in Etale, to do what the core's spec
   says under the machine's semantics (phase 6, chosen 17 December). Its reader refuses any
   form outside the core's part.
2. The core rules: the first part of language.etale, the core's part of Etale written in
   Etale: its forms, its limits and its names. They check the whole of language.etale,
   themselves included. They are the only Etale not checked by other Etale, so they are kept
   small.
3. Version 1's rules: the rest of language.etale, built on the core rules and checked by
   them. That they are enough is proved (4.6).
4. Version 1 files: checked by version 1's rules.

Every type in the rules has a reason, shown by a chain (agreed 17 December, and from 23 December
starting at a proof): a step of a proof in 4.6, the rule in this file that the step uses, the claim
or the `unique:` line that carries it out, the types that claim looks at
through their names or paths through their fields, and a mistake in tests/ that makes the
claim fail. A type that is not only a choice, as `Block: Type | Limited_Definition |
Definition_Group` is, must sit in such a chain. Being reachable from a claim's input is not
enough, since every type of the grammar is reachable from the file. A claim that carries out
no rule here justifies nothing, and nor does one no test makes fail, such as
`claim: entry is entry`. The types for numbers are no rules: their reason is the table in 4.7, which says
what each sign is short for. For now the check reports breaks in the chain and does not refuse:
most types are waiting for checks not yet written. Open: whether the types that only carry
a separator, such as Further_Input and Ended_Under_Item_Line, count as choices or stay
reported until a form for separated lists replaces them.

What "checked" means for now: language.etale keeps to the core's forms and limits, and the proofs
in 4.6 say, in words, which rules are enough for what. A mistake in tests/ shows that a check fires,
and no more than that. Proofs that the engine checks come with its own (ENGINE.md 5.4).

The core's part keeps every check of 3.4 and every check of 3.9 on how code is written,
among them at most three starred fields in a type, except where it differs from version 1 on
purpose: the two differences above. A call's inputs are names or paths, as in version 1: a
quoted text or a number is named as a constant first (`Colon: ":"`, then `class: Colon`)
(decided 4 December). One-line definitions and calculations, `%` among them, are version 1
forms, so the core keeps them with version 1's limits. Not yet true on 4 December: no core
rules exist, and language.etale does not yet keep to this (7.9). Nor, from 15 December, to
the one scheme for every line: language.etale is still written in the forms before it, with
`given` lines on a part, starred parts with a range, the words under a field without a colon
and a case's facts one a line, and the test engine reads rule files in those forms
(PLAN.md).

### 4.6 What is proved of every file (the person, 23 December)

What holds is established by proofs, and not by tests. A test shows what the checks do with one file,
and never that no rule is missing. The proofs are in words, so for now they are checked by reading,
and have to stay short enough for that. Later they are written in Etale and the engine checks them
(ENGINE.md 5.4). A rule is in this file because a step of one of them uses it.

#### Every value comes from the text

In a file that Etale accepts, every value comes from the text being read, or from a text written in the
file.

Proof. A line gives the value, so look at what can stand after the line's colon. language_new.etale has
the whole list, `Part_Definition: Value | Choice | Calculation | Call`, with a range too for a one-line name, and
it comes to four cases:

| After the colon | Where the value comes from |
|---|---|
| a number, or a text in quotes | it is written in the file |
| a type's name, a range, a choice, or `[Stop]` with a `count:` | it is read, so it is a piece of the text; or it has a star, and a call names a value for it; or it is the only one that fits |
| a value's name, a path, a list used, a list with a word after it, or a calculation | it is made from the values that the line names |
| a call, on a loop's `first:` and `then:` lines too | it is made from the values that the call names |

A piece of the text and what is written in the file end the asking. All the others lead to values, so
ask the same of those. Etale makes its values one after another: down the lines of a type, along the
items of a list, and a call makes its whole value before the line it is on is done. A line uses only
values that are already made. So each answer leads back to something made earlier, and going back comes
to an end, which can only be a piece of the text or a text written in the file. Both are made of
characters.

The only one that fits is `out` in xor.etale, once `left` and `right` are given: the type's facts name the
values that settle it. So is a text that a `where:` line puts together after `is`, as the types for numbers do
(4.7). In Etale's own checks a part is looked for among the pieces of the file, so it is
one of them. A claim's parts are left out, since a claim is about any value.

| The proof uses | The rule | What carries it out in language_new.etale |
|---|---|---|
| a name stands for one thing, on a line above | 3.3, 3.4 | Every_Use_Defined, `unique: name` in Etale_File and in Type, No_Bare_Part_In_A_Filter |
| a name shows whether it is a block's or a part's | 3.4 | Type_Name and Part_Name, as which every name is read |
| a path leads to a part that is there | 3.9 | Every_Path_Leads_To_A_Part, Every_Type_Before_A_Dot_Is_Around_It |
| a line uses only values already made | 3.4, 3.6 | Every_Own_Path_Names_A_Part_Above, Every_Own_Path_Is_In_A_Filter, Every_Own_Name_Is_A_Parts_Type, Every_Own_Part_Is_Found_Further_Up, No_Loop_Uses_Its_Own_List, Every_Word_In_Its_Place |
| a value is made only from values | 3.4 | No_Type_For_A_Value |
| a type's name is read, has a star, or fits only one | 3.4 | Every_Part_Has_A_Source, Every_Part_Is_Read_Once, Every_Entry_Has_A_Text, No_Called_Part_Has_A_Text, No_Called_Name_Has_A_Text, No_Ending_Loop_Has_A_Text |
| a call names a value for each star, once | 3.3 | Every_Part_Asked_For_Is_Given, Every_Input_Is_Asked_For, `unique: field` in Call |
| a value with a star is made only by a call | 3.4 | No_Star_Without_A_Loop, No_Star_In_A_Text, Every_Loop_Is_Whole, Every_Loop_Makes_Its_Items |
| only one fits | 3.9, a call to a choice of named types | the engine, and until then checks/etale-checks.py, for any file |

OPEN.md 7.15 lists two small gaps in the rows on paths and on values already made.

#### Every line that works something out gives one value

In a file that Etale accepts, a line that works something out gives one value, whatever the values above it
are.

Proof. Go down the lines. A line uses only values that are already made, and a path leads to a part that is
there (the first proof). So what is left is that each form gets what it can work on:

| After the colon | Why it gives one value |
|---|---|
| a value's name or a path | it is the value that it names. Outside square brackets a path starts at one value, and not at a list |
| a list used, or lists joined | what the items give, one after another, which may be nothing |
| `.count` | a list ends, so it has one count |
| `.sum` | its items are numbers, and numbers add up to one number (4.7) |
| `.first`, `.last` | the list has an item |
| `.min`, `.max` | the list has an item, and its items are all numbers, or all texts in an order: of any two different ones, one comes first (4.7, 4.8) |
| `+`, `-`, `*` | each side is one number (4.7) |
| `%` | each side is one number, and the right one is above 0 (4.7) |
| `/` | the same, and the quotient has an end: an `in:` line rounds it, or what is divided is a number less what is left over of it, which is some number of times the right side |
| a call | each star gets a value that fits it, and the type has just one value for what its stars get |

A fact asks the same of its two sides, so it holds or its opposite does: `<` and the others like it get two
numbers, or two texts in an order; `divisible_by` and `in` a range get numbers; and square brackets after `is`
hold only what has a text.

Some of these need a reason, since they are not to be seen from the types alone. A reason is found going up the
lines, so it comes to an end. It may be a `where:` line: what one says of a part can be asked as soon as that part is
made, and a value that fails it goes no further. An `in:` line asks the same: that the value is inside its range.

A list has an item when one of these holds:

- its `count:` starts at 1 or more, or the type's own `where:` line says so, as `[uses].count in 1..` does;
- it keeps all of its lists, and one of them is one value or has an item, as in `[shelf, more_shelves]`;
- beside it, in the same named type or under the same line, a `where:` line says so: `[each.states_above].count in
  1..`.

A path in square brackets gives an item when what stands before the dot is one value or has an item, and every
part that it leads to gives one.

What a number can be at least and at most, and when it is whole:

| The number | At least | At most | Whole |
|---|---|---|---|
| of a type of numbers: `1..`, `10 \| 30 \| 60` | the smallest that is written | the largest, unless the range has no high end | when none that is written has a point |
| a calculation with an `in:` line | the range's low end | its high end | when neither end has a point |
| that a `where:` line keeps in a range or compares with a number: `less in 0..100`, `balance_after >= 0` | what it says | what it says | in a range, when neither end has a point |
| a count | 0, and 1 where the list has an item | | always |
| the number of a line | 1 | | always |
| `a + b` | the least of both, added | the most of both, added | when both are |
| `a * b` | the least of both, multiplied, where neither can be below 0 | | when both are |
| `a / b` | 0, where a cannot be below 0, since b is above 0 | | when both are, since it has an end |
| `a % b` | 0 | | when both are |
| `a - b` | 0, where b is what is left over of a, and a cannot be below 0 | | when both are |

An empty place says that no reason is known (4.7 proves the others). A `where:` line counts where it stands in the
type that uses the number, and says it of that very name or path. A type's own counts for every value of the type,
so also for `previous.balance_after` in Bank_Account. Of a calculation with an `in:` line only the range counts,
since a value may round to less than it was.

A number is above 0 when the least it can be is, or when a `where:` line says that it is, as `price > 0`.

A value fits a star when one of these holds:

- the part that it comes from is defined as the star is, as `free_line: Free_Line` for `line*: Free_Line`;
- everything that it can be stands in the star's type, and no `where:` line narrows that type. So a Late_Stop fits
  `stop*: Stop`, and a Stop does not fit `stop*: Late_Stop`;
- it is a number that an `in:` line or a `where:` line puts in the very range that the star asks for;
- it is a whole number, at least the low end of the star's range, and at most the high end. A whole number that is
  at least 0 and is not 0 is at least 1. A `where:` line with `> 0` says that it is not 0, and so does a loop's
  `until: previous.result is 0`, on the `then:` line, since there is a next item only where the last one was not 0.

Values are made one after another, so when a call gives one, all that it is made from fits already, and the reasons
hold.

A type has just one value for what its stars get when nothing else in it is open: its other parts are worked out,
or read from the text. Its own `where:` lines may still refuse the text. A choice of named types, and a type with a
part that nothing gives, as the `out` of Three_Bits, are tried on every value that their stars may have, and have to
have one value for each.

| The proof uses | The rule | What carries it out in language_new.etale |
|---|---|---|
| what a sign or a list word works on is there | 3.9 | Every_Value_Holds_Something |
| arithmetic, a range, `.sum` and `in:` get numbers | 3.9 | Every_Number_Asked_For_Is_One |
| a comparison, `.min`, `.max` and `ordered_by:` get numbers, or texts in an order | 3.9 | Every_Comparison_Has_An_Order |
| one value where one is asked for, and not a list | 3.3, 3.9 | No_List_For_One_Value |
| square brackets after `is` hold what has a text | 3.3 | Every_Piece_Has_A_Text |
| a list asked for an item has one | 3.9 | Every_List_Asked_For_An_Item_Has_One |
| a divisor is above 0 | 3.9 | Every_Divisor_Is_Above_0 |
| a quotient has an end | 3.9 | Every_Quotient_Has_An_End |
| what a call gives fits what the type's stars ask for | 3.9 | Every_Star_Is_Given_What_It_Asks_For |
| a call to a choice of named types finds just one | 3.9 | the engine, and until then checks/etale-checks.py, for any file |

In Etale's own file a number is kept as it is written, as a text of the type Number (4.7), and the rules count
such a text as a number there.

No proof uses four of the rules on values; they are for whoever reads a file (3.9). No_Two_Wrapping_Values_Compared
refuses a comparison that has an answer, but seldom the one that was meant: ten past midnight is less than ten to
midnight. Every_Remainder_Can_Wrap refuses a `%` that changes nothing, and Every_Range_Holds_A_Number a range such as
`9..2`. No_More_Than_Three_Stars keeps a call short.

#### Nothing needs a "not"

For any type and any text, either the text fits, or a plain fact about what it does hold shows that it
does not. Never both, and never neither.

Proof. Go down the file, and for each type go from short texts to longer ones, so that all that a
step needs is done before it.

1. `"a"`. A text fails it when it has more than one character, or when its one character is one of
   the other 127.
2. `A | B`. A text fails it when it fails A and fails B.
3. `[A, B]`. Cut the text at each place in turn. It fails when at every cut the first half fails A or
   the second half fails B. A text has an end, so the cuts are a list that ends, and both halves are
   shorter than the text, so they are done.
4. `[A]` with a `count:`. A list is one A, or a shorter list and one more A, so this is steps 2 and 3.
5. A type with `where:` lines. A text fails it when it fails without them, or when one of the facts
   has its opposite: that is the table of opposites in 4.3, whose rows lead to the characters at a
   place, to where a text ends, to types and lists that are done, and to numbers, where counting up from
   one of two gets to the other (4.7).

So an opposite is always something found, and never "nothing was found". Every step is made of or, and,
the same, "there is a place", and a list, and geometric logic has all of these. So whatever is made in
the base is geometric, its opposites too. The proof uses that every character is on the list, that a
text ends and is never empty (4.1), and that nothing rests on itself (3.4), or "done before it" would
not be true.

It leaves out one form: a loop with `until:` whose `count:` has no top, as in
programs/programs_log.etale. Its items are made and not read, so no end of a text stops it, and nothing
here shows that it ends. The step budget stops it (3.10; OPEN.md 7.18). The lists in the types for numbers are
made too, with no top, but there a fact says how long each one is, and 4.7 proves that there is one that long.

#### Order

Order is where things stand (4.1), so a line has to do with order only if it asks for that:

| Asks where something stands | Asks only what something says |
|---|---|
| square brackets on a type's line, a `text:` line or a list's own line, or after `is` | `\|`, `..` and a quoted text |
| `.first`, `.last` and `ordered_by:` | `is`, `in` and `unique:` |
| `first:`, `then:`, `until:` and `previous` | `.count`, `.sum`, `.min`, `.max` and `text_length:` |
| `start_line` and `end_line` | a calculation, `<` and the others like it, `compared_by:` |

So order not mattering needs no form: it is what is left when no line asks for order.
`[hour, ":", minute]` says that there is an hour, a colon and a minute, and that each starts where the
one before it ends. Only that last part is order. A text that may hold two things in either order is an
or of the two orders, `[Letter, Digit]` and `[Digit, Letter]`, each with a name.

A line that asks a list only what its items say gives the same answer in any order of the list.

Proof. Swap two neighbours. Each still says what it said. So `in`, `unique:` and a filter find the
same. `.count` goes up by 2 either way, `.sum` goes up by the same two numbers, and `.min` and `.max`
keep the smaller or the larger of the same two. Swapping neighbours again and again puts a list in any
order, so every order gives the same answer.

A value that is to be the same whatever the order, such as a set of stations, lets in only one of the
orders, with `unique:` and `ordered_by:` on the same part, as the index of timetable.etale does. Two such
lists with the same items say the same.

Proof. The first item of each comes before all the rest, so it is the same item in both. Take it off
both lists. What is left has the same items again, in order, each once, and is shorter. So both run out
together.

Both proofs use an order in which one of any two different texts comes first, and what comes after a
second text comes after the first as well. Numbers have such an order (4.7), and so do names (4.8).

#### A claim that is accepted holds

For all values that fit a claim's parts and their `where:` facts, the fact on its `claim:` line holds.

Proof. A claim is accepted in one of three ways (3.8).

With steps. Go down them. Each follows from the `where:` facts and the steps above it by one kind of step,
and each kind gives only what holds, so every step holds, and the claim, which follows by one more:

| Kind of step | Why what it gives holds |
|---|---|
| a definition, from its parts to the whole, as `stop in Very_Late_Stop` | the definition says that a Stop with those facts is a Very_Late_Stop, and asks nothing more. A filter says the same of an item of its list, and a choice of each thing it names |
| a definition, from the whole to a part | the same definition, read the other way |
| a call, as `division.number is before.result` | the call made the value with that part |
| fixed values | a number is in a range when it is not below the one end or above the other, and both ends stand in the file |
| the first or the last item of a list is in it, and a list with something in it has a count of 1 or more | that is what a list is (4.1) |
| the seven number rules | 4.7 |
| a cited claim | it stands above, so it is proved already, for all values that fit it. The step gives each of its parts a value of the part's type, its `where:` facts hold of them, and it has no other part, so these values fit it |

With no steps, tried on every value. The fact reads some of the parts, and is worked out for every value
that those can have. The other parts change nothing. Two numbers on the same side of every number that they
are compared with give the same answer to each fact, so one is tried for both.

About every item of a loop. The loop's list is its first item, or a shorter list and one more item, made
from the last one before it. The first half shows the fact for the first item, and the second for an item
made from any item that has it, with nothing more taken as given than what holds whenever the loop makes
another item. So go along the list: the first item has it, then the second, and so on to the last.

A claim never rests on itself, since a name is used only below its definition (3.4).

A claim whose `where:` facts no value can have holds as well, and says nothing (OPEN.md 7.18).

| The proof uses | The rule | What carries it out |
|---|---|---|
| each step, and the claim, follows by one of the kinds | 3.8 | nothing yet in language_new.etale; until then checks/etale-checks.py, for any file |
| a claim with no steps is tried on every value, or has both its halves | 3.8 | the engine, and until then checks/etale-checks.py |
| a step's call names a claim | 3.8 | Cited_By_A_Call |
| a claim has no text, no star and one `claim:` line | 3.8 | Every_Claim_Has_Its_Own_Type |

#### No way around

Whatever a writer puts in a file, if Etale accepts it, then what it says is made from characters with the
four signs.

Proof.

1. An Etale file is a text. Etale accepts only a text that fits the type Etale_File, which
   language_new.etale builds up from the characters, as it does any other type.
2. That type lists all that a file can hold. This line is the whole list of what a name can be defined
   as:

   ```
   Part_Definition: Value | Choice | Calculation | Call
   Definition: Part_Definition | Range
   ```

   The first is for a part, whose range has to have a name of its own (3.9). So `not: kind is "fast"` does not fit, since it defines a name as a fact. It is refused as 25:99 is
   refused as a Time. `not: Train_Kind` does fit: it is a part that is only called not.
3. Each thing on the lists is short for the four signs, as its row in 4.3 says, where the row fits: a
   `count:` says something of a list, and nothing of a sum. So a line is refused where it would mean
   nothing (the table below).
4. A file cannot add to the lists. It can only name types of its own, and it has no way to name, change
   or leave out the language's rules.

| The proof uses | The rule | What carries it out in language_new.etale |
|---|---|---|
| a file is written in the forms, and in nothing else | 3.3, 3.4 | Etale_File, and the types it is built from |
| a line under another stands where its row fits | 3.3 | Every_Line_Has_Its_Place, Every_Limit_Has_Its_Place, Every_Loop_Is_Whole, Every_Counted_List_Is_Of_A_Type |
| a star, a claim and a text's brackets have what their rows ask for | 3.3, 3.8 | Starred_Part, Every_Claim_Has_Its_Own_Type, Every_Entry_Of_A_Text, Every_Entry_Has_A_Text |
| a name, `each` and `previous` say something where they stand | 3.4, 3.6 | the rules of the first proof |
| arithmetic, a comparison, `in`, a list word and square brackets after `is` get what they can work on | 3.9 | the rules of the proof on one value |
| a claim that is accepted holds | 3.8 | the proof above |

So nobody is asked to keep to the rules: a text fits, or it is refused. Two things no language can stop.
Someone may run a changed checker, so whoever relies on a file checks it themselves, with an engine and a
language file whose checksums they know. And someone may put a strong name on a weak type:
`Safe_Program: Text` is a correct line, and only reading it shows that it promises nothing. So files have
to stay easy to read.

### 4.7 Numbers, from digits (the person, 23 December)

A number is a text of digits, and one fact is enough: which number is one more. The rest is counting up (the
person chose counting; OPEN.md 7.13 has the other ways). language_new.etale says it in the types from Zero to
Number_With_A_Minus. They are told the order of the digits, `Digits_In_Order: "0123456789"`, and that a 9 goes
back to 0.

One more, from One_More:

- 128 and 129: the last digit goes up, to the one after it in Digits_In_Order.
- 129 and 130: the 9s at the end become 0s, and the digit before them goes up.
- 99 and 100: with no digit before the 9s, a 1 goes in front.
- -5 and -4: the same as 4 and 5, the other way round. After -1 comes 0.

```
Digit_Goes_Up:
  number*: Whole_Number
  front: Digits
  old_digit: Digit
  new_digit: Digit
  ends: [Nine_To_Zero]
    count: 0..
  lower_digits: Digits
  higher_digits: Digits
    where: Digits_In_Order is [lower_digits, old_digit, new_digit, higher_digits]
  next: Whole_Number
    where: number is [front, old_digit, ends.old]
    where: next is [front, new_digit, ends.new]
```

In 129 the front is 1, the 2 goes up to 3, and `ends` is one 9 that becomes a 0.

A Counting is the numbers from a low one up to a high one, each one more than the one before it. That is what
the signs are short for:

| Form | What it is short for |
|---|---|
| `a <= b` | there is a Counting whose low is a and whose high is b |
| `a < b` | there is one from one more than a up to b |
| `a + b` | from a, count as many numbers as from 0 to b (Addition): 9 + 3 is 9, 10, 11, 12, as many as 0, 1, 2, 3 |
| `a - b` | the number that b has to be added to, to give a |
| `a * b` | from 0, add a, b times (Multiplication): 4 * 3 goes 0, 4, 8, 12, as many as 0, 1, 2, 3 |
| `a % b` | what is left over when b has gone into a as many times as it can, so less than b (Division) |
| `a / b` | how many times b goes into a, with nothing left over (Division) |
| `a divisible_by b` | nothing is left over |
| `.count` and `.sum` | from 0, one more for each item, or each item added |
| `.min` and `.max` | the item that is no more, or no less, than any other |

A `/` that may leave something over has an `in:` line (3.9), which says how many places the answer has. With one
place, 13 / 3 is 130 tenths divided by 3: 43 tenths, with 1 left over. That is less than half of 3, so the
answer stays 4.3. With more than half left over it is one tenth more, and with just half the even one of the two.

None of this goes round in a circle. `count: 0..` and `count: 1..` in these types say only whether a list may be
empty, and two lists have the same count when their items pair off, first with first. Neither needs a number.

How a number is written does not change which number it is:

- 007 is 7, with the zeros in front left off (Number_With_Zeros). A `text_length:` asks for such zeros.
- 19.99 is 1999 hundredths, so one more is one more in the last place (Number_With_A_Point). Two numbers are
  added or compared with as many places each: 20 is first written 20.00.
- -0.50 is -50 hundredths (Number_With_A_Minus), and -0 is no number (Claude's reading, to change at review).

Adding a number below 0 is taking away the same number without its minus, and taking one away is adding it. That,
`*`, `/` and `%` below 0 or with a point, and the rounding of an `in:` line are so far only in words
(OPEN.md 7.13).

Nobody writes these lists, and the engine does not make them. It does its arithmetic at once, as a shortcut to be
proved (ENGINE.md 5.4).

#### Every number has one next number, and one before it

Proof. Cut a whole number before the 9s at its end, if there are any. The digit before that cut is not a 9, so just
one digit comes after it in Digits_In_Order, and with that digit in its place and 0s for the 9s it is the next
number. With no digit before the 9s, the next number is a 1 and as many 0s.

The other way, cut a whole number other than 0 before the 0s at its end, if there are any. The digit before that
cut is not a 0, so just one digit comes before it in Digits_In_Order, and with that digit in its place and 9s for
the 0s it is the number before. Where that puts a 0 in front of 9s, the 0 is left off: 99 comes before 100.

Below 0 the two change places: -5 comes before -4 because 4 comes before 5. And -1 comes before 0.

#### Counting up from 0 gets to every whole number, and to none twice

Proof. To none twice: if it did, the numbers just before would be one number as well, and so on back to the 0 at the
start, so 0 would come after a whole number too. But a number that comes after a whole number has a digit that went
up, or a 1 in front, so it is not 0.

To every one: go back from the number, one at a time. Each step back leaves fewer digits, as from 100 to 99, or as
many, and then the first digit that changes has gone down, as from 130 to 129. So no number comes twice on the way
back. There are only so many numbers with as many digits or fewer, so going back ends, and it ends at 0, the one
whole number with no whole number before it. Counting up from 0 is the same way forward.

#### Of two different numbers, counting up from one gets to the other, and never back

Proof. Counting up from 0 gets to one of two whole numbers first, and counting on from that one gets to the other.
Getting back would be getting to a number twice. Below 0 it is the same the other way round, and from -1 counting
goes on to 0.

So of `a < b`, `a is b` and `b < a` just one holds, and it is something found, as the table of opposites in 4.3
needs.

#### Each sign gives one number

Proof. `a + b`: counting up from 0 gets to b, so there is one list of the numbers from 0 to b. Every number has one
next number, so one list as long starts at a, and its last number is the total. `a - b`: every number has one before
it, so one list as long ends at a, and its first number is the answer. `a * b`: there are as many additions as
numbers from 0 to b. The first starts from 0, each later one from the total of the one before, and the last one
from the answer.

`a / b` and `a % b`, for a b of 1 or more: add b to 0 again and again. Each time counts up by 1 or more, and counting
up from 0 gets to a, so after some time it is past a. The last total that is not past a is the product, and less than
b is left over. One time fewer would leave b or more, and one time more would be past a, so nothing else fits. An
`in:` line then keeps the answer or takes the next one up, by what is left over.

#### More on both sides gives no less

Let a be no more than c, and b no more than d. Then `a + b` is no more than `c + d`. And `a * b` is no more than
`c * d`, where a and b are not below 0.

Proof. That a is no more than c says that counting up from a gets to c. Count one further from each: the first still
gets to the second. Do so for as many numbers as b asks, and `a + b` is no more than `c + b`; and counting on from
there gets to `c + d`, since counting up from b gets to d. `a * b` is a added b times, and `c * d` is c added d times.
Each time as much is added or more, and it is done as often or more, with nothing below 0 among what is added.

#### The seven number rules of 3.8

| Rule | Proof |
|---|---|
| 1. same value | they are one number, so what one says the other says |
| 2. chain | count up from a to b, and then on to c |
| 3. range | a range is its low end, and numbers that counting up from there gets to |
| 4. remainder | what is left over is a Whole_Number, and counting up from 0 gets to all of those |
| 5. taking away | counting up from `x - y` gets to x, by what `-` is short for |
| 6. a number less its own remainder | it is the product in Division, a Whole_Number |
| 7. dividing | with no `in:` line nothing is left over, so x is y, added `x / y` times. y is 1 or more, so each time counts up as far as adding 1 does, or further, and 1 added `x / y` times is `x / y` |

With a point they hold in the same way, with every number counted in its last place.

### 4.8 Alphabetical, from the characters (the person, 23 December)

Which of two texts comes first is settled at the first place where they differ: the one with the earlier
character there comes first, or the one that has ended. language_new.etale says so in Comes_First.

```
Has_An_Earlier_Character:
  earlier*: Text
  later*: Text
  alike: Any_Characters
  difference: Two_In_Order
  early_rest: Any_Characters
  late_rest: Any_Characters
    where: earlier is [alike, difference.early, early_rest]
    where: later is [alike, difference.late, late_rest]
```

Osaka comes before Oslo: `alike` is Os, and then an a comes before an l. Oslo comes before Oslo S, since it
ends first.

Alphabetical writes both names in capitals and asks this of them. Where they are the same in capitals, it asks
it of the names as they are: OSLO, Oslo and oslo are one name in capitals, and then the capital comes first.
`Alphabetical(earlier: a, later: b)` says that a comes before b.

Characters_In_Order holds every character, once, by its code (3.5), but each small letter stands right after its
capital. So a space and the digits come before any letter. `[`, `_` and the four others whose codes lie between
Z and a come after the letters (Claude's reading, to change at review).

#### A text has one text in capitals

Proof. Each of its characters is a small letter or is not. A small letter stands right after just one capital in
Letters_In_Order, and becomes that one. Any other character stays as it is.

#### Of two different texts, just one comes first

Proof. Go along both while their characters are the same. Texts end, so this comes to an end, and there the two
do not both end, since they are different. If one ends there, it comes first, by Ends_First. If neither does, each has
another character there, and Characters_In_Order holds each character once, so just one of the two characters
stands before the other. No other place can settle it: before that place the two texts have the same characters,
and `alike` holds everything up to the first place where they do not.

A text never comes before itself, since it has no such place.

In Alphabetical order: if the two are different in capitals, just one comes first there. If they are the same in
capitals, neither comes first there, and just one comes first as they are.

#### What comes after a second text comes after the first

If one text comes before a second, and the second before a third, then the first comes before the third.

Proof. Take the first place where the three are not all the same, with the end of a text counted as earlier than
any character. Up to there they are alike. At that place the first is no later than the second, and the second no
later than the third, and they are not all the same. So the first is earlier than the third.

In Alphabetical order, do this in capitals, or, where all three are the same in capitals, as they are.

## Sources

- wisp (SRFI 119): https://srfi.schemers.org/srfi-119/srfi-119.html
- Fisher and Bezem, Skolem Machines and Geometric Logic: http://dx.doi.org/10.1007/978-3-540-75292-9_14
- W. V. Quine, Concatenation as a basis for arithmetic (1946): arithmetic from texts put one after
  another, with no empty text: https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/concatenation-as-a-basis-for-arithmetic/4A4E16B4F4B54751FEDD97C30231963D
- R. M. Smullyan, Elementary formal systems (1961): what can be proved, worked out on texts alone:
  https://typeset.io/pdf/elementary-formal-systems-4bkko4i3xk.pdf
- Metamath: https://us.metamath.org/
