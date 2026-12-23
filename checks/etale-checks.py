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
3. Rules: every impossible:, claim: and unique: line of language_new.etale, run from its own lines on the
   values a file was read as. A type with a part of its own type is run again and again, until nothing new
   appears. A path to a part that a value does not have stops the run. One more file, ACCEPTED, is made to be
   right where the examples are plain: types that share the names of parts, and a list filtered by type.
4. Claims: those on named types are tried on every value of the parts they look at.
5. Steps: each step of train.etale's two refund claims follows from the ones above it.
6. Rows: every form a file uses has a row in LANGUAGE.md's table of what each form is short for, and that
   row says it is geometric. A type added to language_new.etale is reported until ROWS or HOLDERS names it.
Each mistake listed at the end of tests/README.md is made too, and has to be refused at its line, by the rule
it is listed under in RULE_MISTAKES. Each rule needs a mistake that nothing else refuses, so that with the rule's
line left out the file gets through. A rule without one is reported. All of it takes a minute or two.
"""
import functools, glob, itertools, os, re, sys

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
            if head not in ("text", "impossible", "claim")}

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
        barred = [definition.split(" in ") for head, definition, limits in a_type["items"]
                  if head == "impossible" and " in " in definition]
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
            wrong += [f"{name}, {head}: a type alone in brackets with no count: line" for head, definition, limits in a_type["items"] if not head.startswith("text") and re.fullmatch(r"\[[A-Z]\w*\]", definition) and "count" not in dict(limits)]
        elif re.fullmatch(r"\[[A-Z]\w*\]", a_type["line"]) and "count" not in dict(a_type["limits"]): wrong.append(f"{name}: a type alone in brackets with no count: line")
        elif len(a_type["limits"]) > 7 or len(split(a_type["line"], " | ")) > 7: wrong.append(f"{name} has too many lines or choices")
    bare = re.sub(r'"(?:[^"\\]|\\.)*"', '""', text)
    return wrong + [f"a path with two dots, {path}" for path in re.findall(r"\b[A-Za-z_]\w*\.\w+\.\w+", bare)]

# ---------------------------------------------------------------- 3. rules

class Text(str): pass

@functools.lru_cache(None)
def fact_parts(fact):
    """a fact as its left side, its sign and its right side"""
    sign = next(sign for sign in ("is", "<", "<=", ">", ">=", "in") if len(split(fact, f" {sign} ")) == 2)
    left, right = split(fact, f" {sign} "); return left, sign, right

@functools.lru_cache(None)
def term_parts(word):
    """a number or a quoted text as its value; a name, a path, a list or its count as the names in it"""
    if re.fullmatch(NUMBER, word): return "value", int(word)
    if word.startswith('"'): return "value", unquote(word)
    counted = word.endswith("].count"); word = word[:-6] if counted else word
    return "count" if counted else "list" if word.startswith("[") else "one", tuple(word.strip("[]").split("."))

def flat(values): return [item for value in values for item in (value if isinstance(value, list) else [value])]

class File:
    """a file as the values it was read as, and what the rules in language_new.etale say of it. A type with no text:
    has a value for each way to choose its parts from those values, and every rule is run from its own lines. A value
    is its parts by name, with the name of its type under " type", since a part may be named type, and its characters
    under " says" where it was read. `is` asks only what two things say (LANGUAGE.md 4.1). The built-in names
    stand on a line 0 above every file but the language file, and each holds a text."""
    def __init__(self, types, text, is_language):
        self.types, self.text, self.reader, self.read, self.made, self.known, self.texts = types, text, reader(types, text), [], {}, {}, {}
        self.sayings, self.said_by, self.pieces, self.piece_of, self.by_part = {}, {}, {}, {}, {}
        self.file = self.build("Etale_File", 0, len(text))
        if not is_language:
            above = {"start_line": 0, "end_line": 0}; pairs = built_in_names(types); lines = [{" type": "Definition_Line", " says": f"{name}: {definition}", **above, "name": name, "definition": definition} for name, definition in pairs]
            self.file.update(above, end_line=self.file["end_line"]); self.made["Quoted_Text"] = self.made.get("Quoted_Text", []) + [pairs[0][1]]
            self.made["Definition_Line"] = self.made.get("Definition_Line", []) + lines
            self.made["Definition_Group"] = self.made.get("Definition_Group", []) + [{" type": "Definition_Group", " says": "".join(line[" says"] + "\n" for line in lines), **above, "lines": lines, "names": [line["name"] for line in lines]}]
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
        kind, names = term_parts(word)
        if kind == "value": return names
        if names[0] in self.types and "line" in self.types[names[0]] and names[0] != owner: return term_parts(self.types[names[0]]["line"])[1]      # a constant
        value = each if names[0] == "each" else made if names[0] == owner else self.part(made, names[0])
        if kind == "one":
            for name in names[1:]: value = self.part(value, name)
            return value
        value = flat([value])
        for name in names[1:]: value = flat([self.part(one, name) for one in value])
        return len(value) if kind == "count" else value
    def worked_out(self, definition, limits, made, owner):
        calculation = re.fullmatch(r"([\w.]+) ([-+*]) ([\w.]+)", definition)
        if calculation: left, right = (self.term(calculation[side], made, None, owner) for side in (1, 3)); return left + right if calculation[2] == "+" else left - right if calculation[2] == "-" else left * right
        found = self.term(definition, made, None, owner); facts = [fact for word, fact in limits if word == "where"]
        return [each for each in found if all(self.holds(fact, made, each, owner) for fact in facts)] if facts else found
    def in_type(self, value, name):
        """a text is in a type that reads all of it; any other value is in the type it was read as, and in a named type whose facts it has"""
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
    def piece(self, value):
        """a number for each piece of the text, wherever it stands, and for each value made from pieces"""
        if isinstance(value, int): return self.pieces.setdefault(value, len(self.pieces))
        if isinstance(value, list): return self.pieces.setdefault(("list",) + tuple(map(self.piece, value)), len(self.pieces))
        if id(value) not in self.piece_of: self.piece_of[id(value)] = value, self.pieces.setdefault(("made", value[" type"]) + tuple(self.piece(part) for head, part in value.items() if head != " type") if isinstance(value, dict) and " says" not in value else ("read", id(value)), len(self.pieces))
        return self.piece_of[id(value)][1]
    def holds(self, fact, made, each, owner):
        left, sign, right = fact_parts(fact); value = self.term(left, made, each, owner)
        if sign == "in":
            span = re.fullmatch(r"(\d+)\.\.(\d*)", right)
            if span: return int(span[1]) <= value and (not span[2] or value <= int(span[2]))
            return self.says(value) in map(self.says, self.term(right, made, each, owner)) if right.startswith("[") else any(self.in_type(value, word) for word in split(right, " | "))
        other = self.term(right, made, each, owner)
        return self.says(value) == self.says(other) if sign == "is" else value < other if sign == "<" else value <= other if sign == "<=" else value > other if sign == ">" else value >= other
    # the rules
    def values(self, name):
        """every value of a type: those the file was read as, or one for each way to choose the parts of a type with no text:"""
        if name not in self.known:
            a_type = self.types[name]
            if "line" in a_type: self.known[name] = self.made.get(name, []) + [value for word in split(a_type["line"], " | ") if word in self.types for value in self.values(word) if self.in_type(value, name)]
            elif reads_text(self.types, name): self.known[name] = self.made.get(name, [])
            elif not any(name in split(definition, " | ") for _, definition, _ in a_type["items"]): self.known[name] = list(self.chosen(name, {" type": name}, 0))
            else:                                    # a type with a part of its own type: again and again, until nothing new appears
                self.known[name] = found = []; seen = set(); fresh = [None]
                while fresh:
                    self.by_part = {place: values for place, values in self.by_part.items() if name not in split(place[0], " | ")}
                    fresh = [value for value in self.chosen(name, {" type": name}, 0) if self.piece(value) not in seen and not seen.add(self.piece(value))]; found.extend(fresh)
        return self.known[name]
    def candidates(self, head, definition, facts, made, owner):
        """the values a part may have, looked up by its first `is` fact, or its first `in` a list, where it has one"""
        words = split(definition, " | ")
        for left, sign, right in map(fact_parts, facts):
            if sign == "in" and left == head and right.startswith("["): return [value for value in self.term(right, made, None, owner) if any(self.in_type(value, word) for word in words)]
            for this, other in ((left, right), (right, left)) if sign == "is" else ():
                name, _, part = this.partition(".")
                if name != head or other.partition(".")[0] == head: continue
                every = [value for word in words for value in self.values(word)] if (definition, part) not in self.by_part else ()
                if (definition, part) not in self.by_part:
                    self.by_part[definition, part] = values = {}
                    for value in every: values.setdefault(self.says(self.part(value, part) if part else value), []).append(value)
                return self.by_part[definition, part].get(self.says(self.term(other, made, None, owner)), [])
        return [value for word in words for value in self.values(word)]
    def chosen(self, name, made, at):
        items = self.types[name]["items"]
        if at == len(items): yield made; return
        head, definition, limits = items[at]; facts = [fact for word, fact in limits if word == "where"]
        if head in ("impossible", "claim"): yield from self.chosen(name, made, at + 1)
        elif all(word in self.types for word in split(definition, " | ")):
            for value in list(self.candidates(head, definition, facts, made, name)):
                more = {**made, head: value}
                if all(self.holds(fact, more, None, name) for fact in facts): yield from self.chosen(name, more, at + 1)
        else: yield from self.chosen(name, {**made, head: self.worked_out(definition, limits, made, name)}, at + 1)
    def at(self, value):
        """the line a refusal names: that of the first part, in order, that has one (ENGINE.md 5.6)"""
        return value.start_line if isinstance(value, Text) else value["start_line"] if " says" in value else next(filter(None, (self.at(part) for part in value.values() if isinstance(part, (dict, Text)))), None)
    def refusals(self):
        """each line that a rule refuses, with the rule: its type, and its impossible:, claim: or unique: line"""
        found = set()
        for name, a_type in self.types.items():
            lines = [(head, fact) for head, fact, _ in a_type.get("items", ()) if head in ("impossible", "claim")]
            uniques = [(head, field) for head, _, limits in a_type.get("items", ()) for word, field in limits if word == "unique"]
            for value in self.values(name) if lines or uniques else ():
                found |= {(self.at(value), (name, f"{head}: {fact}")) for head, fact in lines if self.holds(fact, value, None, name) != (head == "claim")}
                for head, field in uniques:
                    names = [self.says(self.part(item, field)) for item in value[head]]
                    found |= {(self.at(item), (name, f"unique: {field}")) for place, item in enumerate(value[head]) if names[place] in names[:place]}
        return sorted(found)

def built_in_names(types):
    """the names that Built_In_Name holds, each with its definition, as texts on line 0; Alphabetical has no line yet"""
    def quoted(name): return [text for word in split(types[name]["line"], " | ") for text in ([unquote(word)] if word.startswith('"') else quoted(word))]
    pairs = [(Text(name), Text(types[name]["line"] if name in types else name)) for name in quoted("Built_In_Name")]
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

# ---------------------------------------------------------------- 4. claims on named types

class Values:
    """makes values of an example's types, and says which types a value is in, from the file's own lines"""
    def __init__(self, text): self.types, self.world, self.tests, self.recipes = load(text), {"values": self}, {}, {}
    def value(self, word, owner=None):
        if re.fullmatch(NUMBER, word) or word == "each": return word
        if word.startswith('"'): return repr(unquote(word))
        listed = re.fullmatch(r"\[([\w.]+)\]\.(\w+)", word)
        if listed:
            inner = self.value(listed[1], owner)
            return {"count": f"len({inner})", "first": f"{inner}[0]", "last": f"{inner}[-1]", "max": f"max({inner})", "sum": f"sum({inner})"}[listed[2]]
        if word in self.types: return self.worked_out(self.types[word]["line"])
        first, _, second = word.partition(".")
        if not second: return f"made[{word!r}]"
        return f"each[{second!r}]" if first == "each" else f"made[{second!r}]" if first == owner else f"made[{first!r}][{second!r}]"
    def worked_out(self, definition, owner=None):
        calculation = re.fullmatch(r"([\w.]+) ([-+*/%]) ([\w.]+)", definition)
        if not calculation: return self.value(definition, owner)
        left, sign, right = calculation.groups()
        return f"({self.value(left, owner)} {'//' if sign == '/' else sign} {self.value(right, owner)})"
    def one_of(self, group, item, owner=None):
        if group.startswith("["): return f"({item} in {self.value(group[1:-1], owner)})"
        tests = []
        for word in split(group, " | "):
            span = re.fullmatch(rf"({NUMBER})\.\.({NUMBER})?", word)
            tests.append(f"({span[1]} <= {item}" + (f" <= {span[2]})" if span[2] else ")") if span
                         else f"values.holds({word!r}, {item})" if word in self.types else f"({item} == {self.value(word, owner)})")
        return "(" + " or ".join(tests) + ")"
    def facts(self, facts, owner=None):
        tests = ["True"]
        for fact in facts:
            sign = next(sign for sign in (" not_divisible_by ", " divisible_by ", " is ", " <= ", " >= ", " < ", " > ", " in ") if len(split(fact, sign)) == 2)
            left, right = split(fact, sign); left = self.value(left, owner)
            tests.append(self.one_of(right, left, owner) if sign == " in " else
                         {" is ": "({} == {})", " divisible_by ": "({} % {} == 0)", " not_divisible_by ": "({} % {} != 0)"}.get(sign, "({}" + sign + "{})").format(left, self.value(right, owner)))
        return " and ".join(tests)
    def holds(self, name, value):
        if name not in self.tests:
            a_type = self.types[name]; test = f"isinstance(each, dict) and each['type'] == {name!r}"
            if "line" in a_type: test = self.one_of(a_type["line"], "each") + " and " + self.facts([fact for head, fact in a_type["limits"] if head == "where"])
            self.tests[name] = eval("lambda each: " + test, self.world)
        return self.tests[name](value)
    def make(self, name, **parts):
        """a value with its given parts and its worked-out ones, or None where an impossible: line holds"""
        if name not in self.recipes:
            self.recipes[name] = recipe = []
            for head, definition, limits in self.types[name]["items"]:
                head = head.rstrip("*"); code = None
                if head == "impossible": code = self.facts(split(definition, ", "), name)
                elif head.startswith("text") or head == "claim" or "count" in dict(limits): continue
                elif re.fullmatch(r"\[[a-z][\w.]*\]", definition):
                    code = f"[each for each in {self.value(definition[1:-1], name)} if {self.facts([fact for word, fact in limits if word == 'where'], name)}]"
                elif re.search(r" [-+*/%] |^[a-z]\w*\.\w+$|^\[.*\]\.\w+$", definition): code = self.worked_out(definition, name)
                if code: recipe.append((head, eval("lambda made: " + code, self.world)))
        made = dict(parts, type=name)
        for head, work_out in self.recipes[name]:
            if head == "impossible":
                if work_out(made): return None
            else: made[head] = work_out(made)
        return made

def line_of(text, name, start):
    lines = text.split("\n"); return next(at for at in range(lines.index(name + ":"), len(lines)) if lines[at].strip().startswith(start)) + 1

def every_stop(text, claim_type, stops):
    """the claim that every stop is one of some named types: "holds", or its line and the values that break it"""
    values = Values(text); claim = next(definition for head, definition, _ in values.types[claim_type]["items"] if head == "claim")
    broken = sorted({shown for shown, stop in stops(values) if not any(values.holds(kind, stop) for kind in claim.split(" in ")[1].split(" | "))})
    return (line_of(text, claim_type, "claim:"), broken) if broken else "holds"

def stop_kinds(text): return every_stop(text, "Every_Stop_Has_A_Kind", lambda values: ((minutes, {"type": "Stop", "delay_minutes": minutes}) for minutes in range(121)))

def night_or_day(text):
    def stops(values):
        for hour, minute in itertools.product(range(24), range(60)):
            due = values.make("Time", hour=hour, minute=minute)
            for minutes in range(121): stop = values.make("Stop", station="Oslo", due=due, delay_minutes=minutes); yield stop["arrives"], stop
    return every_stop(text, "Every_Stop_Is_Night_Or_Day", stops)

def february(text):
    values = Values(text); dates = [values.make("Written_Date", year=2023, month=2, day=day) for day in range(1, 32)]
    broken = [date["day"] for date in dates if values.holds("Date", date) and not values.holds("February_Date", date)]
    return (line_of(text, "February_2023", "claim:"), broken) if broken else "holds"

def xor(text):
    values, broken, calls = Values(text), [], []
    every = [values.make("Three_Bits", left=left, right=right, out=out) for left, right, out in itertools.product((0, 1), repeat=3)]
    every = [one for one in every if values.holds("Xor", one)]
    for a, b, c in itertools.product((0, 1), repeat=3):
        made = {"a": a, "b": b, "c": c}
        for head, definition, _ in values.types["Xor_Associativity"]["items"]:
            call = re.fullmatch(r"Xor\(left: (\S+), right: (\S+)\)", definition)
            if not call: continue
            left, right = (eval("lambda made: " + values.value(word, "Xor_Associativity"))(made) for word in call.groups())
            found = [one for one in every if (one["left"], one["right"]) == (left, right)]
            if len(found) != 1: calls.append((line_of(text, "Xor_Associativity", head + ":"), f"left {left}, right {right}: {len(found)} values")); break
            made[head] = found[0]
        else:
            if made["ab_c"]["out"] != made["a_bc"]["out"]: broken.append((a, b, c))
    if calls: return min(calls)
    return (line_of(text, "Xor_Associativity", "claim:"), broken) if broken else "holds"

def keeps_a_stop(text, name):
    values = Values(text)
    return "holds" if any(values.holds(name, {"type": "Stop", "delay_minutes": minutes}) for minutes in range(121)) else (1 + text.split("\n").index(name + ": Stop"), "no value")

# ---------------------------------------------------------------- 5. steps

def step_rule(types, kinds, facts, goal):
    """the rule that gives a step from the facts above it, or None"""
    def given(fact):
        left, _, right = fact.partition(" in ")
        return fact in facts or " | " in right and any(f"{left} in {word}" in facts for word in right.split(" | "))
    left, _, right = goal.partition(" in ")
    if right in types and "line" in types[right]:
        needs = [f"{left} in {types[right]['line']}"] + [fact.replace("each", left) for head, fact in types[right]["limits"] if head == "where"]
        if all(map(given, needs)): return f"{right}, from its parts to the whole"
    listed = re.fullmatch(r"\[(\w+)\.(\w+)\]", right)
    if listed:
        definition, limits = parts_of(types[kinds[listed[1]]])[listed[2]]
        if re.fullmatch(r"\[[a-z]\w*\]", definition):
            needs = [f"{left} in [{listed[1]}.{definition[1:-1]}]"] + [fact.replace(kinds[listed[1]] + ".", listed[1] + ".").replace("each", left) for head, fact in limits if head == "where"]
            if all(map(given, needs)): return f"{listed[2]}, from its parts to the whole"
        if f"{left} is {right}.first" in facts: return "the first item is in the list"
    if left.endswith("].count") and right == "1.." and any(fact.endswith(" in " + left[:-6]) for fact in facts): return "a list with an item in it has a count of 1 or more"
    span = re.fullmatch(r"(\d+)\.\.(\d+)", right)
    if span and any(int(span[1]) <= int(number) <= int(span[2]) for fact in facts for number in re.findall(rf"^{re.escape(left)} is (\d+)$", fact)): return "a number in a range"

def steps(text, claim_type, left_out=None):
    types = load(text); kinds, facts, rules = {}, set(), []
    for head, definition, limits in types[claim_type]["items"]:
        if head != "claim": kinds[head] = definition; facts |= {f"{head} in {definition}"} | {fact for word, fact in limits if word == "where"}; continue
        for number, goal in enumerate([fact for word, fact in limits if word == "step"] + [definition]):
            if number == left_out: continue
            rules.append((goal, step_rule(types, kinds, facts, goal)))
            if rules[-1][1]: facts.add(goal)
    return rules

# ---------------------------------------------------------------- 6. rows

# the row of LANGUAGE.md 4.3, by how it starts, for each type of language_new.etale that is a form
ROWS = {"Definition_Line": "a one-line name", "Name_Line": "a type's parts", "Star": "a type's parts", "Number": "a one-line name", "Range": "a range", "Choice": "a choice", "Quoted_Text": "followed by",
        "List_With_Operation": "`.count`", "Calculation": "a calculation", "Call": "a call", "Count_Limit": "a list with", "Length_Limit": "`text_length:`", "Compared_Limit": "`compared_by:", "Unique_Limit": "`unique:",
        "Order_Limit": "`ordered_by:", "In_Limit": "`in: ", "First_Limit": "a loop", "Then_Limit": "a loop", "Until_Limit": "`until:`", "Claim_Step": "`claim:`", "Claimed_Fact": "`claim:`", "Text_Line": "`text:`",
        "Impossible_Fact": "`impossible:`"}
BY_THE_LINE = {"Where_Limit", "Path", "Field", "Bracketed_List", "In_Fact", "Plain_Fact"}      # rows_used gives each of these one of several rows
# types that only hold other types, so the forms are inside them
HOLDERS = set("Written_Name Owner_Name Named_Value Decimal_Number Unsigned_Number Negative_Number Closed_Range Open_Range Bracket_Entry Further_Bracket_Entry Value Choice_Item Further_Choice Fact_Sign Group Fact "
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
        if name == "Where_Limit": row = "a filter" if ": [" in above else "a type's facts" if above else "a named type"
        elif name == "Path": row = "the number of the line" if words.endswith((".start_line", ".end_line")) else "a path"
        elif name == "Field" and re.search(rf"(?<![\w.]){next(lines[at][:-1] for at in range(line - 1, -1, -1) if lines[at][:1].isalpha())}(?!\w)", words): row = "an earlier item by its number"
        elif name == "Field": row = "a type's parts" if re.fullmatch(r"\w+\*?: ([A-Z]\w*|\[[A-Z]\w*\])", words) else "a one-line name"
        elif name == "Bracketed_List": row = "a list used" if re.match(r"\[[a-z]", words) and not re.match(r"\s*text\w*:", lines[line - 1]) else "followed by"
        elif name == "In_Fact": row = "`in` a list" if split(words, " in ")[1].startswith("[") else "`in` a choice"
        elif name == "Plain_Fact": row = "a count of 0" if words.endswith(".count is 0") else "`is`" if len(split(words, " is ")) == 2 else "`not_divisible_by`" if " not_divisible_by " in words else "a calculation"
        elif name in HOLDERS or list(types).index(name) < list(types).index("Written_Name"): continue
        else: row = ROWS.get(name)
        used.setdefault(line, set()).add(row or f"no row for {name}")
    return used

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
USED_BELOW = ("Every_Use_Defined", "claim: name_use in Built_In_Use | First_Block_Use | Later_Block_Use | Same_Block_Use")
PART_TWICE, BLOCK_TWICE = ("Type", "unique: name"), ("Name_Given_Twice", "impossible: line_above.name is line.name")
OTHER_TYPE, OWN_PART = ("Path_Through_Another_Type", "impossible: block.end_line < path_use.line_number"), ("Own_Part_In_A_Filter", "impossible: [item.lists].count in 1..")
NO_CLAIM, PART_THERE = ("Cited_By_A_Call", "impossible: [claims].count is 0"), ("Every_Part_Is_There", "claim: part_looked_up in Part_There | Line_Number_There")
NOT_ASKED, LEFT_OUT = ("Input_Not_Asked_For", "impossible: [asked].count is 0"), ("Input_Left_Out", "impossible: asked_count > input_count")
FIRST_AGAIN, FURTHER_AGAIN = ("Call", "impossible: input.field in [more_inputs.field]"), ("Call", "unique: field")
PART_CALLED = ("Call_To_A_Part", "impossible: call.type is name_use.use")
EACH, PREVIOUS = ("Each_Out_Of_Place", "impossible: place.start_line is word.start_line"), ("Previous_Out_Of_Place", "impossible: place.start_line is word.start_line")
OWN_ALONE, OWN_PATH = ("Own_Name_Alone", "impossible: place.start_line is own_name.start_line"), ("Own_Path", "impossible: place.start_line is path_use.line_number")
OWN_EARLY, OWN_LOOP = ("Own_Path", "impossible: item.end_line >= path_use.line_number"), ("List_In_Its_Own_Loop", "impossible: list_line.name is name_use.use_name")
OWN_STARRED, OWN_CLAIM, OWN_TEXT, NOT_FURTHER_UP = (("Part_Of_Its_Own_Type", f"impossible: {fact}") for fact in ("[own_type.starred].count in 1..", "[own_type.claims].count in 1..", "[own_type.texts].count in 1..", "[further_up].count is 0"))
TWO_COUNTS, MORE_FIRSTS, MORE_UNTILS = (("Limits_By_Kind", f"impossible: {fact}") for fact in ("[counts].count > 1", "[firsts].count > [counts].count", "[untils].count > [firsts].count"))
OTHER_THENS = ("Limits_By_Kind", "claim: [thens].count is [firsts].count")
NO_SOURCE, STAR_NOT_GIVEN = ("Every_Part_Has_A_Source", "claim: part_source in Read_Part | Worked_Out_Part | Used_List_Part | Loop_Part | Copied_Part"), ("Star_Nobody_Gives", "impossible: [stars].count in 1..")
NO_TEXT, CALL_NOT_READ = ("Entry_With_No_Text", "impossible: [types_with_no_text].count in 1.."), ("Called_But_Not_Read", "impossible: [texts].count in 1..")
LOOP_NOT_READ, OTHER_ITEMS = ("Loop_But_Not_Read", "impossible: [texts].count in 1.."), ("Every_Loop_Makes_Its_Items", "claim: call.type is list.entry")
A_TYPE, AN_ORDER = ("Type_For_A_Value", "impossible: type_above.start_line < use_line"), ("Order_For_A_Value", 'impossible: name.name is "Alphabetical"')
STAR_IN_A_TEXT, NAMED_NOT_READ = ("Star_In_A_Text", "impossible: [stars].count in 1.."), ("Named_But_Not_Read", "impossible: [texts].count in 1..")
READ_TWICE, READ_AGAIN = ("Read_Twice", "impossible: part_source.part_name in [part_source.further_entries]"), ("Read_Again", "impossible: [read_here].count > 1")
NO_PLACE, NO_LIMIT_PLACE = ("Every_Line_Has_Its_Place", "claim: under in Of_A_List | Of_A_Used_List | Of_A_Part | Of_A_Value | Of_A_Text | Of_A_Claim"), ("Every_Limit_Has_Its_Place", "claim: under in Of_A_Text_Type | Of_A_Range | Of_A_Case")
COUNTED_RUN, COUNTED_TEXT, COUNTED_PART = ("Counted_List", "impossible: [more_entries].count in 1.."), ("Counted_List", "impossible: entry in Path | Quoted_Text"), ("Counted_Part", "impossible: use.start_line is entry.start_line")
PATH_IN_TEXT, STAR_ON_A_VALUE = ("Path_In_A_Text", "impossible: place.start_line is path.start_line"), ("Starred_Part", "claim: part in Named_Part")
CLAIM_READ, CLAIM_CALLED, TWO_CLAIMS = (("Claim_In_Another_Type", f"impossible: {fact}") for fact in ("[own_type.texts].count in 1..", "[own_type.starred].count in 1..", "[own_type.claims].count > 1"))
LEG_FIRST, LEG_THEN = "    first: Leg(from: start, network: network)\n", "    then: Leg(from: previous.to, network: network)\n"
RULE_MISTAKES = [
    (USED_BELOW, "xor", 28, swap("  ab: Xor(left: a, right: b)\n  ab_c: Xor(left: ab.out, right: c)\n", "  ab_c: Xor(left: ab.out, right: c)\n  ab: Xor(left: a, right: b)\n")),
    (USED_BELOW, "xor", 28, swap("ab: Xor(left: a, right: b)", "ab: Xor(left: a, right: left)")),
    (USED_BELOW, "xor", 25, swap("  a: Bit\n", "  a: Bits\n")),
    (USED_BELOW, "bank_account", 7, swap("balance_after: balance_before + amount", "balance_after: balance_after + amount")),
    (USED_BELOW, "bank_account", 12, move_below("Starting_Balance", "Bank_Account")),
    (USED_BELOW, "timetable", 4, swap("Day_Start_Hour: 6\nDay_Starts: Day_Start_Hour * Minutes_Per_Hour\n", "Day_Starts: Day_Start_Hour * Minutes_Per_Hour\nDay_Start_Hour: 6\n")),
    (USED_BELOW, "dates", 36, move_below("Leap_Year", "Date:")),
    (USED_BELOW, "dates", 23, swap('text: [year, "-", month, "-", day]', 'text: [year, "-", month, "-", day, days]')),
    (USED_BELOW, "dates", 42, swap("February_Date | Leap_Day\n", "February_Date | Leap_Days\n")),
    (USED_BELOW, "train", 89, swap("    step: stop.delay_minutes in 10..120\n", "    step: stops.delay_minutes in 10..120\n")),
    (USED_BELOW, "train", 62, swap("where: each.delay_minutes > Train.max_delay_minutes", "where: delay_minutes > Train.max_delay_minutes")),
    (USED_BELOW, "trip", 34, swap("first: Leg(", "first: Legs(")),
    (USED_BELOW, "binary_conversion", 34, move_below("Result_Not_Bigger", "Next_Division_Fits")),
    (PART_TWICE, "train", 34, swap("  due: Time\n", "  due: Time\n  station: Station_Name\n")),
    (PART_TWICE, "dates", 24, swap("  text_european: [", "  text: [")),
    (BLOCK_TWICE, "train", 9, swap("Minute: 0..59\n  text_length: 2\n\n", "Minute: 0..59\n  text_length: 2\n\nHour: 1..12\n  text_length: 2\n\n")),
    (BLOCK_TWICE, "timetable", 3, swap("Hours_Per_Day: 24\n", "Hours_Per_Day: 24\nHours_Per_Day: 12\n")),
    (BLOCK_TWICE, "train", 13, swap("  minutes_since_midnight: ", "  Minutes_Per_Hour: ")),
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
    (PART_THERE, "dates", 46, swap("where: date.year is 2023", "where: date.text_european is 2023")),
    (PART_THERE, "binary_conversion", 18, swap("[divisions.left_over]", "[number_to_convert.left_over]")),
    (PART_THERE, "timetable", 65, swap("    unique: station\n    ordered_by: due", "    unique: line\n    ordered_by: due")),
    (PART_THERE, "timetable", 66, swap("ordered_by: due.minutes_since_midnight", "ordered_by: due.hours")),
    (PART_THERE, "language_new", "  fields_above: [block.named_lines]", swap("  fields_above: [own_type.named_lines]", "  fields_above: [block.named_lines]")),
    (LEFT_OUT, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start)")),
    (NOT_ASKED, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start, network: network, to: start)")),
    (NOT_ASKED, "trip", 35, swap("then: Leg(", "then: Station_Name(")),
    (NOT_ASKED, "binary_conversion", 44, swap("step: Result_Not_Bigger(division: before)", "step: Result_Not_Bigger(divided_by: before)")),
    (LEFT_OUT, "binary_conversion", 52, lambda text: text + "    step: Next_Division_Fits(binary: binary)\n"),
    (FIRST_AGAIN, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start, from: start, network: network)")),
    (FIRST_AGAIN, "xor", 28, swap("ab: Xor(left: a, right: b)", "ab: Xor(left: a, left: b)")),
    (FURTHER_AGAIN, "trip", 34, swap("first: Leg(from: start, network: network)", "first: Leg(from: start, network: network, network: network)")),
    (PART_CALLED, "xor", 29, swap("ab_c: Xor(left: ab.out", "ab_c: ab(left: ab.out")),
    (EACH, "trip", 35, swap("then: Leg(from: previous.to", "then: Leg(from: each.to")),
    (EACH, "dates", 46, swap("where: date.year is 2023", "where: each.year is 2023")),
    (EACH, "train", 74, swap("  stop: Stop\n    where: stop in [train.stops]\n    where: stop.delay_minutes in 10..120\n", "  stop: Stop\n    where: each in Train\n    where: stop.delay_minutes in 10..120\n")),
    (EACH, "timetable", 69, swap("most_delay: [stops.delay_minutes].max", "most_delay: [each.delay_minutes].max")),
    (PREVIOUS, "trip", 34, swap("first: Leg(from: start", "first: Leg(from: previous.to")),
    (PREVIOUS, "trip", 24, swap("where: each.from is Leg.from", "where: previous.from is Leg.from")),
    (OWN_PATH, "train", 63, swap("impossible: [too_late_stops].count in 1..", "impossible: [Train.too_late_stops].count in 1..")),
    (OWN_ALONE, "train", 41, swap("where: each.delay_minutes in 2..9", "where: each in Late_Stop")),
    (OWN_ALONE, "train", 62, swap("where: each.delay_minutes > Train.max_delay_minutes", "where: each is Train")),
    (OWN_ALONE, "binary_conversion", 28, swap("step: division.result <= division.number_without_left_over", "step: Result_Not_Bigger(division: division)")),
    (OWN_ALONE, "language_new", "  impossible: name in Written_Name", swap("Written_Name:\n  name: Name\n", "Written_Name:\n  name: Name\n  impossible: name in Written_Name\n")),
    (OWN_EARLY, "train", 60, swap("where: each in Late_Stop | Very_Late_Stop", "where: [Train.late_stops].count is 0")),
    (OWN_EARLY, "train", 60, swap("where: each in Late_Stop | Very_Late_Stop", "where: each in [Train.late_stops]")),
    (OWN_EARLY, "train", 60, swap("where: each in Late_Stop | Very_Late_Stop", "where: each in [Train.too_late_stops]")),
    (OWN_LOOP, "binary_conversion", 17, swap("until: previous.result is 0", "until: [divisions].count is 5")),
    (OWN_EARLY, "trip", 24, lambda text: swap("    where: each.to is Leg.to\n", "    where: each.to is Leg.to\n  to: Station_Name\n")(swap("  network*: Network\n  to: Station_Name\n", "  network*: Network\n")(text))),
    (OWN_TEXT, "train", 35, lambda text: swap('" +", delay_minutes, Newline]', '" +", delay_minutes, Newline, next_stop]')(swap("  delay_minutes: Delay_Minutes\n", "  delay_minutes: Delay_Minutes\n  next_stop: Stop\n    where: next_stop.delay_minutes < delay_minutes\n")(text))),
    (OWN_STARRED, "binary_conversion", 7, swap("  divided_by*: Positive_Number\n", "  divided_by*: Positive_Number\n  before: Division\n    where: before.number < number\n")),
    (OWN_CLAIM, "binary_conversion", 33, swap("First_Division_Fits:\n  binary: Binary_Conversion\n", "First_Division_Fits:\n  binary: Binary_Conversion\n  number: binary.number_to_convert\n  other: First_Division_Fits\n    where: other.number < number\n")),
    (NOT_FURTHER_UP, "language_new", "  next: Holds_Itself | Holds_A_Word | Holds", swap("    where: next.line_number < use.line_number\n", "")),
    (NOT_FURTHER_UP, "language_new", "  next: Holds_Itself | Holds_A_Word | Holds", swap("where: next.line_number < use.line_number", "where: next.line_number <= use.line_number")),
    (NO_SOURCE, "train", 35, swap("  delay_minutes: Delay_Minutes\n", "  delay_minutes: Delay_Minutes\n  other: Station_Name\n")),
    (NO_SOURCE, "train", 34, swap('" +", delay_minutes, Newline]', '" +", Newline]')),
    (NO_SOURCE, "train", 57, swap(", max_delay_minutes, Newline, stops]", ", max_delay_minutes, Newline]")),
    (STAR_NOT_GIVEN, "trip", 32, swap(LEG_FIRST + LEG_THEN, "")),
    (OTHER_THENS, "trip", 32, swap(LEG_THEN, "")),
    (OTHER_THENS, "trip", 32, swap(LEG_THEN, LEG_THEN * 2)),
    (MORE_FIRSTS, "trip", 32, swap(LEG_FIRST + LEG_THEN, (LEG_FIRST + LEG_THEN) * 2)),
    (MORE_UNTILS, "binary_conversion", 13, swap("    until: previous.result is 0\n", "    until: previous.result is 0\n" * 2)),
    (NO_TEXT, "binary_conversion", 19, swap("[divisions.left_over]\n", "[divisions.left_over]\n  text: [divisions]\n")),
    (CALL_NOT_READ, "trip", 36, swap(LEG_THEN, LEG_THEN + "  last_leg: Leg(from: start, network: network)\n")),
    (LOOP_NOT_READ, "trip", 36, swap(LEG_THEN, LEG_THEN + "  more_legs: [Leg]\n    count: 1..9\n" + LEG_FIRST + LEG_THEN + "    until: previous.to is start\n")),
    (OTHER_ITEMS, "bank_account", 21, lambda text: swap("first: Transaction(", "first: Payment(")(swap("Starting_Balance: 0..1000000\n", "Starting_Balance: 0..1000000\n\nPayment:\n  balance_before*: Balance\n  text: [\"paid\", Newline]\n")(text))),
    (A_TYPE, "trip", 34, swap("first: Leg(from: start", "first: Leg(from: Station_Name")),
    (A_TYPE, "trip", 36, lambda text: swap("first: Leg(from: start", "first: Leg(from: Place")(swap("\nTrip:\n", "\nPlace: Station_Name\n\nTrip:\n")(text))),
    (A_TYPE, "train", 63, swap("  impossible: [too_late_stops]", "  others: [stops, Stop]\n  impossible: [too_late_stops]")),
    (A_TYPE, "train", 63, swap("  impossible: [too_late_stops]", "  others: [Stop].count\n  impossible: [too_late_stops]")),
    (A_TYPE, "timetable", 5, swap("Day_Start_Hour * Minutes_Per_Hour", "Digit * Minutes_Per_Hour")),
    (A_TYPE, "train", 63, swap("impossible: [too_late_stops].count in 1..", "impossible: Stop in [too_late_stops]")),
    (A_TYPE, "train", 63, swap("impossible: [too_late_stops].count in 1..", "impossible: kind is Train_Kind")),
    (AN_ORDER, "trip", 34, swap("first: Leg(from: start", "first: Leg(from: Alphabetical")),
    (STAR_IN_A_TEXT, "trip", 29, swap("\nTrip:\n", "\nTwo_Legs: [Leg, Leg]\n\nTrip:\n")),
    (STAR_IN_A_TEXT, "trip", 36, swap("Newline, legs]", "Newline, legs, Leg]")),
    (NAMED_NOT_READ, "trip", 29, swap("\nTrip:\n", "\nFirst_Leg: Leg(from: Newline, network: Newline)\n\nTrip:\n")),
    (LEFT_OUT, "trip", 29, swap("\nTrip:\n", "\nFirst_Leg: Leg(from: Newline)\n\nTrip:\n")),
    (READ_TWICE, "trip", 10, swap('text: [from, " > ", to, Newline]', 'text: [from, " > ", to, " > ", from, Newline]')),
    (READ_AGAIN, "trip", 11, swap('text: [from, " > ", to, Newline]', 'text: [from, " > ", to, " > ", to, Newline]')),
    (NO_PLACE, "bank_account", 8, swap("balance_before + amount\n", "balance_before + amount\n    count: 2\n")),
    (NO_PLACE, "bank_account", 8, swap("balance_before + amount\n", "balance_before + amount\n    where: balance_after >= 0\n")),
    (NO_PLACE, "train", 35, swap("  delay_minutes: Delay_Minutes\n", "  delay_minutes: Delay_Minutes\n    in: 0..60\n")),
    (TWO_COUNTS, "train", 57, swap("    count: 1..\n", "    count: 1..\n    count: 5\n")),
    (NO_PLACE, "train", 59, swap("    count: 1..\n", "    count: 1..\n    where: each in Late_Stop\n")),
    (NO_PLACE, "train", 64, swap("[too_late_stops].count in 1..\n", "[too_late_stops].count in 1..\n    step: kind is \"fast\"\n")),
    (NO_LIMIT_PLACE, "train", 30, swap("Delay_Minutes: 0..120\n", "Delay_Minutes: 0..120\n  where: each < 60\n")),
    (NO_LIMIT_PLACE, "train", 32, swap("\nStop:\n", "\nSmall_Number: 0 | 1\n  text_length: 1\n\nStop:\n")),
    (COUNTED_RUN, "trip", 8, swap("Station_Name: [Letter, Name_Characters]\n", "Station_Name: [Letter, Name_Characters]\n  count: 2\n")),
    (COUNTED_TEXT, "trip", 5, swap("Name_Characters: [Name_Character]", 'Name_Characters: ["a"]')),
    (COUNTED_PART, "binary_conversion", 20, swap("[divisions.left_over]\n", "[divisions.left_over]\n  first_two: [divisions]\n    count: 2\n")),
    (PATH_IN_TEXT, "train", 35, swap('" +", delay_minutes, Newline]', '" +", delay_minutes, due.hour, Newline]')),
    (STAR_ON_A_VALUE, "bank_account", 5, swap("  balance_before*: Balance\n", "  balance_before*: 5\n")),
    (CLAIM_READ, "train", 46, swap("Late_Stop | Very_Late_Stop\n\nTrain_Kind", "Late_Stop | Very_Late_Stop\n  text: [stop]\n\nTrain_Kind")),
    (CLAIM_CALLED, "train", 46, swap("  stop: Stop\n  claim:", "  stop*: Stop\n  claim:")),
    (TWO_CLAIMS, "xor", 24, swap("  claim: ab_c.out is a_bc.out\n", "  claim: ab_c.out is a_bc.out\n" * 2)),
    (("Field", "impossible: name in Reserved_Word"), "train", 13, swap("  minutes_since_midnight: ", "  count: ")),
    (("Field", "impossible: name in Text_Name"), "train", 13, swap("  minutes_since_midnight: ", "  text_minutes: ")),
    (("Name_Line", "impossible: name in Reserved_Word"), "dates", 44, swap("February_2023:", "claim:")),
    (("Definition_Line", "impossible: name in Reserved_Word"), "train", 51, swap("Max_Delay_Minutes: 10", "max: 10")),
    (("Owner_Name", "impossible: name in Reserved_Word"), "train", 62, swap("> Train.max_delay_minutes", "> last.max_delay_minutes")),
    (("Written_Name", "impossible: name in Reserved_Word"), "train", 48, swap("Late_Stop | Very_Late_Stop\n\n", "Late_Stop | last\n\n")),
]
UNREAD_MISTAKES = [("timetable", 27, swap("compared_by: Alphabetical", "compared_by: Numerical"))]
CLAIM_MISTAKES = [
    ("train", 48, stop_kinds, swap("each.delay_minutes in 2..9", "each.delay_minutes in 3..9")),
    ("train", 43, lambda text: keeps_a_stop(text, "Very_Late_Stop"), swap("Very_Late_Stop: Stop\n  where: each.delay_minutes in 10..120", "Very_Late_Stop: Stop\n  where: each.delay_minutes in 121..130")),
    ("timetable", 56, night_or_day, swap("each.arrives >= Day_Starts", "each.arrives > Day_Starts")),
    ("dates", 47, february, swap("  where: each.year in Leap_Year\n", "")),
    ("xor", 32, xor, swap("  where: each.right is 1\n  where: each.out is 1\n", "  where: each.right is 1\n  where: each.out is 0\n")),
    ("xor", 28, xor, swap("Same_Bits | Only_Left | Only_Right", "Same_Bits | Only_Left")),
    ("xor", 27, xor, swap("  where: each.right is 0\n", "")),
]

# a file to be accepted: types that share names, a block named as a part above it, lists filtered by type, a call given a line
# number, and a claim that is cited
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

shelf: "wood" | "glass"

Table:
  height: Size
  board: shelf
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
'''

NOT_READ = "it does not read", ""

def refusals(grammar, text, is_language=False):
    """every line of a file that is refused, with the rule of language_new.etale that refuses it"""
    return File(grammar, text, is_language).refusals() if ways(grammar, text) == 1 else [(unread_line(grammar, text), NOT_READ)]

def shown(found): return sorted({(line, rule[0]) for line, rule in found})

def rule_lines(grammar):
    return [(name, f"{word}: {fact}") for name, a_type in grammar.items() for head, definition, limits in a_type.get("items", ())
            for word, fact in [(head, definition)] + limits if word in ("impossible", "claim", "unique")]

def without(language, rule):
    """language_new.etale with one rule's line left out"""
    lines = language.split("\n"); at = lines.index(rule[0] + ":"); del lines[next(place for place in range(at, len(lines)) if lines[place].strip() == rule[1])]
    return load("\n".join(lines))

def only_by(language, rule, text, found):
    """whether nothing but this rule refuses a file. Where the file does not read, that is whether it reads with the rule's line left out"""
    return ways(without(language, rule), text) > 0 if found[0][1] == NOT_READ else all(by == rule for _, by in found)

def main(repo, *files):
    grammar_file = os.path.join(repo, "language_new.etale"); language = open(grammar_file).read(); grammar = load(language); failed = 0
    of_the_language = files[:1] == ("--language",); files = files[of_the_language:]
    def say(good, *words):
        nonlocal failed; failed += not good; print("ok   " if good else "WRONG", *words)
    rows = table(open(os.path.join(repo, "LANGUAGE.md")).read()); seen = {}
    for path in files or [path for folder in ("examples", "programs") for path in sorted(glob.glob(os.path.join(repo, folder, "*.etale")))] + [grammar_file]:
        text = open(path).read(); count = ways(grammar, text); wrong = layout(text); is_language = of_the_language or os.path.samefile(path, grammar_file)
        file = File(grammar, text, is_language) if count == 1 else None; broken = shown(file.refusals() if file else refusals(grammar, text)); used = rows_used(grammar, text, file.read) if file else {}
        for line in used: seen.setdefault(os.path.basename(os.path.dirname(path)) == "examples", set()).update(used[line])
        bare = [line for line, words in enumerate(text.split("\n"), 1) if words and count == 1 and not any(name.startswith(row) and good == "yes" for row in used.get(line, ()) for name, good in rows)]
        no_row = sorted({row for line in used for row in used[line] if not any(name.startswith(row) for name, _ in rows)})
        say(count == 1 and not wrong and not broken and not bare and not no_row, os.path.basename(path), "| ways it reads:", count, "| layout:", wrong or "kept", "| refused:", broken or "nowhere", "| forms or lines with no row:", no_row + bare or "none")
    if not files:
        say(all(good == "yes" for _, good in rows), "every row of LANGUAGE.md 4.3 says it is geometric:", len(rows), "rows")
        unplaced = [name for name in list(grammar)[list(grammar).index("Written_Name"):] if name in read_by(grammar, "Etale_File") and name not in ROWS and name not in HOLDERS | BY_THE_LINE]
        say(not unplaced, "types of language_new.etale that are not yet given a row or said to hold others:", unplaced or "none")
        print("     rows no example uses:", [name for name, _ in rows if not any(name.startswith(row) for row in seen[True])] or "none")
        example = lambda name: language if name == "language_new" else open(os.path.join(repo, "examples", name + ".etale")).read()
        found = shown(refusals(grammar, ACCEPTED)); say(not found, "the file made to be right | refused:", found or "nowhere")
        only = set()
        for rule, name, line, change in RULE_MISTAKES:
            text = change(example(name)); line = line if isinstance(line, int) else 1 + text.split("\n").index(line); found = refusals(grammar, text, name == "language_new")
            if rule not in only and found and only_by(language, rule, text, found): only.add(rule)
            say({at for at, _ in found} == {line} and (found[0][1] == NOT_READ or any(by[0] == rule[0] for _, by in found)), f"a mistake in {name}, to be refused at {line} by {rule[0]}, {rule[1]}:", shown(found))
        for name, line, change in UNREAD_MISTAKES: found = refusals(grammar, change(example(name))); say(found == [(line, NOT_READ)], f"a mistake in {name}, not to read at {line}:", shown(found))
        missing = [rule for rule in rule_lines(grammar) if rule not in only]
        say(not missing, "rules of language_new.etale with no mistake here that nothing else refuses:", missing or "none", "of", len(rule_lines(grammar)))
        for name, claim in (("train", stop_kinds), ("timetable", night_or_day), ("dates", february), ("xor", xor)): say(claim(example(name)) == "holds", f"the claim in {name}:", claim(example(name)))
        for name, line, claim, change in CLAIM_MISTAKES:
            found = claim(change(example(name))); say(found[0] == line, f"a mistake in {name}, to be refused at {line}:", found)
        for claim_type in ("Very_Late_Refund", "Late_Start_Refund"):
            text = example("train"); rules = steps(text, claim_type)
            say(all(rule for goal, rule in rules), claim_type, "| every step follows")
            say(all(any(not rule for goal, rule in steps(text, claim_type, number)) for number in range(len(rules) - 1)), claim_type, "| with any one step left out, something does not follow")
    print("every check passed" if not failed else f"{failed} went wrong"); return 1 if failed else 0

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
