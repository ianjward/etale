"""Checks on this repo, until an engine can run language_new.etale. Nothing rests on them.

  python3 -I checks/etale-checks.py .            every check, on examples/, programs/ and language_new.etale
  python3 -I checks/etale-checks.py . FILE ...   reading, layout, rules and rows only, on any files, such as
                                                 a copy of an example with one change
  python3 -I checks/etale-checks.py . --language FILE   the same, on a changed copy of language_new.etale

The built-in names count as given above every file but the language file. Which file that is, only the caller
says, and never the file itself: a file that could say so would let itself off a rule.

1. Reading: the types in language_new.etale are used as a grammar, and a file has to read in
   exactly one way.
2. Layout: at most 10 items in a type, 7 lines under a line and 7 choices; no path with two dots; a type
   alone in square brackets has a count: line.
3. Rules: every claim: and unique: line of language_new.etale, run from its own lines on the
   values a file was read as. A type with a part of its own type is run again and again, until nothing new
   appears. A path to a part that a value does not have stops the run. One more file, ACCEPTED, is made to be
   right where the examples are plain: types that share the names of parts, and a list filtered by type.
4. Claims: in any file but language_new.etale, whose own claims are the rules above, each step follows from the facts
   above it, a claim about every item of a loop has its two halves, and any other claim with no steps holds for every
   value. language_new.etale does not ask this yet, so the kinds of step are written out here, from LANGUAGE.md 3.8.
   And a call to a choice of named types finds just one, for every value that the type's stars may have (4.6).
5. Rows: every form a file uses has a row in LANGUAGE.md's table of what each form is short for, and that
   row says it is geometric. A type added to language_new.etale is reported until ROWS or HOLDERS names it.
6. Numbers and order: the types for numbers in language_new.etale, run from their own lines, give what plain
   arithmetic gives for small numbers, and the types for order put a few texts in the order that sorting by codes
   does. That finds a line changed by mistake, and proves nothing (LANGUAGE.md 4.7 and 4.8 do).
Each mistake listed at the end of tests/README.md is made too, and has to be refused at its line, by the rule
it is listed under in RULE_MISTAKES. Each rule needs a mistake that nothing else refuses, so that with the rule's
line left out the file gets through. A rule without one is reported. All of it takes about three minutes.
"""
import functools, glob, itertools, multiprocessing, os, re, sys
from fractions import Fraction

sys.setrecursionlimit(100000)
NUMBER = r"-?\d+(?:\.\d+)?"
ESCAPES = {"n": "\n", '"': '"', "\\": "\\", "NUL": "\0", "TAB": "\t", "CR": "\r", "ESC": "\x1b", "DEL": "\x7f"}
ESCAPES.update({f"{code:03}": chr(code) for code in range(1, 32) if chr(code) not in "\t\n\r\x1b"})

# ---------------------------------------------------------------- a file's lines, as types

def unquote(quoted):
    body, out, at = quoted[1:-1], "", 0
    while at < len(body):
        if body[at] == "\\":
            escape = next(name for name in ESCAPES if body.startswith(name, at + 1))
            out += ESCAPES[escape]; at += 1 + len(escape)
        else: out += body[at]; at += 1
    return out

def split(line, separator):
    """split a line, but never inside a quoted text"""
    parts, part, at, quoted = [], "", 0, False
    while at < len(line):
        if quoted and line[at] == "\\": part += line[at:at + 2]; at += 2; continue
        if line[at] == '"': quoted = not quoted
        if not quoted and line.startswith(separator, at): parts.append(part); part = ""; at += len(separator); continue
        part += line[at]; at += 1
    return parts + [part]

def load(text):
    """name -> {"line": definition, "limits": [...]} or {"items": [[head, definition, limits], ...]}"""
    types, current, item = {}, None, None
    for line in text.split("\n"):
        if not line.strip(): continue
        depth = (len(line) - len(line.lstrip())) // 2
        head, *rest = split(line.strip(), ": "); rest = ": ".join(rest)
        if depth == 0 and line.endswith(":"): current = types[line[:-1]] = {"items": []}
        elif depth == 0: current = types[head] = {"line": rest, "limits": []}
        elif depth == 1 and "items" in current: item = [head, rest, []]; current["items"].append(item)
        elif depth == 1: current["limits"].append((head, rest))
        else: item[2].append((head, rest))
    return types

def bounds(limit):
    if ".." not in limit: return int(limit), int(limit)
    low, high = limit.split(".."); return int(low), int(high) if high else None

def parts_of(a_type):
    return {head.rstrip("*"): (definition, limits) for head, definition, limits in a_type["items"]
            if head not in ("text", "where", "claim")}

# ---------------------------------------------------------------- 1. reading

class Reader:
    """for each type and each place, the places where it can end, and in how many ways"""
    def __init__(self, types, text): self.types, self.text, self.known, self.furthest = types, text, {}, 0
    def word(self, word, at, parts):
        if word.startswith('"'):
            self.furthest = max(self.furthest, at); quoted = unquote(word); return {at + len(quoted): 1} if self.text.startswith(quoted, at) else {}
        if parts and word in parts: return self.definition(*parts[word], at)
        return self.name(word, at)
    def step(self, ends, word, parts, allowed=lambda word, start, end: True):
        after = {}
        for start, ways in ends.items():
            for end, more in self.word(word, start, parts).items():
                if allowed(word, start, end): after[end] = after.get(end, 0) + ways * more
        return after
    def definition(self, definition, limits, at):
        limits = dict(limits)
        if definition.startswith("["):
            words, ends = split(definition[1:-1], ", "), {at: 1}
            if "count" not in limits:
                for word in words: ends = self.step(ends, word, None)
                return ends
            low, high = bounds(limits["count"]); out, count = {}, 0
            while ends:
                if count >= low:
                    for end, ways in ends.items(): out[end] = out.get(end, 0) + ways
                if count == high: break
                ends = self.step(ends, words[0], None, lambda word, start, end: end > start); count += 1
            return out
        out = {}
        for word in split(definition, " | "):
            for end, ways in self.word(word, at, None).items(): out[end] = out.get(end, 0) + ways
        return out
    def name(self, name, at):
        if (name, at) not in self.known: self.known[name, at] = self.type(self.types[name], at)
        return self.known[name, at]
    def type(self, a_type, at):
        if "line" in a_type: return self.definition(a_type["line"], a_type["limits"], at)
        parts, line = parts_of(a_type), next((item for item in a_type["items"] if item[0] == "text"), None)
        if not line: return {}
        empty = [definition[1:-len("].count is 0")] for head, definition, _ in a_type["items"] if head == "where" and definition.endswith("].count is 0")]
        barred = [(parts[one][0][1:-1], group) for one in empty for head, fact in parts[one][1] if fact.startswith("each in ") for group in split(fact[len("each in "):], " | ")]
        allowed = lambda word, start, end: not any(word == part and self.name(group, start).get(end) for part, group in barred)
        ends = {at: 1}
        for word in split(line[1][1:-1], ", "): ends = self.step(ends, word, parts, allowed)
        length = dict(line[2]).get("text_length")
        if length: low, high = bounds(length); ends = {end: ways for end, ways in ends.items() if low <= end - at <= high}
        return ends

READERS = {}
def reader(grammar, text):
    """the Reader of a file, kept for the last few files, since reading is what takes long"""
    if (id(grammar), text) not in READERS:
        while len(READERS) > 3: del READERS[next(iter(READERS))]
        READERS[id(grammar), text] = grammar, Reader(grammar, text)
    return READERS[id(grammar), text][1]

def ways(grammar, text): return reader(grammar, text).name("Etale_File", 0).get(len(text), 0)

def unread_line(grammar, text):
    """for a file that does not read, the line where reading got furthest (LANGUAGE.md 3.9)"""
    assert len(text) not in reader(grammar, text).name("Etale_File", 0), "this file reads"
    return 1 + text.count("\n", 0, min(reader(grammar, text).furthest, len(text) - 1))

# ---------------------------------------------------------------- 2. layout

def layout(text):
    wrong = []
    for name, a_type in load(text).items():
        if "items" in a_type:
            if len(a_type["items"]) > 10: wrong.append(f"{name} has {len(a_type['items'])} items")
            wrong += [f"{name}, {head}: {len(limits)} lines under it" for head, definition, limits in a_type["items"] if len(limits) > 7]
        elif re.fullmatch(r"\[[A-Z]\w*\]", a_type["line"]) and "count" not in dict(a_type["limits"]): wrong.append(f"{name}: a type alone in brackets with no count: line")
        elif len(a_type["limits"]) > 7 or len(split(a_type["line"], " | ")) > 7: wrong.append(f"{name} has too many lines or choices")
    bare = re.sub(r'"(?:[^"\\]|\\.)*"', '""', text)
    return wrong + [f"a path with two dots, {path}" for path in re.findall(r"\b[A-Za-z_]\w*\.\w+\.\w+", bare)]

# ---------------------------------------------------------------- 3. rules

class Text(str): pass

@functools.lru_cache(None)
def fact_parts(fact):
    """a fact as its left side, its sign and its right side"""
    sign = next(sign for sign in ("is", "<", "<=", ">", ">=", "in", "divisible_by", "not_divisible_by") if len(split(fact, f" {sign} ")) == 2)
    left, right = split(fact, f" {sign} "); return left, sign, right

@functools.lru_cache(None)
def term_parts(word):
    """a number or a quoted text as its value; a name, a path, a list, its count, or its first or last item as the names in each of its entries"""
    if re.fullmatch(NUMBER, word): return "value", int(word)
    if word.startswith('"'): return "value", unquote(word)
    word, _, asked = word.partition("].")
    return asked or ("list" if word.startswith("[") else "one"), tuple(tuple(one.split(".")) for one in split(word.strip("[]"), ", "))

def numbered(value):
    """a number as it is, and one written in a file as the number that it says"""
    return exactly(value) if isinstance(value, str) else value

def as_written(number):
    """a number as a file writes it, 0.4 for 2/5"""
    places = next(places for places in itertools.count() if number * 10 ** places % 1 == 0); digits = str(abs(int(number * 10 ** places))).rjust(places + 1, "0")
    return "-" * (number < 0) + (digits[:-places] + "." + digits[-places:] if places else digits)

def flat(values): return [item for value in values for item in (value if isinstance(value, list) else [value])]

class NoItem(Exception): """a list word that asks for an item, on a list with none: so there is no such value"""

class File:
    """a file as the values it was read as, and what the rules in language_new.etale say of it. A type with no text:
    has a value for each way to choose its parts from those values, and every rule is run from its own lines. A value
    is its parts by name, with the name of its type under " type", since a part may be named type, and its characters
    under " says" where it was read. `is` asks only what two things say (LANGUAGE.md 4.1). The built-in names
    stand on a line 0 above every file but the language file."""
    def __init__(self, types, text, is_language):
        self.types, self.text, self.reader, self.read, self.made, self.known, self.texts = types, text, reader(types, text), [], {}, {}, {}
        self.sayings, self.said_by, self.pieces, self.piece_of, self.by_part = {}, {}, {}, {}, {}
        self.file = self.build("Etale_File", 0, len(text))
        if not is_language:
            above = {"start_line": 0, "end_line": 0}; pairs = built_in_names(types); lines = [{" type": "Definition_Line", " says": f"{name}: {definition}", **above, "name": name, "definition": definition} for name, definition in pairs]
            self.file.update(above, end_line=self.file["end_line"], name_lines=lines + self.file["name_lines"])
            self.made["Definition_Line"] = self.made.get("Definition_Line", []) + lines
            self.made["Definition_Group"] = self.made.get("Definition_Group", []) + [{" type": "Definition_Group", " says": "".join(line[" says"] + "\n" for line in lines), **above, "lines": lines, "name_lines": lines}]
    def line(self, at): return 1 + self.text.count("\n", 0, at)
    def leaf(self, start, end):
        leaf = Text(self.text[start:end]); leaf.start_line, leaf.end_line = self.line(start), self.line(max(start, end - 1)); return leaf
    # the one way the file reads
    def word(self, word, start, end, parts):
        if word.startswith('"'): return self.leaf(start, end)
        if parts and word in parts: return self.definition(*parts[word], start, end)
        return self.build(word, start, end)
    def places(self, words, start, end, parts):
        if not words: return [] if start == end else None
        for stop in self.reader.word(words[0], start, parts):
            rest = self.places(words[1:], stop, end, parts) if stop <= end else None
            if rest is not None: return [(words[0], start, stop)] + rest
    def repeated(self, word, start, end):
        if start == end: return []
        for stop in self.reader.word(word, start, None):
            rest = self.repeated(word, stop, end) if start < stop <= end else None
            if rest is not None: return [(start, stop)] + rest
    def definition(self, definition, limits, start, end):
        if definition.startswith("["):
            if "count" not in dict(limits): return self.leaf(start, end)
            word = split(definition[1:-1], ", ")[0]
            return [self.word(word, *place, None) for place in self.repeated(word, start, end)]
        for word in split(definition, " | "):
            if end in self.reader.word(word, start, None): return self.word(word, start, end, None)
    def build(self, name, start, end):
        a_type = self.types[name]; self.read.append((self.line(start), name, self.text[start:end]))
        if "line" in a_type:
            if " | " in a_type["line"] or re.fullmatch(r"[A-Z]\w*", a_type["line"]):
                value = self.definition(a_type["line"], [], start, end)
                if isinstance(value, Text) and '"' in a_type["line"]: self.made.setdefault(name, []).append(value)
                return value
            leaf = self.leaf(start, end); self.made.setdefault(name, []).append(leaf); return leaf
        parts = parts_of(a_type); words = split(next(item for item in a_type["items"] if item[0] == "text")[1][1:-1], ", ")
        value = {" type": name, " says": self.text[start:end], "start_line": self.line(start), "end_line": self.line(max(start, end - 1))}
        for word, place, stop in self.places(words, start, end, parts):
            if word in parts: value[word] = self.word(word, place, stop, parts)
        for head, (definition, limits) in parts.items():
            if head not in value: value[head] = self.worked_out(definition, limits, value, name)
        self.made.setdefault(name, []).append(value); return value
    # what a line says of a value: made is the value the line is in, each the item or value that a where: line looks at
    def part(self, value, name):
        if isinstance(value, Text) and name in ("start_line", "end_line"): return getattr(value, name)
        if isinstance(value, dict) and name in value: return value[name]
        raise LookupError(f"{value[' type'] if isinstance(value, dict) else value!r} has no {name}")
    def term(self, word, made, each, owner):
        kind, entries = term_parts(word)
        if kind == "value": return entries
        if kind not in ("one", "list"):
            found = self.term(word[:word.index("].") + 1], made, each, owner)
            if kind == "count": return len(found)
            if not found: raise NoItem(word)
            return found[0] if kind == "first" else found[-1] if kind == "last" else (min if kind == "min" else max)(found, key=numbered)
        if len(entries) > 1: return [one for names in entries for one in self.term(f"[{'.'.join(names)}]", made, each, owner)]
        names = entries[0]
        if names[0] in self.types and "line" in self.types[names[0]] and names[0] != owner: return term_parts(self.types[names[0]]["line"])[1]      # a constant
        value = each if names[0] == "each" else made if names[0] == owner else self.part(made, names[0])
        if kind == "one":
            for name in names[1:]: value = self.part(value, name)
            return value
        value = flat([value])
        for name in names[1:]: value = flat([self.part(one, name) for one in value])
        return value
    def worked_out(self, definition, limits, made, owner):
        calculation = re.fullmatch(r"([\w.]+) ([-+*]) ([\w.]+)", definition)
        if calculation: left, right = (numbered(self.term(calculation[side], made, None, owner)) for side in (1, 3)); return left + right if calculation[2] == "+" else left - right if calculation[2] == "-" else left * right
        facts = [fact for word, fact in limits if word == "where"]
        found = self.all_that_fit(definition[1:-1], facts, made, owner) if definition[1:-1] in self.types else self.term(definition, made, None, owner)
        return [each for each in found if all(self.holds(fact, made, each, owner) for fact in facts)] if facts else found
    def all_that_fit(self, name, facts, made, owner):
        """every value of a type, looked up by the first fact that says what a part of each is, where there is one"""
        for left, sign, right in map(fact_parts, facts):
            if sign == "is" and left.startswith("each.") and not right.startswith("["): return self.with_part(name, left[len("each."):]).get(self.says(self.term(right, made, None, owner)), [])
        return self.values(name)
    def with_part(self, definition, part):
        """the values of a type, or of one of several, by what one of their parts says"""
        if (definition, part) not in self.by_part:
            every = [value for word in split(definition, " | ") for value in self.values(word)]; self.by_part[definition, part] = values = {}
            for value in every: values.setdefault(self.says(self.part(value, part) if part else value), []).append(value)
        return self.by_part[definition, part]
    def in_type(self, value, name):
        """a text is in a type that reads all of it; any other value is in the type it was read as, and in a named type whose facts it has"""
        if isinstance(value, (int, Fraction)): value = as_written(value)
        if name.startswith('"'): return self.says(value) == self.says(unquote(name))
        if isinstance(value, str):
            if (value, name) not in self.texts: self.texts[value, name] = len(value) in Reader(self.types, str(value)).name(name, 0)
            return self.texts[value, name]
        a_type = self.types[name]
        if "items" in a_type: return value[" type"] == name
        return any(self.in_type(value, word) for word in split(a_type["line"], " | ") if word in self.types) and all(self.holds(fact, None, value, None) for head, fact in a_type["limits"] if head == "where")
    def says(self, value):
        """a number for each different thing that a value can say: its characters where it was read, or else its parts, name by name"""
        if not isinstance(value, dict): return self.sayings.setdefault(("list",) + tuple(map(self.says, value)) if isinstance(value, list) else str(value) if isinstance(value, str) else value, len(self.sayings))
        if id(value) not in self.said_by: self.said_by[id(value)] = value, self.sayings.setdefault(value[" says"] if " says" in value else ("made", value[" type"]) + tuple(self.says(part) for head, part in value.items() if head != " type"), len(self.sayings))
        return self.said_by[id(value)][1]
    def written(self, value): return "".join(map(self.written, value)) if isinstance(value, list) else self.part(value, " says") if isinstance(value, dict) else str(value)
    def piece(self, value):
        """a number for each piece of the text, wherever it stands, and for each value made from pieces"""
        if isinstance(value, (int, Fraction)): return self.pieces.setdefault(value, len(self.pieces))
        if isinstance(value, list): return self.pieces.setdefault(("list",) + tuple(map(self.piece, value)), len(self.pieces))
        if id(value) not in self.piece_of: self.piece_of[id(value)] = value, self.pieces.setdefault(("made", value[" type"]) + tuple(self.piece(part) for head, part in value.items() if head != " type") if isinstance(value, dict) and " says" not in value else ("read", id(value)), len(self.pieces))
        return self.piece_of[id(value)][1]
    def put_together(self, pieces, made, each, owner):
        """the text that square brackets after `is` say, one piece after another"""
        return "".join(self.written(self.term(piece if piece.startswith('"') else f"[{piece}]", made, each, owner)) for piece in split(pieces[1:-1], ", "))
    def holds(self, fact, made, each, owner):
        left, sign, right = fact_parts(fact); value = self.term(left, made, each, owner)
        if sign == "in":
            span = re.fullmatch(r"(\d+)\.\.(\d*)", right)
            if span: return int(span[1]) <= numbered(value) and (not span[2] or numbered(value) <= int(span[2]))
            return self.says(value) in map(self.says, self.term(right, made, each, owner)) if right.startswith("[") else any(self.in_type(value, word) for word in split(right, " | "))
        if sign == "is" and re.fullmatch(r"\[.*\]", right): return self.written(value) == self.put_together(right, made, each, owner)
        other = self.term(right, made, each, owner)
        if sign != "is": value, other = numbered(value), numbered(other)
        return self.says(value) == self.says(other) if sign == "is" else value < other if sign == "<" else value <= other if sign == "<=" else value > other if sign == ">" else value >= other
    # the rules
    def values(self, name):
        """every value of a type: those the file was read as, or one for each way to choose the parts of a type with no text:"""
        if name not in self.known:
            a_type = self.types[name]
            if "line" in a_type: self.known[name] = self.made.get(name, []) + [value for word in split(a_type["line"], " | ") if word in self.types for value in self.values(word) if self.in_type(value, name)]
            elif reads_text(self.types, name): self.known[name] = self.made.get(name, [])
            elif not any(name in split(definition, " | ") for _, definition, _ in a_type["items"]): self.known[name] = list(self.chosen(name, {" type": name}, 0))
            else: self.known[name] = []; self.further_up(name)
        return self.known[name]
    def further_up(self, name):
        """the values of a type with a part of its own type, which a `<` line puts further up. So what stands above that part is chosen first, and
        then the rest, from the top line down, each value finding those above it. This is done until nothing new appears, which is the second time"""
        items, found, seen = self.types[name]["items"], self.known[name], set(); own = next(at for at, (_, definition, _) in enumerate(items) if name in split(definition, " | "))
        number = next((fact.split(" < ")[1] for word, fact in items[own][2] if word == "where" and " < " in fact), "0")
        starts = sorted(self.chosen(name, {" type": name}, 0, own), key=lambda made: self.term(number, made, None, name)); many = None
        while many != len(found):
            many = len(found)
            for start in starts:
                for value in list(self.chosen(name, start, own)):
                    if self.piece(value) in seen: continue
                    seen.add(self.piece(value)); found.append(value)
                    for (definition, part), values in self.by_part.items():
                        if name in split(definition, " | "): values.setdefault(self.says(self.part(value, part) if part else value), []).append(value)
    def candidates(self, head, definition, facts, made, owner):
        """the values a part may have, looked up by its first `is` fact, or its first `in` a list, where it has one"""
        words = split(definition, " | ")
        for left, sign, right in map(fact_parts, facts):
            if sign == "in" and left == head and right.startswith("["): return [value for value in self.term(right, made, None, owner) if any(self.in_type(value, word) for word in words)]
            for this, other in ((left, right), (right, left)) if sign == "is" else ():
                name, _, part = this.partition(".")
                if name != head or other.partition(".")[0] == head: continue
                return self.with_part(definition, part).get(self.says(self.put_together(other, made, None, owner) if other.startswith("[") else self.term(other, made, None, owner)), [])
        return [value for word in words for value in self.values(word)]
    def chosen(self, name, made, at, end=None):
        """each way to choose a type's parts from one of them on, up to another where one is given"""
        items = self.types[name]["items"]
        if at == (len(items) if end is None else end): yield made; return
        head, definition, limits = items[at]; facts = [fact for word, fact in limits if word == "where"]; call = call_parts(definition)
        if head.endswith("*"):
            if any(self.in_type(made[head[:-1]], word) for word in split(definition, " | ")) and all(self.holds(fact, made, None, name) for fact in facts): yield from self.chosen(name, made, at + 1, end)
        elif call:
            given = {part: self.term(value, made, None, name) for part, value in call[1].items()}; called = self.types[call[0]]
            for case in split(called["line"], " | ") if "line" in called else [call[0]]:
                for value in list(self.chosen(case, {" type": case, **given}, 0)): yield from self.chosen(name, {**made, head: value}, at + 1, end)
        elif head == "where":
            if self.holds(definition, made, None, name): yield from self.chosen(name, made, at + 1, end)
        elif head == "claim": yield from self.chosen(name, made, at + 1, end)
        elif all(word in self.types for word in split(definition, " | ")):
            for value in list(self.candidates(head, definition, facts, made, name)):
                more = {**made, head: value}
                if all(self.holds(fact, more, None, name) for fact in facts): yield from self.chosen(name, more, at + 1, end)
        else:
            try: made = {**made, head: self.worked_out(definition, limits, made, name)}
            except NoItem: return
            yield from self.chosen(name, made, at + 1, end)
    def at(self, value):
        """the line a refusal names: that of the first part, in order, that has one (ENGINE.md 5.6)"""
        return value.start_line if isinstance(value, Text) else value["start_line"] if " says" in value else next(filter(None, (self.at(part) for part in value.values() if isinstance(part, (dict, Text)))), None)
    def refusals(self):
        """each line that a rule refuses, with the rule: its type, and its claim: or unique: line, or its own where: line where it has a text"""
        found = set()
        for name, a_type in self.types.items():
            lines = [(head, fact) for head, fact, _ in a_type.get("items", ()) if head == "claim" or head == "where" and reads_text(self.types, name)]
            uniques = [(head, field) for head, _, limits in a_type.get("items", ()) for word, field in limits if word == "unique"]
            for value in self.values(name) if lines or uniques else ():
                found |= {(self.at(value), (name, f"{head}: {fact}")) for head, fact in lines if not self.holds(fact, value, None, name)}
                for head, field in uniques:
                    names = [self.says(self.part(item, field)) for item in value[head]]
                    found |= {(self.at(item), (name, f"unique: {field}")) for place, item in enumerate(value[head]) if names[place] in names[:place]}
        return sorted(found)

def built_in_names(types):
    """the names that Built_In_Name holds, each with its definition, as texts on line 0"""
    def quoted(name): return [text for word in split(types[name]["line"], " | ") for text in ([unquote(word)] if word.startswith('"') else quoted(word))]
    pairs = [(Text(name), Text(types[name]["line"])) for name in quoted("Built_In_Name")]
    for text in itertools.chain(*pairs): text.start_line = text.end_line = 0
    return pairs

def read_by(types, name, found=None):
    """every type that a type's text leads to"""
    found = set() if found is None else found
    if name in found or name not in types: return found
    found.add(name); a_type = types[name]; parts = parts_of(a_type) if "items" in a_type else {}
    for definition in [a_type["line"]] if "line" in a_type else [definition for head, definition, _ in a_type["items"] if head == "text"]:
        for word in re.findall(r"[A-Za-z]\w*", re.sub(r'"(?:[^"\\]|\\.)*"', "", definition)):
            for one in re.findall(r"[A-Z]\w*", parts[word][0]) if word in parts else [word]: read_by(types, one, found)
    return found

def reads_text(types, name):
    """whether a type is read from a file, and not only made by a rule from the values of others"""
    if name not in types: return True
    a_type = types[name]
    if "items" in a_type: return any(head == "text" for head, _, _ in a_type["items"])
    return not all(word in types and not reads_text(types, word) for word in split(a_type["line"], " | "))

# ---------------------------------------------------------------- 4. claims

def line_numbers(text):
    """the line of each type, of each item in it and of each line under an item, by their places in what load gives"""
    numbers, name, item, under = {}, None, -1, -1
    for number, line in enumerate(text.split("\n"), 1):
        depth = (len(line) - len(line.lstrip())) // 2
        if not line.strip(): continue
        if depth == 0: name, item = split(line, ":")[0], -1; numbers[name] = number
        elif depth == 1: item, under = item + 1, -1; numbers[name, item] = number
        else: under += 1; numbers[name, item, under] = number
    return numbers

def renamed(words, names):
    """a fact or a call with other names for some parts, but not in a quoted text, after a dot or before a colon"""
    pieces = re.split(r'("(?:[^"\\]|\\.)*")', words)
    return "".join(piece if piece.startswith('"') else re.sub(r"(?<![\w.])([A-Za-z]\w*)(?![\w:])", lambda name: names.get(name[1], name[1]), piece) for piece in pieces)

@functools.lru_cache(None)
def range_ends(words):
    """the two ends of a range, the second None where it is open, or None for anything else"""
    found = re.fullmatch(rf"({NUMBER})\.\.({NUMBER})?", words); return found and (exactly(found[1]), exactly(found[2]) if found[2] else None)

@functools.lru_cache(None)
def call_parts(definition):
    """the type that a call names and what it gives, by name, or None for anything but a call"""
    found = re.fullmatch(r"(\w+)\((.*)\)", definition); return found and (found[1], dict(split(one, ": ") for one in split(found[2], ", ")))

@functools.lru_cache(None)
def calculation(definition): found = re.fullmatch(r"([\w.]+) ([-+*/%]) ([\w.]+)", definition); return found and found.groups()

def exactly(number):
    """a number as it is written, or a fraction, and a whole number where it is one"""
    number = Fraction(number); return number.numerator if number.denominator == 1 else number

def worked_out(left, sign, right): return exactly(left + right if sign == "+" else left - right if sign == "-" else left * right if sign == "*" else Fraction(left) / right if sign == "/" else left % abs(right))

OPPOSITES = {"<": ">=", ">": "<=", "<=": ">", ">=": "<", "divisible_by": "not_divisible_by", "not_divisible_by": "divisible_by"}

class Claims:
    """the claims of a file, checked as LANGUAGE.md 3.8 says: each step follows from the facts above it by one kind of step, a claim about every
    item of a loop has its two halves, and any other claim with no steps holds for every value. LANGUAGE.md 4.6 proves each kind of step"""
    def __init__(self, text):
        self.types, self.lines, self.refused, self.proved, self.tried, self.at_fault, self.called = load(text), line_numbers(text), [], set(), set(), set(), set()
        for name, a_type in self.types.items():
            if a_type.get("line") in self.types and Trial(self, name).keeps_nothing(): self.refuse(name, why="it keeps no value")
            for place, made in self.calls(name):
                if made in self.called or not self.records(made): continue
                self.called.add(made); wrong = Trial(self, made).not_one_value()
                if wrong: self.refuse(*place, why=wrong); self.at_fault.add(made)
            for at, (head, claim, steps) in enumerate(a_type.get("items", ())):
                if head == "claim" and self.rests_on(name) & self.at_fault: self.at_fault.add(name)
                elif head == "claim": self.check(name, at, claim, [step for _, step in steps])
    def calls(self, name):
        """each call that makes a value on a type's lines: its place, and the type that it names"""
        a_type = self.types[name]
        lines = [((name,), a_type["line"])] if "line" in a_type else [line for at, (_, definition, limits) in enumerate(a_type["items"])
                 for line in [((name, at), definition)] + [((name, at, under), words) for under, (word, words) in enumerate(limits) if word in ("first", "then")]]
        return [(place, call_parts(definition)[0]) for place, definition in lines if call_parts(definition)]
    def rests_on(self, name, found=None):
        """every type that a type's lines name, or that theirs do, but not the claims that its steps cite"""
        found = set() if found is None else found; found.add(name); a_type = self.types[name]
        lines = [a_type["line"]] + [fact for _, fact in a_type["limits"]] if "line" in a_type else [words for _, definition, limits in a_type["items"] for words in [definition] + [fact for _, fact in limits]]
        for word in re.findall(r"[A-Za-z]\w*", " ".join(lines)):
            if word in self.types and word not in found and not self.claim_of(word): self.rests_on(word, found)
        return found
    def refuse(self, *place, why): self.at_fault.add(place[0]); self.refused.append((self.lines[place if len(place) > 1 else place[0]], why))
    def check(self, name, at, claim, steps):
        """one claim. What rests on a refused type or claim is not refused again"""
        known = self.givens(name); loop = self.loop_of(name) if not steps else None
        if loop: return self.halves(name, at, claim, *loop)
        if not steps:
            try: broken = Trial(self, name).counterexample(claim)
            except CannotTry as reason: return self.refuse(name, at, why=f"it can be neither tried on every value nor shown by its halves: {reason}")
            except NotOneValue as call: return self.refuse(name, call.args[0], why=call.args[1])
            return self.refuse(name, at, why=f"it fails for {broken}") if broken else self.tried.add(name)
        for number, step in enumerate(steps):
            cited = call_parts(step)
            if cited and cited[0] in self.at_fault: return self.at_fault.add(name)
            step = self.what_it_gives(name, known, *cited) if cited else step if self.follows(name, known, step) else None
            if not step: return self.refuse(name, at, number, why="this step does not follow")
            known.append(step)
        if self.follows(name, known, claim): self.proved.add(name)
        else: self.refuse(name, at, why="it does not follow from its steps")

    # what a file says of a claim's parts
    def parts(self, name): return parts_of(self.types[name])
    def givens(self, name):
        """its where: facts and those of its parts, and for a part that is another by a second name, that it is"""
        parts = self.parts(name).items()
        return self.own_facts(name) + [fact for _, (definition, limits) in parts if not definition.startswith("[") for word, fact in limits if word == "where"] + [f"{part} is {definition}" for part, (definition, _) in parts if re.fullmatch(r"[a-z]\w*(\.\w+)?", definition)]
    def own_facts(self, name):
        """the facts on a type's own where: lines"""
        return [fact for head, fact, _ in self.types[name].get("items", ()) if head == "where"]
    def records(self, definition):
        """the types with parts that a type's name or a call leads to"""
        name = definition.split("(")[0]; a_type = self.types.get(name, {"line": ""})
        return {name} if "items" in a_type else set().union(*(self.records(word) for word in split(a_type["line"], " | ") if word in self.types))
    def defined(self, name, path):
        """what stands after the colon where the part that a path names is defined, the lines under it, and the type it is in"""
        owner, _, field = path.partition("."); parts = self.parts(name)
        if owner not in parts or not field: return parts.get(owner, ("", [])) + (name,)
        records = self.records(parts[owner][0])
        return self.parts(min(records)).get(field, ("", [])) + (min(records),) if len(records) == 1 else ("", [], name)
    def type_name(self, name, path): return self.defined(name, path)[0].split("(")[0]
    def fixed_ends(self, definition): return range_ends(self.types.get(definition, {}).get("line", ""))
    def number(self, word):
        """a number, or the number that a one-line name stands for"""
        while word in self.types and "line" in self.types[word]: word = self.types[word]["line"]
        return exactly(word) if re.fullmatch(NUMBER, word) else None

    # the kinds of step
    def meaning(self, name, left, right):
        """the facts that say the same as `left in right`, where right is a one-line name, or a list that keeps some items of another"""
        a_type = self.types.get(right, {}); line = a_type.get("line", " | "); listed = re.fullmatch(r"\[(?:(\w+)\.)?\w+\]", right)
        if len(split(line, " | ")) == 1 and not line.startswith("["): return [f"{left} in {line}"] + [renamed(fact, {"each": left}) for word, fact in a_type["limits"] if word == "where"]
        definition, limits, record = self.defined(name, right[1:-1]) if listed else ("", [], name); kept = re.fullmatch(r"\[([a-z]\w*)\]", definition)
        if not kept or "count" in dict(limits): return []
        owner = listed[1] + "." if listed[1] else ""
        return [f"{left} in [{owner}{kept[1]}]"] + [renamed(fact.replace(record + ".", owner), {"each": left}) for word, fact in limits if word == "where"]
    def said_of(self, value, record, fact):
        """a fact on a type's own where: line, said of one value of that type"""
        parts = self.parts(min(record)); return renamed(fact, {part: f"{value}.{part}" for part in parts})
    def met(self, name, known, fact):
        """whether a fact is known, or says only that a part is of its own type, or that it is one of several, with one of them known"""
        left, sign, right = fact_parts(fact); words = split(right, " | ")
        return fact in known or sign == "in" and (self.type_name(name, left) == right if len(words) == 1 else any(self.met(name, known, f"{left} in {word}") for word in words))
    def follows(self, name, known, goal):
        """whether a fact follows from the ones known by one of the kinds of step"""
        left, sign, right = fact_parts(goal); owner, _, field = left.partition("."); known_parts = list(map(fact_parts, known)); span = range_ends(right)
        line = self.types.get(right, {}).get("line", right); words = split(line, " | "); whole = self.meaning(name, left, right) if sign == "in" else []
        # a definition, from its parts to the whole, or from the whole to a part; and a call
        if whole and all(self.met(name, known, fact) for fact in whole): return True
        if sign == "in" and len(words) > 1 and any(self.met(name, known, f"{left} in {word}") for word in words): return True
        wholes = [(thing, group) for thing, is_in, group in known_parts if is_in == "in"] + [(path, self.type_name(name, path)) for path in {left, owner}]
        if any(goal in self.meaning(name, *one) for one in wholes): return True
        if any(goal == self.said_of(part, record, fact) for part, (definition, _) in self.parts(name).items() for record in [self.records(definition)] if len(record) == 1 for fact in self.own_facts(min(record))): return True
        call = call_parts(self.defined(name, owner)[0])
        if call and sign == "is" and call[1].get(field) == right: return True
        # fixed values: a number in a range, one of a choice, a range in a range
        same = [other for thing, is_same, other in known_parts if thing == left and is_same == "is"]; inside = lambda low, high: low is not None and span[0] <= low and (span[1] is None or high is not None and high <= span[1])
        if sign == "in" and any(other in words or span and inside(self.number(other), self.number(other)) for other in same): return True
        if span and any(inside(*range_ends(group)) for thing, is_in, group in known_parts if thing == left and is_in == "in" and range_ends(group)): return True
        # lists: the first and the last item, and the count of a list that something is in
        if sign == "in" and any(f"{left} is {right}.{place}" in known for place in ("first", "last")): return True
        if left.endswith("].count") and (sign, right) == ("in", "1..") and any(is_in == "in" and group == left[:-6] for _, is_in, group in known_parts): return True
        # numbers: the same value, a chain, the low end of a range, a remainder, taking away, a number less its own remainder, dividing
        if any(sign == "<=" and other == right or f"{other} {sign} {right}" in known for other in same): return True
        if sign == "<=" and any(thing == left and is_less == "<=" and f"{other} <= {right}" in known for thing, is_less, other in known_parts): return True
        at_least = lambda path, low: any(thing == path and is_more == ">=" and self.number(other) is not None and self.number(other) >= low for thing, is_more, other in known_parts)
        definition, limits, record = self.defined(name, left); ends = self.fixed_ends(definition); number = self.number(right); first, operation, second = calculation(definition) or ("", "", "")
        if sign == ">=" and (ends and number == ends[0] or operation == "%" and number == 0): return True
        if not operation or "in" in dict(limits): return False
        prefix = owner + "." if field else ""; taken, under = self.parts(record).get(second, ("", []))
        if sign == "<=" and right == prefix + first: return at_least(prefix + second, 0) if operation == "-" else operation == "/" and at_least(prefix + first, 0) and at_least(prefix + second, 1)
        return sign == ">=" and number == 0 and operation == "-" and (calculation(taken) or "")[:2] == (first, "%") and "in" not in dict(under) and at_least(prefix + first, 1)
    def what_it_gives(self, name, known, cited, inputs):
        """the fact that a step gives by citing a claim, or None where that claim is not proved, does not hold of what the call gives, or makes a
        part of its own with a call, since for some values there may be no such part, and then it says nothing of them"""
        if cited not in self.proved: return None
        parts = self.parts(cited); second_names = {part: definition for part, (definition, _) in parts.items() if re.fullmatch(r"[a-z]\w*(\.\w+)?", definition)}
        if set(parts) - set(inputs) - set(second_names) or not all(self.met(name, known, f"{value} in {parts[part][0]}") for part, value in inputs.items()): return None
        claim, *givens = [renamed(renamed(fact, second_names), inputs) for fact in [self.claim_of(cited)] + [fact for _, limits in parts.values() for word, fact in limits if word == "where"]]
        return claim if all(self.met(name, known, fact) for fact in givens) else None
    def claim_of(self, name): return next((claim for head, claim, _ in self.types[name].get("items", ()) if head == "claim"), None)

    # a claim about every item of a loop
    def loop_of(self, name):
        """the part that is any item of a loop, the part whose loop it is, and the loop's lines"""
        for part, (_, limits) in self.parts(name).items() if "items" in self.types[name] else ():
            for word, fact in limits:
                listed = re.fullmatch(rf"{part} in \[(\w+)\.(\w+)\]", fact) if word == "where" else None
                loop = dict(self.defined(name, f"{listed[1]}.{listed[2]}")[1]) if listed else {}
                if "first" in loop: return part, listed[1], loop
    def halves(self, name, at, claim, item, whole, loop):
        """shown by a claim about the first item, and one about the item after any other that has it"""
        parts = self.parts(name); own = {part: f"{whole}.{part}" for part in self.parts(min(self.records(parts[whole][0])))}; first = after = None
        for half in list(self.types)[:list(self.types).index(name)]:
            if self.claim_of(half) != claim: continue
            there, givens = self.parts(half), self.givens(half); others = set(there) - {item, whole}
            if there.get(whole, ("",))[0] != parts[whole][0] or item not in there or len(others) > 1: continue
            before = min(others, default=None); names = {**own, "previous": before}
            if not before and not givens and there[item][0] == renamed(loop["first"], own): first = half
            if before and there[before][0] == parts[item][0] and there[item][0] == renamed(loop["then"], names) and set(givens) <= {renamed(claim, {item: before}), *self.not_ended(loop, names)}: after = half
        if not first or not after or set(parts) != {item, whole}: self.refuse(name, at, why="no claim above shows it for the " + ("item after another" if first else "first item"))
        elif {first, after} & self.at_fault: self.at_fault.add(name)
        else: self.proved.add(name)
    def not_ended(self, loop, names):
        """what holds of an item that has another after it: the opposite of the until: fact. The opposite of `is` is less or more. One of the two is
        enough only where the other can not be, because the next item is made from that number and asks for one that is not less, or not more"""
        if "until" not in loop: return []
        left, sign, right = fact_parts(renamed(loop["until"], names)); made, inputs = call_parts(renamed(loop["then"], names)); number = self.number(right)
        if sign != "is": return [f"{left} {OPPOSITES[sign]} {right}"] if sign in OPPOSITES else []
        asked = [self.fixed_ends(self.parts(record)[part][0]) for record in self.records(made) for part, value in inputs.items() if value == left and number is not None]
        return [f"{left} > {right}" for ends in asked if ends and ends[0] >= number] + [f"{left} < {right}" for ends in asked if ends and ends[1] is not None and ends[1] <= number]

class CannotTry(Exception): """a part whose values are too many to try, or a form that the trying does not work out"""
class NotOneValue(Exception): """a call that finds no value, or more than one: its place in the claim, and what it found"""

class Numbers:
    """the numbers that a part may still be, evenly apart from the lowest to the highest, or with no highest"""
    def __init__(self, path, low, high, apart): self.path, self.low, self.high, self.apart = path, low, high, apart
    def many(self): return None if self.high is None else (self.high - self.low) // self.apart + 1

class Made:
    """a number made from one of those by multiplying and adding, so that it is known as soon as that one is"""
    def __init__(self, numbers, times=1, more=0): self.numbers, self.times, self.more = numbers, times, more

class Trial:
    """a claim worked out for every value of its parts. A part is chosen only when a fact asks for it. A number that is compared with a fixed one is
    only put below, at or above it, since all the numbers that no fact tells apart give the same answer. Two numbers that are not fixed yet can
    not be put together, so then one of them is tried number by number"""
    def __init__(self, claims, name): self.claims, self.types, self.name, self.trail = claims, claims.types, name, []
    def every(self, work):
        """what the work gives, again and again, each time with other choices, until every way through it has been taken"""
        self.trail = []
        while True:
            self.at, self.chosen, self.whole, self.records, self.conditions = 0, {}, {" type": self.name, " path": ""}, [], []; yield work()
            while self.trail and len(self.trail[-1]) == 1: self.trail.pop()
            if not self.trail: return
            self.trail[-1] = self.trail[-1][1:]
    def choose(self, options):
        if self.at == len(self.trail): self.trail.append(options)
        self.at += 1; return self.trail[self.at - 1][0]
    def counterexample(self, claim):
        """the first values for which the claim fails, though its where: facts hold, or None. A call that does not find one value comes first"""
        givens = self.claims.own_facts(self.name) + [fact for _, limits in self.claims.parts(self.name).values() for word, fact in limits if word == "where"]
        def fits(): return all(self.holds(fact, self.whole) for fact in givens) and self.all_fit(self.whole)
        def work():
            try: return not self.holds(claim, self.whole) and fits() and self.shown()
            except NotOneValue as call: failed = call.args
            try: return fits() and failed
            except NotOneValue: return failed
        found = [one for one in self.every(work) if one]; calls = [one for one in found if isinstance(one, tuple)]
        if calls: raise NotOneValue(*min(calls))
        return found[0] if found else None
    def keeps_nothing(self):
        """whether a case has no value at all, as far as that can be tried"""
        def work(): return self.is_one_of(self.any_of(self.name, self.name), self.name) and self.all_fit()
        try: return not any(self.every(work))
        except (CannotTry, NotOneValue): return False
    def shown(self): return ", ".join(f"{path} {value.low if isinstance(value, Numbers) else value}" for path, value in self.chosen.items()) or "every value"
    def all_fit(self, *records):
        """whether every value chosen is one of its type, by the type's own where: lines, and by the case or the part it was chosen for"""
        self.records.extend(records)
        return all(condition() for condition in self.conditions) and all(self.holds(fact, record) for record in self.records for fact in self.claims.own_facts(record[" type"]))
    def any_of(self, definition, path):
        """any value of a type, a range or a choice"""
        words, ends, a_type = split(definition, " | "), range_ends(definition), self.types.get(definition, {"line": "["})
        if ends and ends[1] is not None and ends[1] < ends[0]: raise CannotTry(f"{path} has no value")
        if ends: self.chosen[path] = Numbers(path, *ends, exactly(Fraction(1, 10 ** max(len(end.partition(".")[2]) for end in definition.split("..") if end)))); return Made(self.chosen[path])
        if all(word.startswith('"') or re.fullmatch(NUMBER, word) for word in words): word = self.choose(words); self.chosen[path] = unquote(word) if word.startswith('"') else exactly(word); return self.chosen[path]
        if "items" in a_type: self.records.append({" type": definition, " path": path}); return self.records[-1]
        bases = self.claims.records(definition)
        if a_type["line"].startswith("[") or len(bases) > 1: raise CannotTry(f"{path} can be too many texts, or of several types")
        value = self.any_of(*bases, path) if bases else self.any_of(a_type["line"], path); self.conditions.append(lambda: self.is_one_of(value, definition)); return value
    def part(self, record, name):
        if name in record: return record[name]
        definition, limits = self.claims.parts(record[" type"])[name]; path = f"{record[' path']}.{name}".lstrip("."); made = calculation(definition)
        if definition.startswith("[") or "in" in dict(limits): raise CannotTry(f"{path} is a list, or is rounded")
        if made: value = self.calculated(self.value(made[0], record), made[1], self.value(made[2], record))
        elif call_parts(definition): value = self.called(record, name, path, *call_parts(definition))
        elif re.fullmatch(rf'[a-z]\w*(\.\w+)?|{NUMBER}|"(?:[^"\\]|\\.)*"', definition): value = self.value(definition, record)
        else: value = self.any_of(definition, path)
        record[name] = value; return value
    def still_open(self, base):
        """the parts of a type with no text: that nothing gives, so that the facts have to leave just one value for them"""
        if any(head == "text" for head, _, _ in self.types[base]["items"]): return []
        return [head for head, definition, _ in self.types[base]["items"] if not head.endswith("*") and head not in ("where", "claim") and re.match(r'[A-Z"\d]', definition) and not call_parts(definition) and not calculation(definition)]
    def that_fit(self, value, made):
        """each way to choose the parts of a value that are still open, so that it is one of the type that a call names"""
        inner = Trial(self.claims, self.name); still_open = self.still_open(value[" type"])
        def work(): one = dict(value); return inner.is_one_of(one, made) and inner.all_fit(one) and {part: inner.fixed(inner.part(one, part)) for part in still_open}
        return [dict(one) for one in {tuple(one.items()) for one in inner.every(work) if one}]
    def not_one_value(self):
        """for a type that a call names, the first values of its stars for which it has no value, or more than one, or why that can not be tried. A
        call to one type with nothing left open always finds one: the type's own where: lines then only refuse a text"""
        made = self.name; bases = sorted(self.claims.records(made)); stars = [{head[:-1]: definition for head, definition, _ in self.types[base]["items"] if head.endswith("*")} for base in bases]
        if any(head == "text" for base in bases for head, _, _ in self.types[base]["items"]) or made == bases[0] and not self.still_open(made): return None
        def work():
            given, many = {}, 0
            for base in bases:
                one = {" type": base, " path": "", **given}
                if self.still_open(base): one.update({part: self.fixed(self.part(one, part)) for part in stars[0]}); many += len(self.that_fit(one, made))
                elif all(self.holds(fact, one) for fact in self.claims.own_facts(base)): many += self.is_one_of(one, made)
                elif len(bases) == 1: return None
                given.update({part: one[part] for part in stars[0] if part in one})
            return self.all_fit() and many != 1 and (many, self.shown())
        try:
            if any(one != stars[0] for one in stars): raise CannotTry("its types ask for different things")
            found = next((one for one in self.every(work) if one), None)
        except CannotTry as reason: return f"a call to {made} can not be tried on every value of its stars: {reason}"
        return found and f"a call to {made} finds {found[0]} values for {found[1]}"
    def called(self, record, name, path, made, inputs):
        """the value that a call makes. One of a type with no text: has to be the only one that fits what the call gives"""
        values = {part: self.value(word, record) for part, word in inputs.items()}
        for base in sorted(self.claims.records(made)):
            parts = self.claims.parts(base); value = {" type": base, " path": path, **values}
            if len(self.claims.records(made)) == 1 or all(self.holds(fact, value) for fact in self.claims.own_facts(base)): break
        for part in inputs: self.conditions.append(lambda part=part: isinstance(value[part], dict) or self.is_one_of(value[part], parts[part][0]))
        if not self.still_open(base): self.records.append(value); self.conditions.append(lambda: self.is_one_of(value, made)); return value
        value.update({part: self.fixed(value[part]) for part in inputs}); found = self.that_fit(value, made)
        if len(found) != 1: raise NotOneValue(next(at for at, item in enumerate(self.types[record[" type"]]["items"]) if item[0].rstrip("*") == name), f"the call finds {len(found)} values for " + ", ".join(f"{part} {value[part]}" for part in inputs))
        value.update(found[0]); return value
    def value(self, word, record, each=None):
        if re.fullmatch(NUMBER, word): return exactly(word)
        if word.startswith('"'): return unquote(word)
        if word.startswith("["): raise CannotTry(f"it asks about the list {word}")
        first, _, second = word.partition("."); line = self.types.get(first, {}).get("line")
        value = each if first == "each" else record if record and first == record[" type"] else self.part(record, first) if line is None else self.value(line, None) if not calculation(line) else self.calculated(self.value(calculation(line)[0], None), calculation(line)[1], self.value(calculation(line)[2], None))
        return self.part(value, second) if second else value
    # numbers that are not fixed yet
    def fixed(self, value):
        """one number, each in turn, where several are still open"""
        if not isinstance(value, Made): return value
        numbers = value.numbers; many = numbers.many()
        if many is None or many > 100000: raise CannotTry(f"{numbers.path} has too many values to try one by one")
        if many > 1: numbers.low = numbers.high = numbers.low + numbers.apart * self.choose(range(many))
        return exactly(numbers.low * value.times + value.more)
    def calculated(self, left, sign, right):
        if isinstance(left, Made) and isinstance(right, Made):
            if (left.numbers.many() or 100001) < (right.numbers.many() or 100001): left = self.fixed(left)
            else: right = self.fixed(right)
        if sign in "/%" and (isinstance(right, Made) or right == 0): right = self.fixed(right)
        if sign in "/%" and right == 0: raise CannotTry("it divides by 0")
        if isinstance(left, Made) and sign == "%":
            ends = [end * left.times + left.more for end in (left.numbers.low, left.numbers.high) if end is not None]
            if len(ends) == 1: raise CannotTry(f"{left.numbers.path} has too many values to try one by one")
            turns = range(int(min(ends) // abs(right)), int(max(ends) // abs(right)) + 1); turn = self.choose(turns) if len(turns) > 1 else turns[0]; start = turn * abs(right)
            if self.order(left, start) < 0 or self.order(left, start + abs(right)) >= 0: return self.fixed(left) % abs(right)
            return Made(left.numbers, left.times, left.more - start)
        if isinstance(right, Made) and sign in "+-*": left, right, turned = right, left, sign == "-"
        else: turned = False
        if not isinstance(left, Made): return worked_out(left, sign, right)
        times = -1 if turned else 1
        if sign in "+-": return Made(left.numbers, left.times * times, left.more * times + (-right if sign == "-" and not turned else right))
        times = right if sign == "*" else Fraction(1) / right
        return Made(left.numbers, left.times * times, left.more * times) if times else 0
    def order(self, left, right):
        """-1, 0 or 1, as left is less than right, the same, or more"""
        if isinstance(right, Made) and not isinstance(left, Made): return -self.order(right, left)
        right = self.fixed(right)
        if not isinstance(left, Made): return (left > right) - (left < right)
        numbers = left.numbers; at = Fraction(right - left.more) / left.times; turned = 1 if left.times > 0 else -1; there = (at - numbers.low) % numbers.apart == 0
        sides = [-1] * (numbers.low < at) + [0] * (there and numbers.low <= at and (numbers.high is None or at <= numbers.high)) + [1] * (numbers.high is None or numbers.high > at)
        side = self.choose(sides) if len(sides) > 1 else sides[0]; steps = (at - numbers.low) // numbers.apart
        if side == 0: numbers.low = numbers.high = exactly(at)
        if side == -1 and (numbers.high is None or numbers.high >= at): numbers.high = numbers.low + numbers.apart * (steps - there)
        if side == 1 and numbers.low <= at: numbers.low += numbers.apart * (steps + 1)
        return side * turned
    # facts
    def is_one_of(self, value, word):
        words, ends, a_type = split(word, " | "), range_ends(word), self.types.get(word)
        if len(words) > 1: return any(self.is_one_of(value, one) for one in words)
        if ends: return self.order(value, ends[0]) >= 0 and (ends[1] is None or self.order(value, ends[1]) <= 0)
        if not a_type: return self.same(value, self.value(word, None))
        if "items" in a_type: return isinstance(value, dict) and value[" type"] == word
        if a_type["line"].startswith("["):
            if not isinstance(value, str): raise CannotTry("it asks for the text of a value")
            return len(value) in Reader(self.types, value).name(word, 0)
        return self.is_one_of(value, a_type["line"]) and all(self.holds(fact, None, value) for head, fact in a_type["limits"] if head == "where")
    def same(self, left, right):
        if left is right or isinstance(left, str) or isinstance(right, str): return left == right
        if isinstance(left, dict) or isinstance(right, dict): raise CannotTry("it compares two values that have parts")
        return self.order(left, right) == 0
    def holds(self, fact, record, each=None):
        left, sign, right = fact_parts(fact); value = self.value(left, record, each)
        if sign == "in": return self.is_one_of(value, right)
        other = self.value(right, record, each)
        if sign == "is": return self.same(value, other)
        if "divisible" in sign: return (self.fixed(value) % self.fixed(other) == 0) == (sign == "divisible_by")
        order = self.order(value, other); return order < 0 if sign == "<" else order <= 0 if sign == "<=" else order > 0 if sign == ">" else order >= 0

# ---------------------------------------------------------------- 5. rows

# the row of LANGUAGE.md 4.3, by how it starts, for each type of language_new.etale that is a form
ROWS = {"Definition_Line": "a one-line name", "Name_Line": "a type's parts", "Star": "a type's parts", "Number": "a one-line name", "Range": "a range", "Choice": "a choice", "Quoted_Text": "followed by",
        "List_With_Operation": "`.count`", "Calculation": "a calculation", "Call": "a call", "Count_Limit": "a list with", "Length_Limit": "`text_length:`", "Compared_Limit": "`compared_by:", "Unique_Limit": "`unique:",
        "Order_Limit": "`ordered_by:", "In_Limit": "`in: ", "First_Limit": "a loop", "Then_Limit": "a loop", "Until_Limit": "`until:`", "Claim_Step": "`claim:`", "Claimed_Fact": "`claim:`", "Text_Line": "`text:`"}
BY_THE_LINE = {"Where_Limit", "Path", "Field", "Bracketed_List", "In_Fact", "Plain_Fact"}      # rows_used gives each of these one of several rows
# types that only hold other types, so the forms are inside them
HOLDERS = set("Written_Name Owner_Name Named_Value Decimal_Number Unsigned_Number Negative_Number Closed_Range Open_Range Bracket_Entry Further_Bracket_Entry Value Part_Definition Choice_Item Further_Choice Fact_Sign Group Fact "
    "Input Further_Input Definition How_Many Further_Field Definition_Limit List_Limit Loop_Limit Step_Entry Under_Item Item_Body Indent Definition_Limit_Line Item_Line Under_Item_Line Ended_Under_Item_Line Item "
    "Type Ended_Definition_Limit_Line Limited_Definition Ended_Definition_Line Definition_Group Block Later_Block Etale_File "
    "Number_Digits Text_Characters Calculation_Sign".split())

def table(language):
    """the first and last cells of each row of LANGUAGE.md 4.3's first table"""
    lines = language.split("\n"); at = lines.index("| Form | What it is short for | Geometric |") + 2; rows = []
    while lines[at].startswith("|"): cells = re.split(r"(?<!\\)\|", lines[at])[1:-1]; rows.append((cells[0].strip(), cells[-1].strip())); at += 1
    return rows

def rows_used(types, text, read):
    """line -> the rows its forms have; a form with no row is None"""
    lines, used = text.split("\n"), {}
    for line, name, words in read:
        above = next((lines[at] for at in range(line - 1, -1, -1) if len(lines[at]) - len(lines[at].lstrip()) == 2), "") if lines[line - 1].startswith("    ") else ""
        if name == "Where_Limit": row = "a filter" if ": [" in above else "a type's own" if above or next(words for words in reversed(lines[:line]) if words[:1].isalpha()).endswith(":") else "a named type"
        elif name == "Path": row = "the number of the line" if words.endswith((".start_line", ".end_line")) else "a path"
        elif name == "Field" and re.search(rf"(?<![\w.]){next(lines[at][:-1] for at in range(line - 1, -1, -1) if lines[at][:1].isalpha())}(?!\w)", words): row = "an earlier item by its number"
        elif name == "Field" and re.fullmatch(r"\w+: \[[A-Z]\w*\]", words) and not "".join(lines[line:line + 1]).startswith("    count:"): row = "everything that fits a type"
        elif name == "Field": row = "a type's parts" if re.fullmatch(r"\w+\*?: ([A-Z]\w*|\[[A-Z]\w*\])", words) else "a one-line name"
        elif name in ("Plain_Fact", "Bracketed_List") and re.search(r" is \[[^]]*\]$", lines[line - 1]): row = "square brackets after `is`"
        elif name == "Bracketed_List": row = "a list used" if re.match(r"\[[a-z]", words) and not re.match(r"\s*text\w*:", lines[line - 1]) else "followed by"
        elif name == "In_Fact": row = "`in` a list" if split(words, " in ")[1].startswith("[") else "`in` a choice"
        elif name == "Plain_Fact": row = "a count of 0" if words.endswith(".count is 0") else "`is`" if len(split(words, " is ")) == 2 else "`not_divisible_by`" if " not_divisible_by " in words else "a calculation"
        elif name in HOLDERS or list(types).index(name) < list(types).index("Written_Name"): continue
        else: row = ROWS.get(name)
        used.setdefault(line, set()).add(row or f"no row for {name}")
    return used

# ---------------------------------------------------------------- 6. numbers and order

class Fitting:
    """every value of a type that fits what is given, worked out from the type's own lines, as the types for numbers and for order in
    language_new.etale are. A part is the text that a fact settles, or a piece of a text that a fact cuts, or else any text of its type that is no longer than `longest`.
    A list has at most `most` items. What is settled is chosen first, and what has to be guessed last"""
    def __init__(self, types, longest, most): self.types, self.longest, self.most, self.found, self.fitting = types, longest, most, {}, {}
    def is_text(self, word):
        """whether a quoted text or a type has only texts, and no parts"""
        line = '"' if word.startswith('"') else self.types[word].get("line", ""); return line[:1] in ("[", '"') if " | " not in line else all(map(self.is_text, split(line, " | ")))
    def texts(self, word):
        """every text of a type that has only texts, up to the longest"""
        if word.startswith('"'): return [unquote(word)]
        line, limits = self.types[word]["line"], dict(self.types[word]["limits"]); join = lambda found, word: [start + end for start in found for end in self.texts(word) if len(start + end) <= self.longest]
        if not line.startswith("["): return [text for one in split(line, " | ") for text in self.texts(one)]
        words, found, every, count = split(line[1:-1], ", "), [""], [], 0
        if "count" not in limits: return functools.reduce(join, words, found)
        low, high = bounds(limits["count"])
        while found: every += found if count >= low else []; found = join(found, words[0]) if count != high else []; count += 1
        return every
    def only_text(self, word):
        """the text of a quoted text, or of a type that has just one, or None"""
        a_type = {"line": word, "limits": []} if word.startswith('"') else self.types.get(word, {}); line = a_type.get("line", "")
        if line[:1] not in ("[", '"') or len(split(line, " | ")) > 1 or a_type["limits"]: return None
        texts = [unquote(line)] if line.startswith('"') else [self.only_text(one) for one in split(line[1:-1], ", ")]; return None if None in texts else "".join(texts)
    def reads(self, words, texts):
        """those of some texts that one of some types can read"""
        for word, text in itertools.product(words, texts):
            if (word, text) not in self.fitting: self.fitting[word, text] = len(text) in Reader(self.types, text).name(word, 0)
        return [text for text in texts if any(self.fitting[word, text] for word in words)]
    # what the words of a fact stand for, and what the facts say of a part
    def part(self, word, made):
        """a list of what a word stands for: a quoted text, a part, what each item of a list has, or a list's count or its last item"""
        listed = re.fullmatch(r"\[(.*)\]\.(count|last)", word)
        if listed: found = self.part(listed[1], made); return [str(len(found))] if listed[2] == "count" else found[-1:]
        if word.startswith('"'): return [unquote(word)]
        first, *names = word.split("."); values = flat([made[first]]) if first in made else self.texts(first)
        for name in names: values = flat([value[name] for value in values])
        return values
    def known(self, words, made): return all(word.startswith('"') or word in self.types or re.match(r"\[?(\w+)", word)[1] in made for word in words)
    def joined(self, words, made): return "".join(text for word in words for text in self.part(word, made))
    def settled(self, word, facts, made):
        """the text that a fact settles, where all else in the fact is known; None where no text can be right, and False where no fact settles it"""
        for left, pieces in facts:
            if left == word and self.known(pieces, made): return self.joined(pieces, made)
            at = pieces.index(word) if pieces.count(word) == 1 else None
            if at is not None and self.known([left] + pieces[:at] + pieces[at + 1:], made):
                whole, before, after = self.joined([left], made), self.joined(pieces[:at], made), self.joined(pieces[at + 1:], made)
                return whole[len(before):len(whole) - len(after)] if whole.startswith(before) and whole[len(before):].endswith(after) else None
        return False
    def fits(self, facts, made, unfinished=" "):
        """whether each known text starts with the pieces found so far, and is all of them once they are all found"""
        for left, pieces in facts:
            if not self.known([left], made) or left.startswith("[" + unfinished): continue
            whole, start, at = self.joined([left], made), "", 0
            while at < len(pieces) and self.known([pieces[at]], made) and not pieces[at].startswith("[" + unfinished):
                start += self.joined([pieces[at]], made); at += 1
                if pieces[at - 1].split(".")[0] == unfinished: at = len(pieces) + 1
            if start != whole if at == len(pieces) else not whole.startswith(start): return False
        return True
    # the values of a type
    def values(self, name, **given):
        key = name, tuple(sorted(given.items())); a_type = self.types[name]
        if key not in self.found and "line" in a_type: self.found[key] = self.texts(name) if self.is_text(name) else [value for word in split(a_type["line"], " | ") for value in self.values(word, **given)]
        if key not in self.found:
            facts = [(left, split(right[1:-1], ", ") if right.endswith("]") else [right]) for _, _, limits in a_type["items"] for word, fact in limits if word == "where" for left, _, right in [fact_parts(fact)]]
            self.found[key] = list(self.chosen([(head.rstrip("*"), definition, dict(limits)) for head, definition, limits in a_type["items"]], facts, given))
        return self.found[key]
    def chosen(self, items, facts, made):
        if not items: yield made; return
        ranked = [self.ways(*item, facts, made) for item in items]; at = min(range(len(items)), key=lambda at: ranked[at][0]); head = items[at][0]
        for value in ranked[at][1]():
            if self.fits(facts, {**made, head: value}): yield from self.chosen(items[:at] + items[at + 1:], facts, {**made, head: value})
    def ways(self, head, definition, limits, facts, made):
        """how much of a guess it is to choose a part now, from 0 for none to 9 for not yet, and what gives its values"""
        call, words = call_parts(definition), split(definition, " | "); inputs = lambda call, made: {part: self.joined([word], made) for part, word in call[1].items()}
        cuts = [(left, pieces[:at], pieces[at + 1:]) for left, pieces in facts for at, piece in enumerate(pieces) if piece.split(".")[0] == head and self.known([left], made)]; follows = any(self.known(before, made) for _, before, _ in cuts)
        if "count" in limits: return 9 if "first" in limits and not self.known(call_parts(limits["first"])[1].values(), made) else 3 if follows else 6, lambda: self.lists(head, definition[1:-1], limits, facts, made)
        if call: return 1 if self.known(call[1].values(), made) else 9, lambda: self.values(call[0], **inputs(call, made))
        if not all(word in self.types for word in words): return 0 if self.known([definition], made) else 9, lambda: [text for text in self.part(definition, made) if made.get(head, text) == text]
        if head in made: return 0, lambda: self.reads(words, [made[head]]) if isinstance(made[head], str) and all(map(self.is_text, words)) else [made[head]]
        if len(words) == 1 and self.only_text(words[0]) is not None: return 0, lambda: [self.only_text(words[0])]
        if not all(map(self.is_text, words)):
            settled = lambda name: {part: text for part in self.names(name) for text in [self.settled(f"{head}.{part}", facts, made)] if text is not False}
            others = [word for left, pieces in facts if any(word.startswith(head + ".") for word in [left] + pieces) for word in [left] + pieces if not word.startswith(head + ".")]
            return 1 if others and self.known(others, made) else 7, lambda: [value for name in words for given in [settled(name)] if None not in given.values() for value in self.values(name, **given)]
        text = self.settled(head, facts, made)
        if text is not False: return 0, lambda: self.reads(words, [] if text is None else [text])
        if cuts:
            left, before, after = max(cuts, key=lambda cut: self.known(cut[1], made) + self.known(cut[2], made)); whole = self.joined([left], made); every = range(len(whole) + 1)
            starts = [len(self.joined(before, made))] if self.known(before, made) else every; ends = [len(whole) - len(self.joined(after, made))] if self.known(after, made) else every
            return 2 if follows else 4 if ends is every else 3, lambda: self.reads(words, sorted({whole[start:end] for start in starts for end in ends if start <= end}))
        return 5 if words == ["Digit"] else 8, lambda: [text for name in words for text in self.texts(name)]
    def names(self, name): a_type = self.types[name]; return parts_of(a_type) if "items" in a_type else {part: 0 for word in split(a_type["line"], " | ") for part in self.names(word)}
    def lists(self, head, item, limits, facts, made):
        low, high = bounds(limits["count"]); found, count = [[]], 0
        while found and count <= (self.most if high is None else high):
            if count >= low: yield from found
            longer = []
            for one in found:
                line = limits.get("then" if one else "first"); scope = {**made, "previous": one[-1]} if one else made; name, inputs = call_parts(line) if line else (item, {})
                longer += [one + [value] for value in self.values(name, **{part: self.joined([word], scope) for part, word in inputs.items()}) if self.fits(facts, {**made, head: one + [value]}, head)]
            found = longer; count += 1

def numbers_tried():
    """for each type for numbers, what it is given and what plain arithmetic then gives, on small numbers. None is for what has no answer"""
    counted = lambda text: {"counted": str(int(text.replace(".", "")))}; pairs = lambda left, right: [(a, b) for a in left for b in right]
    return [("One_More", [({"number": str(a)}, {"next": str(a + 1)}) for a in (*range(-30, 131), -1000, -999, 999, 1999)]),
            ("Counting", [({"low": str(a), "high": str(b)}, {"high": str(b)} if a <= b else None) for a, b in pairs(range(-3, 4), range(-3, 4))]),
            ("Addition", [({"left": str(a), "right": str(b)}, {"total": str(a + b)}) for a, b in pairs(range(-12, 12), range(7))]),
            ("Multiplication", [({"left": str(a), "right": str(b)}, {"total": str(a * b)}) for a, b in pairs(range(6), range(6))]),
            ("Division", [({"number": str(a), "divided_by": str(b)}, {"result": str(a // b), "left_over": str(a % b)} if b else None) for a, b in pairs(range(10), range(6))]),
            ("Number_With_Zeros", [({"number": text}, counted(text)) for text in ("0", "00", "007", "30", "0100")]),
            ("Number_With_A_Point", [({"number": text}, counted(text)) for text in ("0.0", "0.5", "1.50", "19.99")]),
            ("Number_With_A_Minus", [({"number": text}, counted(text)) for text in ("-1", "-007", "-0.50")] + [({"number": "-0"}, None)])]

def alphabetical(text):
    """what decides a text's place: its text in capitals and then itself, each by the codes of its characters"""
    return text.upper(), text

def order_tried():
    """for any two of some texts, whether the first is the earlier one"""
    texts = ["OSLO", "Oslo", "oslo", "Oslo S", "Osaka", "a", "B", "_", "Track 5", "track_5", "\t"]
    return [("Alphabetical", [({"earlier": one, "later": other}, {} if alphabetical(one) < alphabetical(other) else None) for one in texts for other in texts])]

def types_wrong(types, tried, enough):
    """what the types for numbers or for order give where plain Python gives something else, until there is enough. It finds a line that was changed
    by mistake, and proves nothing: the proofs are in LANGUAGE.md 4.7 and 4.8"""
    fitting = Fitting(types, 1, 12); wrong = [] if fitting.only_text("Characters_In_Order") == "".join(sorted(map(chr, range(128)), key=alphabetical)) else ["Characters_In_Order: some character is not in its place"]
    for name, given, right in ((name, given, right) for name, asked in tried for given, right in asked):
        found = [{part: value[part] for part in (given if right is None else right)} for value in fitting.values(name, **given)]
        if found != [right] * (right is not None): wrong.append(f"{name}, " + ", ".join(f"{part} {text}" for part, text in given.items()) + f": {found[:2]}")
        if len(wrong) == enough: break
    return wrong

# ---------------------------------------------------------------- the mistakes listed at the end of tests/README.md
# When an example or language_new.etale changes, the lines below may shift, here and in tests/README.md.

def swap(old, new):
    def change(text): assert text.count(old) == 1, (text.count(old), old); return text.replace(old, new)
    return change
def move_below(start, after):
    """move the block that starts with some text below another block"""
    def change(text):
        blocks = text.rstrip("\n").split("\n\n"); block = blocks.pop(next(at for at, one in enumerate(blocks) if one.startswith(start)))
        blocks.insert(1 + next(at for at, one in enumerate(blocks) if one.startswith(after)), block); return "\n\n".join(blocks) + "\n"
    return change

# each rule of language_new.etale, as its type and its line, and the mistakes that break it: an example, the line refused, and the change
USED_BELOW, PART_THERE = ("Every_Use_Defined", "claim: [name_use.given_above].count in 1.."), ("Every_Path_Leads_To_A_Part", "claim: path_followed in Leads_To_A_Part")
PART_TWICE, BLOCK_TWICE, INPUT_TWICE = ("Type", "unique: name"), ("Etale_File", "unique: name"), ("Call", "unique: field")
OTHER_TYPE, OWN_PART = ("Every_Type_Before_A_Dot_Is_Around_It", "claim: block.end_line >= path_use.line_number"), ("No_Bare_Part_In_A_Filter", "claim: [item.lists].count is 0")
NO_CLAIM, NOT_ASKED = ("Cited_By_A_Call", "claim: [claims].count in 1.."), ("Every_Input_Is_Asked_For", "claim: [asked].count in 1..")
LEFT_OUT = ("Every_Part_Asked_For_Is_Given", "claim: [asking_call.asked].count is [call.inputs].count")
WORD, OWN_ALONE = ("Every_Word_In_Its_Place", "claim: line_of_a_word in Each_In_A_Filter | Previous_In_A_Loop"), ("Every_Own_Name_Is_A_Parts_Type", "claim: line in Part_Line")
OWN_PATH, OWN_EARLY = ("Every_Own_Path_Is_In_A_Filter", "claim: line in Filter_Line"), ("Every_Own_Path_Names_A_Part_Above", "claim: item.end_line < path_use.line_number")
OWN_LOOP, OWN_TYPE = ("No_Loop_Uses_Its_Own_List", "claim: [own_list].count is 0"), ("Every_Own_Part_Is_Found_Further_Up", "claim: own_part in Found_Further_Up")
LOOP, NO_SOURCE = ("Every_Loop_Is_Whole", "claim: limits in Limits_That_Fit"), ("Every_Part_Has_A_Source", "claim: part_source in Read_Part | Worked_Out_Part | Used_List_Part | Loop_Part")
READ_TWICE, STAR_NOT_GIVEN = ("Every_Part_Is_Read_Once", "claim: [part_source.read_here].count <= 1"), ("No_Star_Without_A_Loop", "claim: [types.starred].count is 0")
STAR_IN_A_TEXT, NO_TEXT = ("No_Star_In_A_Text", "claim: [types.starred].count is 0"), ("Every_Entry_Has_A_Text", "claim: [types_with_no_text].count is 0")
CALL_NOT_READ, NAMED_NOT_READ = (("No_Called_Part_Has_A_Text", "claim: [called_types.texts].count is 0"), ("No_Called_Name_Has_A_Text", "claim: [called_types.texts].count is 0"))
LOOP_NOT_READ, OTHER_ITEMS = ("No_Ending_Loop_Has_A_Text", "claim: [types.texts].count is 0"), ("Every_Loop_Makes_Its_Items", "claim: call.type is list.entry")
A_TYPE, STAR_ON_A_VALUE = ("No_Type_For_A_Value", "claim: value_asked_for in All_That_Fit"), ("Starred_Part", "claim: part in Named_Part")
NO_PLACE, NO_LIMIT_PLACE = ("Every_Line_Has_Its_Place", "claim: under in Of_A_List | Of_A_Used_List | Of_A_Part | Of_A_Calculation | Of_A_Text | Of_A_Claim"), ("Every_Limit_Has_Its_Place", "claim: under in Of_A_Text_Type | Of_A_Range | Of_A_Case")
COUNTED, PATH_IN_TEXT = ("Every_Counted_List_Is_Of_A_Type", "claim: list in List_Of_A_Type"), ("Every_Entry_Of_A_Text", "claim: entry in Written_Name | Quoted_Text")
OWN_CLAIM_TYPE, RESERVED = ("Every_Claim_Has_Its_Own_Type", "claim: own_type in Claim_Type"), ("Part_Name", "where: [taken].count is 0")
NOTHING_HELD, A_NUMBER = ("Every_Value_Holds_Something", "claim: [value_used.held].count in 1.."), ("Every_Number_Asked_For_Is_One", "claim: held in Number_Held")
AN_ORDER, WRAPS = ("Every_Comparison_Has_An_Order", "claim: compared in Numbers_Compared | Texts_Compared"), ("No_Two_Wrapping_Values_Compared", "claim: wrapping_compared in Nothing_Wraps | One_Is_Fixed")
EMPTY_RANGE, NO_WRAP = ("Every_Range_Holds_A_Number", "claim: range.low <= range.high"), ("Every_Remainder_Can_Wrap", "claim: [never_wraps].count is 0")
A_LIST, FOUR_STARS = ("No_List_For_One_Value", "claim: [lists].count is 0"), ("No_More_Than_Three_Stars", "claim: [own_type.starred].count <= 3")
NO_TEXT_IN_BRACKETS = "Every_Piece_Has_A_Text", "claim: [types_with_no_text].count is 0"
NO_ITEM, DIVIDED_BY_0 = ("Every_List_Asked_For_An_Item_Has_One", "claim: [filled].count in 1.."), ("Every_Divisor_Is_Above_0", "claim: [divisor.least, divisor.above_0].count in 1..")
NO_END, NOT_ITS_STAR = ("Every_Quotient_Has_An_End", "claim: [exact, rounded].count in 1.."), ("Every_Star_Is_Given_What_It_Asks_For", "claim: [reasons].count in 1..")
LEG_FIRST, LEG_THEN = "    first: Leg(from: start, network: network)\n", "    then: Leg(from: previous.to, network: network)\n"
SIZE_OF_A_TEXT = swap("  where: [too_late_stops]", '  large_places: [stops.station]\n    where: each in "Oslo" | "Bergen"\n  where: [large_places.size].count is 0\n  where: [too_late_stops]')
RULE_MISTAKES = [
    (USED_BELOW, "xor", 28, swap("  ab: Xor(left: a, right: b)\n  ab_c: Xor(left: ab.out, right: c)\n", "  ab_c: Xor(left: ab.out, right: c)\n  ab: Xor(left: a, right: b)\n")),
    (USED_BELOW, "xor", 28, swap("ab: Xor(left: a, right: b)", "ab: Xor(left: a, right: left)")),
    (USED_BELOW, "xor", (25, 28, 31), swap("  a: Bit\n", "  a: Bits\n")),
    (USED_BELOW, "bank_account", 7, swap("balance_after: balance_before + amount", "balance_after: balance_after + amount")),
    (USED_BELOW, "bank_account", (12, 15), move_below("Starting_Balance", "Bank_Account")),
    (USED_BELOW, "timetable", 4, swap("Day_Start_Hour: 6\nDay_Starts: Day_Start_Hour * Minutes_Per_Hour\n", "Day_Starts: Day_Start_Hour * Minutes_Per_Hour\nDay_Start_Hour: 6\n")),
    (USED_BELOW, "dates", 36, move_below("Leap_Year", "Date:")),
    (USED_BELOW, "dates", 23, swap('text: [year, "-", month, "-", day]', 'text: [year, "-", month, "-", day, days]')),
    (USED_BELOW, "dates", 42, swap("February_Date | Leap_Day\n", "February_Date | Leap_Days\n")),
    (USED_BELOW, "train", 89, swap("    step: stop.delay_minutes in 10..120\n", "    step: stops.delay_minutes in 10..120\n")),
    (USED_BELOW, "train", 62, swap("where: each.delay_minutes > Train.max_delay_minutes", "where: delay_minutes > Train.max_delay_minutes")),
    (USED_BELOW, "trip", 34, swap("first: Leg(", "first: Legs(")),
    (USED_BELOW, "binary_conversion", 34, move_below("Result_Not_Bigger", "Next_Division_Fits")),
    (USED_BELOW, "dates", 25, swap('  text_european: [day, ".", month, ".", year]\n', '  text_european: [day, ".", month, ".", year]\n  copy: text_european\n')),
    (PART_TWICE, "train", 34, swap("  due: Time\n", "  due: Time\n  station: Station_Name\n")),
    (PART_TWICE, "dates", 24, swap("  text_european: [", "  text: [")),
    (BLOCK_TWICE, "train", 9, swap("Minute: 0..59\n  text_length: 2\n\n", "Minute: 0..59\n  text_length: 2\n\nHour: 1..12\n  text_length: 2\n\n")),
    (BLOCK_TWICE, "timetable", 3, swap("Hours_Per_Day: 24\n", "Hours_Per_Day: 24\nHours_Per_Day: 12\n")),
    (BLOCK_TWICE, "timetable", 3, swap("Hours_Per_Day: 24\n", "Hours_Per_Day: 24\nDigit: 5\n")),
    (BLOCK_TWICE, "timetable", 3, lambda text: swap("Hours_Per_Day: 24\n", "Hours_Per_Day: 24\nDigit: 5\n")(text) + "\nEtale_File:\n  timetable: Timetable\n  text: [timetable]\n"),
    (OTHER_TYPE, "trip", 24, swap("where: each.from is Leg.from", "where: each.from is Nonstop_Link.from")),
    (OTHER_TYPE, "dates", 46, swap("where: date.year is 2023", "where: Date.year is 2023")),
    (OWN_PART, "train", 62, swap("where: each.delay_minutes > Train.max_delay_minutes", "where: each.delay_minutes > max_delay_minutes")),
    (NO_CLAIM, "binary_conversion", 44, swap("step: Result_Not_Bigger(division: before)", "step: Division(number: before.result, divided_by: Base)")),
    (NO_CLAIM, "binary_conversion", 44, swap("step: Result_Not_Bigger(division: before)", "step: Positive_Number(division: before)")),
    (PART_THERE, "timetable", 44, swap("due.minutes_since_midnight + delay_minutes", "due.hours + delay_minutes")),
    (PART_THERE, "timetable", 86, swap("each.station in [Timetable.index_stations]", "each.stations in [Timetable.index_stations]")),
    (PART_THERE, "timetable", 86, swap("indexed_stops: [all_stops]", "indexed_stops: [all_stops, trains]")),
    (PART_THERE, "timetable", 86, swap("indexed_stops: [all_stops]", 'indexed_stops: [all_stops, "---"]')),
    (PART_THERE, "bank_account", 18, swap("previous.balance_after", "previous.balance")),
    (PART_THERE, "train", 62, swap("  too_late_stops: [late_stops]\n", "  late_lines: [late_stops.start_line]\n  late_stations: [late_lines.station]\n  too_late_stops: [late_stops]\n")),
    (PART_THERE, "xor", 19, swap("  where: each.left is 0\n  where: each.right is 1\n", "  where: each.left is 0\n  where: each.start_line is 1\n")),
    (RESERVED, "dates", 46, swap("where: date.year is 2023", "where: date.text_european is 2023")),
    (PART_THERE, "binary_conversion", 18, swap("[divisions.left_over]", "[number_to_convert.left_over]")),
    (PART_THERE, "timetable", 65, swap("    unique: station\n    ordered_by: due", "    unique: line\n    ordered_by: due")),
    (PART_THERE, "timetable", 66, swap("ordered_by: due.minutes_since_midnight", "ordered_by: due.hours")),
    (PART_THERE, "language_new", "  given_above: [file.name_lines, block.fields]", swap("  given_above: [file.name_lines, own_type.fields]", "  given_above: [file.name_lines, block.fields]")),
    (PART_THERE, "train", 65, SIZE_OF_A_TEXT),
    (LEFT_OUT, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start)")),
    (NOT_ASKED, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start, network: network, to: start)")),
    (NOT_ASKED, "trip", 35, swap("then: Leg(", "then: Station_Name(")),
    (NOT_ASKED, "binary_conversion", 44, swap("step: Result_Not_Bigger(division: before)", "step: Result_Not_Bigger(divided_by: before)")),
    (LEFT_OUT, "binary_conversion", 52, lambda text: text + "    step: Next_Division_Fits(binary: binary)\n"),
    (INPUT_TWICE, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start, from: start, network: network)")),
    (INPUT_TWICE, "xor", 28, swap("ab: Xor(left: a, right: b)", "ab: Xor(left: a, left: b)")),
    (INPUT_TWICE, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start, network: network, network: network)")),
    (WORD, "trip", 35, swap("then: Leg(from: previous.to", "then: Leg(from: each.to")),
    (WORD, "dates", 46, swap("where: date.year is 2023", "where: each.year is 2023")),
    (WORD, "train", 74, swap("  stop: Stop\n    where: stop in [train.stops]\n    where: stop.delay_minutes in 10..120\n", "  stop: Stop\n    where: each in Train\n    where: stop.delay_minutes in 10..120\n")),
    (WORD, "decimals", 16, swap("line_total: units * price", "line_total: each * price")),
    (WORD, "trip", 34, swap("first: Leg(from: start", "first: Leg(from: previous.to")),
    (WORD, "trip", 24, swap("where: each.from is Leg.from", "where: previous.from is Leg.from")),
    (OWN_PATH, "train", 63, swap("where: [too_late_stops].count is 0", "where: [Train.too_late_stops].count is 0")),
    (OWN_ALONE, "train", 41, swap("where: each.delay_minutes in 2..9", "where: each in Late_Stop")),
    (OWN_ALONE, "train", 62, swap("where: each.delay_minutes > Train.max_delay_minutes", "where: each is Train")),
    (OWN_ALONE, "binary_conversion", 28, swap("step: division.result <= division.number_without_left_over", "step: Result_Not_Bigger(division: division)")),
    (OWN_ALONE, "language_new", "  where: name in Written_Part", swap("Written_Part:\n  name: Part_Name\n", "Written_Part:\n  name: Part_Name\n  where: name in Written_Part\n")),
    (OWN_EARLY, "train", 60, swap("where: each in Late_Stop | Very_Late_Stop", "where: [Train.late_stops].count is 0")),
    (OWN_EARLY, "train", 60, swap("where: each in Late_Stop | Very_Late_Stop", "where: each in [Train.late_stops]")),
    (OWN_EARLY, "train", 60, swap("where: each in Late_Stop | Very_Late_Stop", "where: each in [Train.too_late_stops]")),
    (OWN_LOOP, "binary_conversion", 18, lambda text: swap("until: previous.result is 0", "until: [divisions].count is 5")(swap("  number*: Positive_Number\n", "  number*: Any_Number\n")(swap("Positive_Number: 1..\n", "Positive_Number: 1..\nAny_Number: 0..\n")(text)))),
    (OWN_EARLY, "trip", 24, lambda text: swap("    where: each.to is Leg.to\n", "    where: each.to is Leg.to\n  to: Station_Name\n")(swap("  network*: Network\n  to: Station_Name\n", "  network*: Network\n")(text))),
    (OWN_TYPE, "train", 35, lambda text: swap('" +", delay_minutes, Newline]', '" +", delay_minutes, Newline, next_stop]')(swap("  delay_minutes: Delay_Minutes\n", "  delay_minutes: Delay_Minutes\n  next_stop: Stop\n    where: next_stop.delay_minutes < delay_minutes\n")(text))),
    (OWN_TYPE, "binary_conversion", 7, swap("  divided_by*: Positive_Number\n", "  divided_by*: Positive_Number\n  before: Division\n    where: before.number < number\n")),
    (OWN_TYPE, "binary_conversion", 33, swap("First_Division_Fits:\n  binary: Binary_Conversion\n", "First_Division_Fits:\n  binary: Binary_Conversion\n  number: binary.number_to_convert\n  other: First_Division_Fits\n    where: other.number < number\n")),
    (OWN_TYPE, "language_new", "  next: Holds_Itself | Holds_A_Word | Holds_A_Kept_Word | Holds", swap("    where: next.line_number < use.line_number\n", "")),
    (OWN_TYPE, "language_new", "  next: Holds_Itself | Holds_A_Word | Holds_A_Kept_Word | Holds", swap("where: next.line_number < use.line_number", "where: next.line_number <= use.line_number")),
    (NO_SOURCE, "train", 35, swap("  delay_minutes: Delay_Minutes\n", "  delay_minutes: Delay_Minutes\n  other: Station_Name\n")),
    (NO_SOURCE, "train", 34, swap('" +", delay_minutes, Newline]', '" +", Newline]')),
    (NO_SOURCE, "train", 57, swap(", max_delay_minutes, Newline, stops]", ", max_delay_minutes, Newline]")),
    (STAR_NOT_GIVEN, "trip", 32, swap(LEG_FIRST + LEG_THEN, "")),
    (LOOP, "trip", 32, swap(LEG_THEN, "")),
    (LOOP, "trip", 32, swap(LEG_THEN, LEG_THEN * 2)),
    (LOOP, "trip", 32, swap(LEG_FIRST + LEG_THEN, (LEG_FIRST + LEG_THEN) * 2)),
    (LOOP, "binary_conversion", 13, swap("    until: previous.result is 0\n", "    until: previous.result is 0\n" * 2)),
    (NO_TEXT, "binary_conversion", 19, swap("[divisions.left_over]\n", "[divisions.left_over]\n  text: [divisions]\n")),
    (CALL_NOT_READ, "trip", 36, swap(LEG_THEN, LEG_THEN + "  last_leg: Leg(from: start, network: network)\n")),
    (LOOP_NOT_READ, "trip", 36, swap(LEG_THEN, LEG_THEN + "  more_legs: [Leg]\n    count: 1..9\n" + LEG_FIRST + LEG_THEN + "    until: previous.to is start\n")),
    (OTHER_ITEMS, "bank_account", 21, lambda text: swap("first: Transaction(", "first: Payment(")(swap("Starting_Balance: 0..1000000\n", "Starting_Balance: 0..1000000\n\nPayment:\n  balance_before*: Balance\n  text: [\"paid\", Newline]\n")(text))),
    (A_TYPE, "trip", 34, swap("first: Leg(from: start", "first: Leg(from: Station_Name")),
    (A_TYPE, "trip", 36, lambda text: swap("first: Leg(from: start", "first: Leg(from: Place")(swap("\nTrip:\n", "\nPlace: Station_Name\n\nTrip:\n")(text))),
    (A_TYPE, "train", 63, swap("  where: [too_late_stops]", "  others: [stops, Stop]\n  where: [too_late_stops]")),
    (A_TYPE, "train", 63, swap("  where: [too_late_stops]", "  others: [Stop].count\n  where: [too_late_stops]")),
    (A_TYPE, "timetable", 76, swap("  trains: [Train]\n    count: 1..\n", "  trains: [Train]\n")),
    (A_TYPE, "train", 48, swap("  stop: Stop\n  claim:", "  stop: Stop\n  every_stop: [Stop]\n    where: each.delay_minutes > 5\n  claim:")),
    (A_TYPE, "language_new", "  every_field: [Field]", swap("Beside_A_Sign:\n  place: Calculation | Plain_Fact\n", "Beside_A_Sign:\n  every_field: [Field]\n  place*: Calculation | Plain_Fact\n")),
    (A_TYPE, "language_new", "  every_field: [Field]", swap("  list: Bracketed_List\n  operation: List_Operation\n", "  list: Bracketed_List\n  every_field: [Field]\n  operation: List_Operation\n")),
    (A_TYPE, "timetable", 5, swap("Day_Start_Hour * Minutes_Per_Hour", "Digit * Minutes_Per_Hour")),
    (A_TYPE, "train", 63, swap("where: [too_late_stops].count is 0", "where: Stop in [too_late_stops]")),
    (A_TYPE, "train", 63, swap("where: [too_late_stops].count is 0", "where: kind is Train_Kind")),
    (A_TYPE, "trip", 34, swap("first: Leg(from: start", "first: Leg(from: Alphabetical")),
    (STAR_IN_A_TEXT, "trip", 29, swap("\nTrip:\n", "\nTwo_Legs: [Leg, Leg]\n\nTrip:\n")),
    (STAR_IN_A_TEXT, "trip", 36, swap("Newline, legs]", "Newline, legs, Leg]")),
    (NAMED_NOT_READ, "bank_account", 13, swap("Starting_Balance: 0..1000000\n", "Starting_Balance: 0..1000000\nNothing: 0\nFirst_Payment: Transaction(balance_before: Nothing)\n")),
    (LEFT_OUT, "trip", 29, swap("\nTrip:\n", "\nFirst_Leg: Leg(from: Newline)\n\nTrip:\n")),
    (READ_TWICE, "trip", 10, swap('text: [from, " > ", to, Newline]', 'text: [from, " > ", to, " > ", from, Newline]')),
    (READ_TWICE, "trip", 11, swap('text: [from, " > ", to, Newline]', 'text: [from, " > ", to, " > ", to, Newline]')),
    (NO_PLACE, "bank_account", 8, swap("balance_before + amount\n", "balance_before + amount\n    count: 2\n")),
    (NO_PLACE, "bank_account", 8, swap("balance_before + amount\n", "balance_before + amount\n    where: balance_after >= 0\n")),
    (NO_PLACE, "train", 35, swap("  delay_minutes: Delay_Minutes\n", "  delay_minutes: Delay_Minutes\n    in: 0..60\n")),
    (NO_PLACE, "train", 13, swap("  hours_as_minutes: ", "  copy: hour\n    where: copy < 12\n  hours_as_minutes: ")),
    (LOOP, "train", 57, swap("    count: 1..\n", "    count: 1..\n    count: 5\n")),
    (NO_PLACE, "train", 59, swap("    count: 1..\n", "    count: 1..\n    where: each in Late_Stop\n")),
    (NO_PLACE, "train", 60, swap("  late_stops: [stops]\n", "  late_stops: [stops]\n    in: 0..9\n")),
    (NO_PLACE, "train", 35, swap("  delay_minutes: Delay_Minutes\n", "  delay_minutes: Delay_Minutes\n    text_length: 2\n")),
    (NO_PLACE, "train", 65, swap(", max_delay_minutes, Newline, stops]\n", ", max_delay_minutes, Newline, stops]\n    count: 2\n")),
    (NO_PLACE, "train", 49, swap("On_Time_Stop | Late_Stop | Very_Late_Stop\n", "On_Time_Stop | Late_Stop | Very_Late_Stop\n    where: stop.delay_minutes < 9\n")),
    (NO_PLACE, "train", 64, swap("[too_late_stops].count is 0\n", "[too_late_stops].count is 0\n    step: kind is \"fast\"\n")),
    (NO_LIMIT_PLACE, "train", 30, swap("Delay_Minutes: 0..120\n", "Delay_Minutes: 0..120\n  where: each < 60\n")),
    (NO_LIMIT_PLACE, "train", 32, swap("\nStop:\n", "\nSmall_Number: 0 | 1\n  text_length: 1\n\nStop:\n")),
    (NO_LIMIT_PLACE, "trip", 8, swap("Station_Name: [Letter, Name_Characters]\n", "Station_Name: [Letter, Name_Characters]\n  where: each is \"Oslo\"\n")),
    (NO_LIMIT_PLACE, "train", 41, swap("Late_Stop: Stop\n  where: each.delay_minutes in 2..9\n", "Late_Stop: Stop\n  count: 2\n  where: each.delay_minutes in 2..9\n")),
    (COUNTED, "trip", 8, swap("Station_Name: [Letter, Name_Characters]\n", "Station_Name: [Letter, Name_Characters]\n  count: 2\n")),
    (COUNTED, "trip", 5, swap("Name_Characters: [Name_Character]", 'Name_Characters: ["a"]')),
    (COUNTED, "binary_conversion", 20, swap("[divisions.left_over]\n", "[divisions.left_over]\n  first_two: [divisions]\n    count: 2\n")),
    (PATH_IN_TEXT, "train", 35, swap('" +", delay_minutes, Newline]', '" +", delay_minutes, due.hour, Newline]')),
    (STAR_ON_A_VALUE, "xor", 25, swap("\nXor_Associativity:\n", "\nFive:\n  five*: 5\n\nXor_Associativity:\n")),
    (STAR_ON_A_VALUE, "binary_conversion", 6, swap("  divided_by*: Positive_Number\n", "  divided_by*: number\n")),
    (OWN_CLAIM_TYPE, "train", 46, swap("Late_Stop | Very_Late_Stop\n\nTrain_Kind", "Late_Stop | Very_Late_Stop\n  text: [stop]\n\nTrain_Kind")),
    (OWN_CLAIM_TYPE, "train", 46, swap("  stop: Stop\n  claim:", "  stop*: Stop\n  claim:")),
    (OWN_CLAIM_TYPE, "xor", 24, swap("  claim: ab_c.out is a_bc.out\n", "  claim: ab_c.out is a_bc.out\n" * 2)),
    (RESERVED, "train", 13, swap("  minutes_since_midnight: ", "  count: ")),
    (RESERVED, "train", 13, swap("  minutes_since_midnight: ", "  text_minutes: ")),
    (RESERVED, "train", 62, swap("> Train.max_delay_minutes", "> last.max_delay_minutes")),
    (RESERVED, "train", 12, swap("hour * Minutes_Per_Hour", "count * Minutes_Per_Hour")),
    (A_NUMBER, "timetable", 44, swap("due.minutes_since_midnight + delay_minutes", "due.minutes_since_midnight + station")),
    (A_NUMBER, "timetable", 44, swap("due.minutes_since_midnight + delay_minutes", "due + delay_minutes")),
    (A_NUMBER, "timetable", 68, swap("[stops.delay_minutes].sum", "[stops.station].sum")),
    (A_NUMBER, "dates", 47, swap("where: date.month is 2", "where: date divisible_by 2")),
    (A_NUMBER, "train", 41, swap("where: each.delay_minutes in 2..9", "where: each.due in 2..9")),
    (A_NUMBER, "train", 41, swap("where: each.delay_minutes in 2..9", "where: each.station in 2..9")),
    (NOTHING_HELD, "timetable", 72, swap("where: most_delay <= max_delay_minutes", "where: [stops] <= max_delay_minutes")),
    (AN_ORDER, "timetable", 49, swap("where: each.arrives < Day_Starts", "where: each.due < Day_Starts")),
    (AN_ORDER, "timetable", 49, swap("where: each.arrives < Day_Starts", "where: each.station < Day_Starts")),
    (AN_ORDER, "timetable", 49, swap("where: each.arrives < Day_Starts", 'where: each.delay_minutes < "6"')),
    (AN_ORDER, "timetable", 66, swap("ordered_by: due.minutes_since_midnight", "ordered_by: due")),
    (AN_ORDER, "timetable", 80, swap("Station_Name: [Letter, Name_Characters]\n  compared_by: Alphabetical\n", "Station_Name: [Letter, Name_Characters]\n")),
    (AN_ORDER, "train", 63, swap("  where: [too_late_stops]", "  most: [stops.station].max\n  where: [too_late_stops]")),
    (AN_ORDER, "train", 63, swap("where: [too_late_stops].count is 0", 'where: "a" < "b"')),
    (AN_ORDER, "train", 63, swap("where: [too_late_stops].count is 0", 'where: kind < "slow"')),
    (WRAPS, "timetable", 49, swap("where: each.arrives < Day_Starts", "where: each.arrives < each.delay_minutes")),
    (WRAPS, "timetable", 66, swap("ordered_by: due.minutes_since_midnight", "ordered_by: arrives")),
    (A_LIST, "timetable", 70, swap("  stop_count: [stops].count\n", "  stop_count: [stops.delay_minutes]\n")),
    (A_LIST, "timetable", 71, swap("  average_delay: total_delay / stop_count\n", "  delays: [stops.delay_minutes]\n  average_delay: total_delay / delays\n")),
    (A_LIST, "timetable", 71, swap("  average_delay: total_delay / stop_count\n", "  delays: [stops.delay_minutes]\n  average_delay: delays / stop_count\n")),
    (A_LIST, "timetable", 70, swap("total_delay / stop_count", "total_delay / stops.delay_minutes")),
    (A_LIST, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start, network: network.links)")),
    (FOUR_STARS, "xor", 24, swap("\nXor_Associativity:\n", "\nFour_Bits:\n  first_bit*: Bit\n  second_bit*: Bit\n  third_bit*: Bit\n  fourth_bit*: Bit\n\nXor_Associativity:\n")),
    (NO_TEXT_IN_BRACKETS, "language_new", "    where: number is [front, old_digit, ends]", swap("where: number is [front, old_digit, ends.old]", "where: number is [front, old_digit, ends]")),
    (NO_PLACE, "timetable", 68, swap("  stop_count: [stops].count\n", "  first_place: [stops.station].first\n    in: 0..5\n  stop_count: [stops].count\n")),
    (NO_PLACE, "timetable", 70, swap("  most_delay: [stops.delay_minutes].max\n", "  most_delay: [stops.delay_minutes].max\n    in: 0..120\n")),
    (NO_PLACE, "xor", 29, swap("  ab: Xor(left: a, right: b)\n", "  ab: Xor(left: a, right: b)\n    in: 0..1\n")),
    (NO_ITEM, "train", 63, swap("  where: [too_late_stops]", "  last_late_stop: [late_stops].last\n  where: [too_late_stops]")),
    (NO_ITEM, "train", 63, swap("  where: [too_late_stops]", "  least_delay: [late_stops.delay_minutes].min\n  where: [too_late_stops]")),
    (NO_ITEM, "train", 69, swap("  where: [each.late_stops].count in 1..\n", "  where: [each.late_stops].count in 0..\n  where: [each.late_stops].last in Very_Late_Stop\n")),
    (NO_ITEM, "bank_account", 19, swap("\n  text: [starting_balance, Newline, transactions]", "\n  last_transaction: [transactions].last\n  text: [starting_balance, Newline, transactions]")),
    (NO_ITEM, "train", 63, swap("  where: [too_late_stops].count is 0\n", "  last_one: [too_late_stops].last\n  where: [late_stops].count in 1..\n")),
    (NO_ITEM, "train", 64, swap("  where: [too_late_stops].count is 0\n", "  copied_stops: late_stops\n  first_one: [copied_stops].first\n")),
    (NO_ITEM, "train", 67, swap("Refund_Train: Train\n", "Late_Train: Train\n  where: [each.late_stops].last in Very_Late_Stop\n\nRefund_Train: Train\n")),
    (NO_ITEM, "train", 69, swap("  where: [each.late_stops].count in 1..\n", "  where: [each.late_stops].count in 1..\n  where: [each.too_late_stops].last in Very_Late_Stop\n")),
    (NO_ITEM, "timetable", 89, swap("  where: [indexed_stops].count is [all_stops].count\n", "  first_place: [indexed_stops.station].first\n")),
    (DIVIDED_BY_0, "timetable", 45, swap("Hours_Per_Day: 24", "Hours_Per_Day: 0")),
    (DIVIDED_BY_0, "timetable", 45, swap("Hours_Per_Day * Minutes_Per_Hour\n", "Hours_Per_Day - Minutes_Per_Hour\n")),
    (DIVIDED_BY_0, "timetable", 45, swap("due_plus_delay % Minutes_Per_Day", "Minutes_Per_Day % due_plus_delay")),
    (DIVIDED_BY_0, "timetable", 46, swap("  arrives: due_plus_delay % Minutes_Per_Day\n", "  hour_or_none: due.hour * delay_minutes\n  arrives: due_plus_delay % hour_or_none\n")),
    (DIVIDED_BY_0, "bank_account", 7, swap("  balance_after: balance_before + amount\n", "  left_over: balance_before % amount\n  balance_after: balance_before + amount\n")),
    (DIVIDED_BY_0, "timetable", 45, swap("due_plus_delay % Minutes_Per_Day", "due_plus_delay % delay_minutes")),
    (DIVIDED_BY_0, "train", 64, swap("  where: [too_late_stops]", "  late_count: [late_stops].count\n  left_over: max_delay_minutes % late_count\n  where: [too_late_stops]")),
    (DIVIDED_BY_0, "dates", 11, swap("where: each divisible_by 4\n", "where: each divisible_by 0\n")),
    (DIVIDED_BY_0, "decimals", 16, swap("line_total: units * price", "line_total: units % price")),
    (NO_END, "timetable", 70, swap("    in: 0.0..120.0\n", "")),
    (NO_END, "binary_conversion", 9, swap("result: number_without_left_over / divided_by", "result: number / divided_by")),
    (NO_END, "binary_conversion", 9, swap("number_without_left_over / divided_by", "number_without_left_over / number")),
    (NO_END, "binary_conversion", (9, 16), swap("left_over: number % divided_by", "left_over: divided_by % number")),
    (NO_END, "binary_conversion", (9, 16), swap("number_without_left_over: number - left_over", "number_without_left_over: divided_by - left_over")),
    (NO_END, "binary_conversion", (10, 17), swap("  left_over: number % divided_by\n", "  left_over: number % divided_by\n    in: 0..\n")),
    (EMPTY_RANGE, "train", 29, swap("Delay_Minutes: 0..120", "Delay_Minutes: 120..0")),
    (EMPTY_RANGE, "train", 58, swap("    count: 1..\n", "    count: 5..2\n")),
    (EMPTY_RANGE, "train", 4, swap("Hour: 0..23\n  text_length: 2\n", "Hour: 0..23\n  text_length: 2..1\n")),
    (EMPTY_RANGE, "train", 41, swap("where: each.delay_minutes in 2..9", "where: each.delay_minutes in 9..2")),
    (NO_WRAP, "timetable", 45, swap("due_plus_delay % Minutes_Per_Day", "delay_minutes % Minutes_Per_Day")),
    (NOT_ITS_STAR, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: network, network: network)")),
    (NOT_ITS_STAR, "bank_account", 17, swap("  where: balance_after >= 0\n", "")),
    (NOT_ITS_STAR, "bank_account", 18, swap("  where: balance_after >= 0\n", "  where: amount >= -5\n")),
    (NOT_ITS_STAR, "bank_account", 17, swap("Starting_Balance: 0..1000000", "Starting_Balance: -5..1000000")),
    (NOT_ITS_STAR, "bank_account", 18, swap("Amount: -1000..1000", "Amount: -1000.00..1000.00")),
    (NOT_ITS_STAR, "binary_conversion", 16, swap("until: previous.result is 0", "until: previous.result is 1")),
    (NOT_ITS_STAR, "binary_conversion", 16, swap("until: previous.result is 0", "until: previous.left_over is 0")),
    (NOT_ITS_STAR, "binary_conversion", 41, swap("    where: before.result > 0\n", "    where: before.result >= 0\n")),
    (NOT_ITS_STAR, "accepted", 189, swap("  where: total in 0.00..9999.99\n", "")),
    (NOT_ITS_STAR, "accepted", 189, swap("  where: total in 0.00..9999.99\n", "  where: total in 0.00..99999.99\n")),
    (NOT_ITS_STAR, "accepted", 190, swap("Percent_Note(percent: most_percent)", "Percent_Note(percent: total)")),
    (NOT_ITS_STAR, "accepted", 192, swap("Small_Percent: 0..40", "Small_Percent: 0..99")),
    (NOT_ITS_STAR, "accepted", 192, swap("more_percent: most_percent + Two", "more_percent: most_percent + Half")),
    (NOT_ITS_STAR, "accepted", 199, swap("  where: less >= 0\n", "")),
    (NOT_ITS_STAR, "accepted", 199, swap("  where: less <= 100\n", "")),
    (NOT_ITS_STAR, "accepted", 202, swap("    in: 0..100\n", "    in: 0.0..100.0\n")),
    (NOT_ITS_STAR, "accepted", 202, swap("    in: 0..100\n", "    in: 0..\n")),
    (NOT_ITS_STAR, "accepted", 211, swap("    in: 0.00..9999.99\n", "    in: 0.000..9999.999\n")),
    (NOT_ITS_STAR, "accepted", 212, swap("  where: order.line_count <= 9\n", "")),
    (NOT_ITS_STAR, "accepted", 222, swap("  free_line: Free_Line\n", "  free_line: Order_Line\n")),
    (NOT_ITS_STAR, "accepted", 225, lambda text: swap("  free_line: Free_Line\n", "  free_line: Order_Line\n")(swap("Free_Note:\n  line*: Free_Line\n", "No_Percent: Order_Line\n  where: each.percent is 0\n\nFree_Note:\n  line*: Free_Line | No_Percent\n")(text))),
    (NOT_ITS_STAR, "accepted", 223, swap("Order_Line:\n  letter: Letter\n", "Order_Line:\n  letter: Digit\n")),
    (NOT_ITS_STAR, "accepted", 224, swap("    where: line.percent in 1..9\n", "    where: line.percent in 0..9\n")),
    (NOT_ITS_STAR, "language_new", "  least: Least_From_Both_Sides(sign: worked_out.operation, left: left.value, right: right.number)", swap("(sign: worked_out.operation, left: left.number, right: right.number)", "(sign: worked_out.operation, left: left.value, right: right.number)")),
    (DIVIDED_BY_0, "accepted", 213, swap("  where: order.total > 0\n", "  where: order.total >= 0\n")),
]
UNREAD_MISTAKES = [
    ("dates", 20, swap("  year: Year\n", "  year: 0..9999\n")),
    ("bank_account", 5, swap("  balance_before*: Balance\n", "  balance_before*: 0..\n")),
    ("timetable", 27, swap("compared_by: Alphabetical", "compared_by: Numerical")),
    ("train", 13, swap("  minutes_since_midnight: ", "  Minutes_Per_Hour: ")),
    ("train", 50, swap("Train_Kind: ", "train_kind: ")),
    ("train", 51, swap("Max_Delay_Minutes: 10", "max: 10")),
    ("train", 48, swap("Late_Stop | Very_Late_Stop\n\n", "Late_Stop | last\n\n")),
    ("train", 63, swap("where: [too_late_stops].count is 0", "where: kind in line")),
    ("dates", 44, swap("February_2023:", "claim:")),
    ("xor", 29, swap("ab_c: Xor(left: ab.out", "ab_c: ab(left: ab.out")),
]
CLAIM_MISTAKES = [
    ("train", 48, swap("each.delay_minutes in 2..9", "each.delay_minutes in 3..9")),
    ("train", 43, swap("Very_Late_Stop: Stop\n  where: each.delay_minutes in 10..120", "Very_Late_Stop: Stop\n  where: each.delay_minutes in 121..130")),
    ("train", 77, swap("step: stop in Very_Late_Stop\n    step: stop in [train.late_stops]\n    step: [train.late_stops].count in 1..\n\n", "step: stop in Late_Stop\n    step: stop in [train.late_stops]\n    step: [train.late_stops].count in 1..\n\n")),
    ("train", 77, swap("    step: stop in Very_Late_Stop\n    step: stop in [train.late_stops]\n    step: [train.late_stops].count in 1..\n\n", "    step: Every_Stop_Has_A_Kind(stop: stop)\n    step: stop in [train.late_stops]\n    step: [train.late_stops].count in 1..\n\n")),
    ("train", 76, swap("    step: stop in Very_Late_Stop\n    step: stop in [train.late_stops]\n    step: [train.late_stops].count in 1..\n\n", "\n")),
    ("train", 75, swap('    where: train.kind is "fast"\n  stop: Stop\n    where: stop in [train.stops]\n', "  stop: Stop\n    where: stop in [train.stops]\n")),
    ("timetable", 56, swap("each.arrives >= Day_Starts", "each.arrives > Day_Starts")),
    ("dates", 47, swap("  where: each.year in Leap_Year\n", "")),
    ("xor", 32, swap("  where: each.right is 1\n  where: each.out is 1\n", "  where: each.right is 1\n  where: each.out is 0\n")),
    ("xor", 28, swap("Same_Bits | Only_Left | Only_Right", "Same_Bits | Only_Left")),
    ("xor", 27, swap("  where: each.right is 0\n", "")),
    ("xor", 28, swap("ab: Xor(left: a, right: b)", "ab: Three_Bits(left: a, right: b)")),
    ("accepted", 241, swap("  where: percent >= 50\n", "  where: percent > 50\n")),
    ("accepted", 241, swap("  where: percent < 50\n", "  where: percent <= 50\n")),
    ("binary_conversion", 22, swap("claim: division.result <= division.number\n", "claim: division.result < division.number\n")),
    ("binary_conversion", 23, swap("Positive_Number: 1..", "Positive_Number: 0..")),
    ("binary_conversion", 24, swap("division.left_over >= 0", "division.left_over >= 1")),
    ("binary_conversion", 27, swap("  left_over: number % divided_by\n", "  left_over: number % divided_by\n    in: 0..\n")),
    ("binary_conversion", 29, swap("  result: number_without_left_over / divided_by\n", "  result: number_without_left_over / divided_by\n    in: 0..\n")),
    ("binary_conversion", 41, swap("    where: before.number <= binary.number_to_convert\n", "")),
    ("binary_conversion", 51, swap("until: previous.result is 0", "until: previous.result is 1")),
    ("binary_conversion", 51, swap("  division: Division(number: binary.number_to_convert, divided_by: Base)\n", "  division: Division(number: binary.number_to_convert, divided_by: One)\n")),
]

ORDER_MISTAKES = [
    ("two letters out of order", swap("RrSs", "SsRr")),
    ("a small letter before its capital", swap("NnOoPp", "NnoOPp")),
    ("a name before the one it starts with", swap("later is [earlier, rest]", "earlier is [later, rest]")),
    ("names that differ only in capitals, and tie", swap("Alphabetical: Earlier_In_Capitals | Same_In_Capitals", "Alphabetical: Earlier_In_Capitals")),
    ("capitals that count before the letters do", swap("    where: late.capitals is early.capitals\n", "")),
    ("a small letter given to the wrong capital", swap("where: Letters_In_Order is [lower, new, old, higher]", "where: Letters_In_Order is [lower, old, new, higher]")),
]
NUMBER_MISTAKES = [
    ("two digits out of order", swap("0123456789", "0123465789")),
    ("9s that stay 9s", swap("next is [front, new_digit, ends.new]", "next is [front, new_digit, ends.old]")),
    ("a 0 too many after 99", swap('next is ["1", ends.new]', 'next is ["1", "0", ends.new]')),
    ("numbers below 0 that go down", lambda text: swap('next is ["-", above.number]', 'next is ["-", above.next]')(swap('number is ["-", above.next]', 'number is ["-", above.number]')(text))),
    ("nothing after -1", swap(" | Below_Zero_Goes_Up | Up_To_Zero", " | Below_Zero_Goes_Up")),
    ("a total not counted as far as the right side", swap("    where: [up_to_total.numbers].count is [up_to_right.numbers].count\n", "")),
    ("one addition too many", swap("first: Addition(left: Zero, right: left)", "first: Addition(left: left, right: left)")),
    ("as much left over as it was divided by", swap("up_to_divisor.low is one_more.next", "up_to_divisor.low is left_over")),
    ("zeros behind a number", swap("number is [zeros, counted]", "number is [counted, zeros]")),
    ("the two sides of a point swapped", swap("digits.number is [before_point, after_point]", "digits.number is [after_point, before_point]")),
    ("a minus sign lost", swap('counted: Number_Below_Zero\n    where: counted is ["-", above.counted]', "counted: Whole_Number\n    where: counted is above.counted")),
]

# a file to be accepted: types that share names, lists filtered by type, a call given a line number, a value by a second name, a claim that
# makes a part whose type has a text and rests on that type's own where: line, a claim that is cited, and each reason for a list to have an
# item and for a divisor to be above 0
ACCEPTED = '''Size: 1..9
Color: "red" | "blue"

Red_Box:
  color: Color
  size: Size
  text: [color, " ", size, Newline]

Blue_Bag:
  color: Color
  weight: Size
  text: [color, "+", weight, Newline]

Thing: Red_Box | Blue_Bag

Shelf:
  height: Size
  things: [Thing]
    count: 1..
  first_thing: [things].first
  first_color: first_thing.color
  boxes: [things]
    where: each in Red_Box
  box_sizes: [boxes.size]
  big_boxes: [boxes]
    where: each.size > Shelf.height
  text: [height, Newline, things]

Room:
  size: Shelf
  things: Color
  room_things: size.things
  room_boxes: size.boxes
  sizes: [room_boxes.size]
  colors: [room_things.color]
  text: [size, things, Newline]

House:
  rooms: [Room]
    count: 1..
    unique: things
    ordered_by: size.height
  shelf: Shelf
  shelf_boxes: shelf.boxes
  sizes: [shelf_boxes.size]
  text: [rooms, shelf]

Most_Boxes: 3
Most_Boxes_Again: Most_Boxes

Stacked_Box:
  below*: Size
  size: Size
  room_for: size * Most_Boxes_Again
  where: size <= below
  text: [size, Newline]

Stack:
  lowest: Size
  boxes: [Stacked_Box]
    count: 1..
    first: Stacked_Box(below: lowest)
    then: Stacked_Box(below: previous.size)
  text: [lowest, Newline, boxes]

Tall_Box: Red_Box
  where: each.size in 5..9

Lowest_Step: 0
Highest_Step: 100

Rack:
  shelf: Shelf
  more_shelves: [Shelf]
    count: 0..9
  shelves: [shelf, more_shelves]
  lowest: [shelves.height].min
  first_color: [shelf.first_thing, more_shelves.first_thing].first
  boxes: [shelves.boxes]
  tall_boxes: [boxes]
    where: each in Tall_Box
  tallest: [tall_boxes.size].max
  where: [tall_boxes].count in 1..
  text: [shelf, more_shelves]

Rack_Numbers:
  rack: Rack
  things: rack.boxes
  lines: [rack.shelves]
  line_count: [lines].count
  height_and_lines: rack.lowest + line_count
  left_over: Highest_Step % height_and_lines
  exact_height: Highest_Step - left_over
  each_height: exact_height / height_and_lines
  share: Highest_Step / line_count
    in: 0.0..100.0
  text: [rack]

Early_Rack: Rack
  where: [each.more_shelves].count in 1..
  where: [each.more_shelves].first in Shelf

A_Box_Fits_On_The_One_Below:
  box: Stacked_Box
  next_box: Stacked_Box(below: box.size)
  claim: next_box.size <= box.below
    step: next_box.below is box.size
    step: next_box.size <= next_box.below
    step: next_box.below <= box.size
    step: next_box.size <= box.size
    step: box.size <= box.below

Board: "wood" | "glass"

Table:
  height: Size
  board: Board
  text: [height, " ", board, Newline]

Line_Number: 1..

Label:
  number*: Line_Number
  box*: Red_Box
  size: box.size

Labeled_Box:
  box: Red_Box
  label: Label(number: box.start_line, box: box)
  size: label.size
  text: [box]

A_Box_Has_A_Size:
  box: Red_Box
  size: box.size
  claim: size in 1..9
    step: box.size in 1..9

A_Box_On_A_Shelf_Has_A_Size:
  shelf_with_a_box: Shelf
  box: Red_Box
    where: box in [shelf_with_a_box.boxes]
  claim: box.size >= 1
    step: A_Box_Has_A_Size(box: box)
    step: box.size in 1..9

Price: 0.00..99.99
Sum_Of_Prices: 0.00..9999.99
Percent: 0..100
Small_Percent: 0..40
How_Many: 1..
Two: 2
Half: 0.5

Paid:
  price*: Sum_Of_Prices
  how_many*: How_Many
  double: price * Two

Percent_Note:
  percent*: Percent
  half: percent * Half
    in: 0.0..50.0

Letter_Note:
  letter*: Letter
  same_letter: letter

Order_Line:
  letter: Letter
  price: Price
  percent: Small_Percent
  taken_off: price * percent
  text: [letter, " ", price, " ", percent, "%", Newline]

Free_Line: Order_Line
  where: each.percent is 40

Free_Note:
  line*: Free_Line
  letter: line.letter

Order:
  lines: [Order_Line]
    count: 1..
  line_count: [lines].count
  total: [lines.price].sum
  most_percent: [lines.percent].max
  paid: Paid(price: total, how_many: line_count)
  percent_note: Percent_Note(percent: most_percent)
  more_percent: most_percent + Two
  more_note: Percent_Note(percent: more_percent)
  where: total in 0.00..9999.99
  text: [lines]

Order_Notes:
  order: Order
  less: order.most_percent - order.line_count
  less_note: Percent_Note(percent: less)
  share: order.most_percent / order.line_count
    in: 0..100
  share_note: Percent_Note(percent: share)
  where: less >= 0
  where: less <= 100
  text: [order]

Average_Price:
  order: Order
  half_price: order.total * Half
    in: 0.00..9999.99
  paid: Paid(price: half_price, how_many: Two)
  whole_paid: Paid(price: order.line_count, how_many: Two)
  left_over: Two % order.total
  where: order.total > 0
  where: order.line_count <= 9
  text: [order]

A_Free_Line_Has_A_Note:
  line: Order_Line
    where: line.percent in 1..9
  free_line: Free_Line
  free_note: Free_Note(line: free_line)
  letter_note: Letter_Note(letter: line.letter)
  paid: Paid(price: line.percent, how_many: line.percent)
  claim: line.percent <= 9

Small_Fee:
  percent*: Percent
  fee: percent * Two
  where: percent < 50

Large_Fee:
  percent*: Percent
  fee: percent + Two
  where: percent >= 50

Fee: Small_Fee | Large_Fee

A_Fee_Is_No_Less:
  percent: Percent
  fee: Fee(percent: percent)
  claim: fee.fee >= percent
'''

NOT_READ = "it does not read", ""

def refusals(grammar, text, is_language=False):
    """every line of a file that is refused, with the rule of language_new.etale that refuses it"""
    return File(grammar, text, is_language).refusals() if ways(grammar, text) == 1 else [(unread_line(grammar, text), NOT_READ)]

def shown(found): return sorted({(line, rule[0]) for line, rule in found})

def rule_lines(grammar):
    return [(name, f"{word}: {fact}") for name, a_type in grammar.items() for head, definition, limits in a_type.get("items", ())
            for word, fact in [(head, definition)] + limits if word in ("claim", "unique") or (word, fact) == ("where", definition) and reads_text(grammar, name)]

def without(language, rule):
    """language_new.etale with one rule's line left out"""
    lines = language.split("\n"); at = lines.index(rule[0] + ":"); del lines[next(place for place in range(at, len(lines)) if lines[place].strip() == rule[1])]
    return load("\n".join(lines))

def only_by(language, rule, text, found):
    """whether nothing but this rule refuses a file. Where the file does not read, that is whether it reads with the rule's line left out"""
    return ways(without(language, rule), text) > 0 if found[0][1] == NOT_READ else all(by == rule for _, by in found)

def side_by_side(work, many):
    """what some work gives for each number below many, in order, done by all the cores where the system can split a program in two"""
    global WORK; WORK = work
    if "fork" not in multiprocessing.get_all_start_methods(): yield from map(work, range(many)); return
    with multiprocessing.get_context("fork").Pool() as cores: yield from cores.imap(work_on, range(many))
def work_on(number): return WORK(number)

def main(repo, *files):
    grammar_file = os.path.join(repo, "language_new.etale"); language = open(grammar_file).read(); grammar = load(language); failed = 0
    of_the_language = files[:1] == ("--language",); files = files[of_the_language:]
    def say(good, *words):
        nonlocal failed; failed += not good; print("ok   " if good else "WRONG", *words)
    rows = table(open(os.path.join(repo, "LANGUAGE.md")).read()); seen = {}
    for path in files or [path for folder in ("examples", "programs") for path in sorted(glob.glob(os.path.join(repo, folder, "*.etale")))] + [grammar_file]:
        text = open(path).read(); count = ways(grammar, text); wrong = layout(text); is_language = of_the_language or os.path.samefile(path, grammar_file)
        file = File(grammar, text, is_language) if count == 1 else None; broken = shown(file.refusals() if file else refusals(grammar, text)); used = rows_used(grammar, text, file.read) if file else {}
        if not broken and not is_language: broken = Claims(text).refused
        for line in used: seen.setdefault(os.path.basename(os.path.dirname(path)) == "examples", set()).update(used[line])
        bare = [line for line, words in enumerate(text.split("\n"), 1) if words and count == 1 and not any(name.startswith(row) and good == "yes" for row in used.get(line, ()) for name, good in rows)]
        no_row = sorted({row for line in used for row in used[line] if not any(name.startswith(row) for name, _ in rows)})
        say(count == 1 and not wrong and not broken and not bare and not no_row, os.path.basename(path), "| ways it reads:", count, "| layout:", wrong or "kept", "| refused:", broken or "nowhere", "| forms or lines with no row:", no_row + bare or "none")
    if not files:
        say(all(good == "yes" for _, good in rows), "every row of LANGUAGE.md 4.3 says it is geometric:", len(rows), "rows")
        unplaced = [name for name in list(grammar)[list(grammar).index("Written_Name"):] if name in read_by(grammar, "Etale_File") and name not in ROWS and name not in HOLDERS | BY_THE_LINE]
        say(not unplaced, "types of language_new.etale that are not yet given a row or said to hold others:", unplaced or "none")
        print("     rows no example uses:", [name for name, _ in rows if not any(name.startswith(row) for row in seen[True])] or "none")
        example = lambda name: language if name == "language_new" else ACCEPTED if name == "accepted" else open(os.path.join(repo, "examples", name + ".etale")).read()
        found = shown(refusals(grammar, ACCEPTED)); say(not found, "the file made to be right | refused:", found or "nowhere")
        only = set()
        def make(number):
            rule, name, line, change = RULE_MISTAKES[number]; text = change(example(name)); found = refusals(grammar, text, name == "language_new")
            return rule, name, line if isinstance(line, tuple) else (line if isinstance(line, int) else 1 + text.split("\n").index(line),), found, bool(found) and only_by(language, rule, text, found)
        for rule, name, line, found, alone in side_by_side(make, len(RULE_MISTAKES)):
            if alone: only.add(rule)
            say({at for at, _ in found} == set(line) and (found[0][1] == NOT_READ or any(by[0] == rule[0] for _, by in found)), f"a mistake in {name}, to be refused at {line[0]} by {rule[0]}, {rule[1]}" + (f", and so where it is used, at {', '.join(map(str, line[1:]))}" if line[1:] else "") + ":", shown(found))
        for name, line, change in UNREAD_MISTAKES: found = refusals(grammar, change(example(name))); say(found == [(line, NOT_READ)], f"a mistake in {name}, not to read at {line}:", shown(found))
        gap = load(language.replace("Holds_A_Word | Holds_A_Kept_Word | Holds", "Holds_A_Word | Holds")); found = refusals(gap, SIZE_OF_A_TEXT(example("train")))
        say([by for _, by in found] == [PART_THERE], "a path through a form that the rules can not follow is refused, and not passed over:", shown(found))
        missing = [rule for rule in rule_lines(grammar) if rule not in only]
        say(not missing, "rules of language_new.etale with no mistake here that nothing else refuses:", missing or "none", "of", len(rule_lines(grammar)))
        for name, tried, mistakes, right in (("numbers", numbers_tried(), NUMBER_MISTAKES, "what plain arithmetic gives"), ("order", order_tried(), ORDER_MISTAKES, "what sorting by codes gives")):
            wrong = types_wrong(grammar, tried, 5); say(not wrong, f"the types for {name}, run from their own lines:", wrong or right)
            for (what, _), wrong in zip(mistakes, side_by_side(lambda number: types_wrong(load(mistakes[number][1](language)), tried, 1), len(mistakes))): say(wrong, f"a mistake in the types for {name}, {what}, to be noticed:", wrong or "nowhere")
        say(not Claims(ACCEPTED).refused, "the claims in the file made to be right:", Claims(ACCEPTED).refused or "hold")
        for name, line, change in CLAIM_MISTAKES:
            found = Claims(change(example(name))).refused; say(found[:1] and {at for at, _ in found} == {line}, f"a mistake in a claim of {name}, to be refused at {line}:", found)
        for name in ("train", "binary_conversion"):
            text = example(name); steps = [line for line in text.split("\n") if line.startswith("    step: ")]; idle = [at for at, line in enumerate(text.split("\n"), 1) if line in steps and not Claims("\n".join(text.split("\n")[:at - 1] + text.split("\n")[at:])).refused]
            say(not idle, f"steps of {name} that nothing rests on:", idle or "none", "of", len(steps))
    print("every check passed" if not failed else f"{failed} went wrong"); return 1 if failed else 0

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
