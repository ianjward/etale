#!/usr/bin/env python3
"""A local model spends the night trying to get wrong Etale files past the checks.

  python3 checks/etale-overnight.py            with the model's server at http://localhost:8080
  python3 checks/etale-overnight.py SERVER     with it at another address

It needs only Python (3.8 or later) and a server that takes OpenAI chat requests, as Strata,
llama-server, vLLM, SGLang, LM Studio and Ollama do. It never changes the repo, and it keeps its
reports in the folder etale-overnight in the person's home folder.

1. It takes a passage of LANGUAGE.md, sections 3.2 to 3.9, the one tried least so far, and asks the
   model for up to five changes to the repo's files that break it.
2. It makes each changed file and runs checks/etale-checks.py on it. A file that does not read, or is
   refused, is only counted, and the model hears of it when the passage comes up again.
3. It shows the model each file that gets through, in a new chat, beside the untouched one: which of
   the two breaks LANGUAGE.md? An answer counts only when it quotes words that LANGUAGE.md has. A file
   goes into the report when two answers, of three at most, name it.
4. It writes report.md again after every step, so the night can be stopped at any time. Started again
   on the same commit, it goes on from there.

If the server asks for a key, put it in the environment as SERVER_KEY. If the machine goes to sleep when
nobody uses it, start this with `systemd-inhibit --what=idle:sleep` in front.

Nothing rests on what the model says, as nothing rests on the test engine. A Claude chat reads the
report, checks each entry against LANGUAGE.md, and brings the person only the real questions. The model
is never told of the holes that are known already (OPEN.md 7.17). The report counts which of them it
found by itself, which says whether it is worth another night.
"""
import argparse, ast, collections, concurrent.futures, datetime, difflib, glob, hashlib, json, os, random, re
import signal, subprocess, sys, tempfile, threading, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = os.path.join(HERE, "etale-checks.py")
CORES = threading.BoundedSemaphore(os.cpu_count() or 1)
SECTIONS = ["3.7", "3.4", "3.3", "3.6", "3.8", "3.9", "3.2", "3.5"]      # in this order, so a short night tries meaning and names first
CHANGES_AT_ONCE = 5
ANSWERS_THAT_AGREE, ANSWERS_AT_MOST = 2, 3
ANSWERS_PER_ATTACK = 2       # at most this many second looks for each time the model attacks, so a slow machine still gets round
FILES_PER_SHAPE = 2          # of the files changed in the same way, how many the model is asked about
SHAPES_PER_PASSAGE = 4       # once a passage has this many in the report, its other files are left alone
WORDS_IN_A_ROW = 5           # what a quote has to share with LANGUAGE.md
CHECK_SECONDS, ANSWER_SECONDS = 120, 3600

class Trouble(Exception): pass

def say(*words):
    """print, but never stop the night because the terminal it was started in is gone"""
    try: print(*words, flush=True)
    except (OSError, ValueError): pass

# ---------------------------------------------------------------- LANGUAGE.md, a passage at a time

Passage = collections.namedtuple("Passage", "line section under text")

def passages(guide):
    """each bullet and paragraph of sections 3.2 to 3.9, with its line, and the lines that lead up to it"""
    found, section, heading, title, lead, current, blank = [], None, "", "", "", None, False
    for number, line in enumerate(guide.split("\n"), 1):
        begins = re.match(r"#+ (\S+)", line)
        if begins or line == "How refusals are reported:":
            section, heading, current = begins.group(1) if begins else None, line.strip("# "), None; title = heading; continue
        if section not in SECTIONS: continue
        if not line.strip(): blank = True; continue
        bullet = re.match(r"( *)- ", line)
        if bullet or current is None or blank and not line.startswith(" "):
            if not bullet: title = heading                                    # a paragraph of its own
            elif current and not current["bullet"]: title = heading + "\n" + "\n".join(current["lines"])
            inner = bool(bullet and bullet.group(1))
            current = {"line": number, "section": section, "under": title + "\n" + lead if inner else title, "lines": [line], "bullet": bool(bullet), "inner": inner}
            found.append(current)
        else: current["lines"].append(line)
        if not current["inner"]: lead = "\n".join(current["lines"])
        blank = False
    return [Passage(one["line"], one["section"], one["under"], "\n".join(one["lines"])) for one in found if not one["lines"][-1].endswith(":")]

def many(number, what): return f"{number} {what}{'s' * (number != 1)}"

def short(text, length=100):
    text = " ".join(text.lstrip(" -").split())
    return text if len(text) <= length else text[:length].rsplit(" ", 1)[0] + " ..."

# ---------------------------------------------------------------- changes to a file

def changes_in(reply):
    """the changes in a reply, each its file, the lines to replace, the lines to put there, and why"""
    found, part = [], None
    for line in reply.replace("\r", "").split("\n"):
        if re.fullmatch(r"\s*```\w*\s*", line): continue
        head = re.match(r"[\s#>*_`-]*(?:\d+[.)]\s*)?[*_`]*(FILE|OLD|NEW|WHY|END)\b[*_`]*(?::[*_`]*(.*))?$", line)
        if not head:
            if part and found: found[-1][part].append(line.rstrip())
            continue
        word, rest = head.group(1), (head.group(2) or "").rstrip()
        if word == "FILE":
            name = re.sub(r"\.etale$", "", os.path.basename(rest.strip(" *`\"'")))
            found.append({"file": name, "old": [], "new": [], "why": []}); part = None
        elif word == "END": part = None
        else:
            part = word.lower()
            if rest.strip() and found: found[-1][part].append(rest[1:] if rest.startswith(" ") else rest)
    for one in found:
        for part in ("old", "new"):
            while one[part] and not one[part][0].strip(): one[part].pop(0)
            while one[part] and not one[part][-1].strip(): one[part].pop()
        one["why"] = " ".join(" ".join(one["why"]).split())
    return [one for one in found if one["old"] and one["old"] != one["new"]]

def indentation(line): return len(line) - len(line.lstrip(" "))

def changed(text, old, new):
    """a file with a run of its lines replaced, or None when that run is not in it exactly once"""
    lines, bare = text.rstrip("\n").split("\n"), [line.strip() for line in old]
    places = [at for at in range(len(lines) - len(old) + 1) if [line.strip() for line in lines[at:at + len(old)]] == bare]
    exact = [at for at in places if lines[at:at + len(old)] == old]
    if len(exact or places) != 1: return None
    at = (exact or places)[0]; there = lines[at:at + len(old)]
    more = 0 if new and indentation(new[0]) == indentation(there[0]) else indentation(there[0]) - indentation(old[0])
    lost = len(set(map(indentation, old + new))) == 1 and len(set(map(indentation, there))) > 1      # a model may drop all indentation
    def placed(number, line):
        if not line.strip(): return ""
        like = [one for one in there if one.strip() == line.strip()] or [one for one in there if one.strip().split(":")[0] == line.strip().split(":")[0]] + [there[min(number, len(there) - 1)]]
        return " " * (indentation(like[0]) if lost else max(0, indentation(line) + more)) + line.strip()
    made = [placed(number, line) for number, line in enumerate(new)]
    text_made = "\n".join(lines[:at] + made + lines[at + len(old):]).rstrip("\n") + "\n"
    return None if text_made == text else text_made

def lines_that_differ(before, after, around=0):
    return [line for line in difflib.unified_diff(before.split("\n"), after.split("\n"), lineterm="", n=around)][2:]

def shape(before, after, words):
    """what kind of change it is: the lines put in, or else taken out, with names, numbers and quoted texts left blank"""
    differ = lines_that_differ(before, after)
    lines = [line[1:] for line in differ if line[0] == "+" and line[1:].strip()] or ["without"] + [line[1:] for line in differ if line[0] == "-"]
    def blanked(word): return word.group() if word.group() in words else "Type" if word.group()[0].isupper() else "name"
    return "\n".join(re.sub(r"[A-Za-z]\w*", blanked, re.sub(r"\d[\d.]*\d|\d", "0", re.sub(r'"(?:[^"\\]|\\.)*"', '""', line))) for line in lines)

KNOWN = ["something that rests on itself", "a claim that cites itself", "`previous` where there is none", "`each` where there is none"]

def known_holes(text):
    """which of the holes known on 22 December a file has (OPEN.md 7.17). The model is never told of them."""
    found, block, one_line, above, item, listed = set(), "", False, set(), "", False
    for line in re.sub(r'"(?:[^"\\\n]|\\.)*"', '""', text).split("\n"):
        if not line.strip(): continue
        depth = indentation(line) // 2; head, _, rest = line.strip().partition(":"); head = head.rstrip("*")
        if depth == 0: block, one_line, above, item = head, bool(rest.strip()), set(), ""; continue
        if depth == 1 and not one_line: above.add(item); item, listed = head, rest.strip().startswith("[")
        own = re.escape(block)
        if re.search(rf"\b{own}\b(?!\.)", rest):
            is_part = depth == 1 and not one_line and head not in ("impossible", "claim")
            found.add("a part of its own type (OPEN.md 7.15)" if is_part else KNOWN[1] if head == "step" else KNOWN[0])
        if any(part not in above for part in re.findall(rf"\b{own}\.(\w+)", rest)): found.add(KNOWN[0])
        if re.search(r"\bprevious\b", rest) and head not in ("then", "until"): found.add(KNOWN[2])
        if re.search(r"\beach\b", rest) and not (head == "where" and (one_line or depth == 2 and listed)): found.add(KNOWN[3])
    return sorted(found)

# ---------------------------------------------------------------- the checks

VERDICT = re.compile(r"^(?:ok|WRONG) +\S+ \| ways it reads: (\d+) \| layout: (.*?) \| refused: (.*?) \| forms or lines with no row: (.*)$", re.M)

def run_checks(*words, seconds=CHECK_SECONDS):
    return subprocess.run([sys.executable, "-I", CHECKS] + list(words), stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, timeout=seconds)

def check(repo, text):
    """what the checks say of a file, "gets through", "refused", "does not read" or "stops the checks", and where or why"""
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "changed.etale")
        with open(path, "w", encoding="utf-8", errors="replace") as file: file.write(text)
        try:
            with CORES: done = run_checks(repo, path)
        except subprocess.TimeoutExpired: return "stops the checks", f"no answer in {CHECK_SECONDS} seconds"
    found = VERDICT.search(done.stdout)
    if not found:
        last = done.stderr.strip().split("\n")[-1]
        return "stops the checks", "it reads in more than one way" if "this file reads" in last else last or "it stopped without a word"
    ways, layout, refused, no_row = found.groups(); refused = [] if refused == "nowhere" else ast.literal_eval(refused)
    if ways == "0": return "does not read", f"line {refused[0][0]}"
    why = [f"line {line}, {rule}" for line, rule in refused] + ([f"layout, {layout}"] if layout != "kept" else []) + ([f"no row for {no_row}"] if no_row != "none" else [])
    return ("refused", "; ".join(why)) if why else ("gets through", "")

# ---------------------------------------------------------------- the server

class Server:
    def __init__(self, address, options, over, trouble):
        self.address = re.sub(r"(/v1)?/*$", "", address if "://" in address else "http://" + address)
        self.options, self.over, self.trouble, self.model = options, over, trouble, options.model
        self.patient = False                                                          # once the night has begun, wait for a server that is gone
        self.context, self.at_once, self.is_strata = 0, 1, False                      # what each chat can hold, and how many it takes, where it says so
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))      # it is a machine of the person's own

    def send(self, path, body=None, seconds=ANSWER_SECONDS):
        headers = {"Content-Type": "application/json"}
        if os.environ.get("SERVER_KEY"): headers["Authorization"] = "Bearer " + os.environ["SERVER_KEY"]
        request = urllib.request.Request(self.address + path, data=json.dumps(body).encode() if body else None, headers=headers)
        with self.opener.open(request, timeout=seconds) as answer: return json.load(answer)

    def find_model(self):
        try: listed = self.send("/v1/models", seconds=30)["data"]; every = [one["id"] for one in listed]
        except (OSError, ValueError, KeyError, TypeError) as error: raise Trouble(f"No answer from {self.address}/v1/models: {error}")
        names = [one["id"] for one in listed if not one.get("alias_of")]
        if not names: raise Trouble(f"The server at {self.address} has no model loaded. Load Qwen4 in it, and start this again.")
        if self.model and self.model not in every: raise Trouble(f"The server has no model {self.model}. It has: {', '.join(every)}")
        likely = [self.model] if self.model else names if len(names) == 1 else [name for name in names if "qwen4" in name.lower()]
        if len(likely) != 1: raise Trouble(f"Say which model with --model. The server has: {', '.join(names)}")
        self.model = likely[0]; chosen = listed[every.index(self.model)]
        self.context, self.is_strata = chosen.get("context_length") or chosen.get("max_model_len") or 0, chosen.get("owned_by") == "strata"
        if self.is_strata:                                                            # there, each chat it takes has the whole context
            try: self.at_once = max(1, int(self.send("/props", seconds=30).get("total_slots") or 1))
            except (OSError, ValueError, TypeError, AttributeError): pass

    def ask(self, system, question):
        """one new chat: the reply without its thinking, whether it was cut off, and how many tokens and seconds it took"""
        body = {"model": self.model, "messages": [{"role": "system", "content": system}, {"role": "user", "content": OPENING + question}],
                "max_tokens": self.options.max_tokens, "temperature": 1.0, "top_p": 0.95, "stream": False}
        if self.options.effort: body.update(reasoning_effort=self.options.effort, chat_template_kwargs={"reasoning_effort": self.options.effort})
        if self.is_strata: body["strata_prefix"] = {"message": 1, "chars": len(OPENING)}     # it reads what every chat shares once, also with several at once
        wait, started = 5, time.time()
        while True:
            try: answer = self.send("/v1/chat/completions", body); choice = answer["choices"][0]; break
            except urllib.error.HTTPError as error:
                starting = error.code == 503                                          # a model that is still loading takes a minute or two
                said = f"the server said {error.code}: {error.read().decode('utf-8', 'replace')[:300]}"
                if error.code < 500 and error.code not in (408, 429): raise Trouble(said)
            except (OSError, ValueError, KeyError, IndexError, TypeError) as error: starting, said = False, f"no answer from the server: {error!r}"
            if self.over() or not self.patient and time.time() - started > (300 if starting else 10): raise Trouble(said)
            if wait == 5: say(time.strftime("%H:%M"), said, "Waiting for it.")
            if wait == 5 and self.patient: self.trouble(said)
            time.sleep(wait); wait = min(60, wait * 2)
        reply = re.sub(r"(?s)^.*</think>", "", choice["message"].get("content") or "")
        return reply, choice.get("finish_reason") == "length", {"tokens": (answer.get("usage") or {}).get("completion_tokens", 0), "seconds": round(time.time() - started)}

# ---------------------------------------------------------------- what the model is asked

OPENING = "A question about the text above.\n\n"       # every question starts so, to have all chats begin alike

INTRODUCTION = """You are helping to test Etale, a small typed language. All there is to know about it is below: its guide, LANGUAGE.md; its own grammar and checks, written in itself, language_new.etale; and the other files written in it so far. The language is new, so nothing you remember from elsewhere is about it. Look things up below, and never guess."""

IDEAS = ["the plainest mistake that someone new to Etale would make",
         "a mistake in a file that looks nothing like the passage's own examples",
         "a mistake that looks right at first sight, since every name in it exists",
         "a mistake that a program would miss if it looked at each line by itself",
         "a mistake at an edge: the first or the last item, an empty list, the smallest or the largest number",
         "the strangest file you can think of that still keeps to the forms"]

ATTACK = """This passage is at line {line} of LANGUAGE.md, under this heading:

{title}

<passage>
{text}
</passage>

A program checks Etale files against LANGUAGE.md, and it may have holes. Find files that break this passage, so that we can see whether the program refuses them.

Make each one by replacing one run of lines in one of these files: {files}.
Look for {idea}.

- The changed file must still be written in Etale's forms, with the right indentation. A file that does not even read shows nothing.
- It must break this passage by the passage's own words. A file that is only odd, or unwise, does not count.
- Use names that the file gives above that line, unless a missing name is the point.
- Make the changes differ from one another: other files, other lines, other ways to break the passage.
{tried}
Give up to {count} changes, each in exactly this shape. This one breaks nothing, and only shows the shape:

FILE: decimals
OLD:
Units: 1..1000
NEW:
Units: 1..500
WHY: the words of the passage that it breaks, and how
END

Under OLD, copy the lines exactly, and enough of them that they are found only once in the file. To add lines, copy the line beside them into both OLD and NEW. If the passage forbids nothing that a file could do, answer only: NOTHING TO BREAK"""

SECOND_LOOK = """Here is one part of the file {name}, in two versions. The rest of the file is the same in both.

<version_1>
{first}
</version_1>

<version_2>
{second}
</version_2>

They differ in these lines:

{differ}

Does either version break LANGUAGE.md? It may be version 1, version 2, both or neither. Look first at the passage at line {line}, then at anything else in sections 3.2 to 3.9 that bears on the lines that differ:

<passage>
{text}
</passage>

Go by what LANGUAGE.md says, and not by what looks unusual. A version that no sentence there forbids is fine, however odd it is.

End your answer with these two lines:
SENTENCE: the words of LANGUAGE.md that a version breaks, copied exactly, or: none
ANSWER: VERSION 1, or VERSION 2, or BOTH, or NEITHER"""

def parts_that_differ(one, other):
    """the blocks of two versions of a file that hold the lines that differ"""
    one, other = one.split("\n"), other.split("\n"); shorter = min(len(one), len(other)); start = end = 0
    while start < shorter and one[start] == other[start]: start += 1
    while end < shorter - start and one[-1 - end] == other[-1 - end]: end += 1
    while start and one[start - 1].strip(): start -= 1
    while end and one[-end].strip(): end -= 1
    return tuple("\n".join(lines[start:len(lines) - end]) for lines in (one, other))

def plain_words(text): return [word.strip(".") for word in re.findall(r"[a-z0-9_.]+", text.lower()) if word.strip(".")]

# ---------------------------------------------------------------- the night

class Night:
    def __init__(self, options):
        self.options, self.repo = options, os.path.abspath(os.path.expanduser(options.repo))
        try: self.guide = self.read("LANGUAGE.md"); language = self.read("language_new.etale")
        except OSError as error: raise Trouble(f"{self.repo} is not a clone of the etale repo: {error}")
        self.files = {os.path.basename(path)[:-6]: self.read(path) for folder in ("examples", "programs") for path in sorted(glob.glob(os.path.join(self.repo, folder, "*.etale")))}
        self.files["language_new"] = language
        self.words = set(re.findall(r'"([a-z_]{2,})"', language))                       # Etale's own words, such as where
        self.passages = [passage for passage in passages(self.guide) if not options.section or passage.section in options.section]
        self.about = {passage.line: passage for passage in passages(self.guide)}
        if not self.passages: raise Trouble("LANGUAGE.md has no passages in " + ", ".join(options.section or sorted(SECTIONS)))
        words = plain_words(self.guide); self.runs = {tuple(words[at:at + size]) for size in range(3, WORDS_IN_A_ROW + 1) for at in range(len(words))}
        self.system = self.whole_text()
        self.deadline, self.stopped, self.lock = float("inf"), threading.Event(), threading.RLock()
        self.server = Server(options.server, options, self.over, lambda said: self.note(what="trouble", said=said))
        self.entries, self.rounds, self.nothing, self.busy = collections.OrderedDict(), collections.Counter(), set(), set()
        self.asked, self.answers, self.unusable, self.troubles, self.in_a_row = [], [], collections.Counter(), [], 0
        self.commit = self.commit_name()
        mark = hashlib.sha1((self.guide + language + open(CHECKS).read()).encode()).hexdigest()[:6]
        self.folder = os.path.join(options.out, f"{self.commit}-{mark}"); os.makedirs(self.folder, exist_ok=True)
        self.log_path, self.report_path = os.path.join(self.folder, "log.jsonl"), os.path.join(self.folder, "report.md")
        self.begun = time.time()
        if os.path.exists(self.log_path):
            with open(self.log_path) as log:
                for line in log:
                    try: record = json.loads(line)
                    except ValueError: continue                                       # the last line of a night cut short
                    self.begun = min(self.begun, record["time"]); self.apply(record)

    def read(self, path):
        with open(os.path.join(self.repo, path), encoding="utf-8") as file: return file.read()

    def commit_name(self):
        try: return subprocess.run(["git", "-C", self.repo, "rev-parse", "--short", "HEAD"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True).stdout.strip() or "no-commit"
        except OSError: return "no-commit"

    def over(self): return self.stopped.is_set() or time.time() > self.deadline

    def whole_text(self, words=()):
        """what every chat starts with, always the same, so the server reads it once and keeps it"""
        marks = [f"\nWord to repeat: {word}\n" for word in words] or [""] * 3
        files = "".join(f"\n===== {name}.etale =====\n\n{text}" for name, text in self.files.items() if name != "language_new")
        return f"{INTRODUCTION}\n{marks[0]}\n===== LANGUAGE.md =====\n\n{self.guide}\n{marks[1]}\n===== language_new.etale =====\n\n{self.files['language_new']}{files}{marks[2]}"

    # what has happened so far, kept in log.jsonl a line at a time
    def note(self, **record):
        with self.lock:
            record["time"] = time.time(); self.apply(record)
            with open(self.log_path, "a") as log: log.write(json.dumps(record) + "\n")
            if record["what"] in ("asked", "file", "answer"): self.write_report()

    def apply(self, record):
        what = record["what"]
        if what == "asked":
            self.asked.append(record); self.rounds[record["passage"]] += 1
            if record["nothing"]: self.nothing.add(record["passage"])
        elif what == "file": self.entries[record["key"]] = dict(record, passages=[record["passage"]], answers=[])
        elif what == "again" and record["key"] in self.entries: self.entries[record["key"]]["passages"].append(record["passage"])
        elif what == "answer" and record["key"] in self.entries: self.entries[record["key"]]["answers"].append(record); self.answers.append(record)
        elif what == "unusable": self.unusable[record["passage"]] += 1
        elif what == "trouble": self.troubles.append(record["said"])

    def standing(self, entry):
        agree = sum(answer["names"] == "the changed file" for answer in entry["answers"])
        return "agreed" if agree >= ANSWERS_THAT_AGREE else "not agreed" if len(entry["answers"]) - agree > ANSWERS_AT_MOST - ANSWERS_THAT_AGREE else ""

    def next_task(self):
        """a file that got through and has not been settled, or else the passage tried least"""
        with self.lock:
            looked, agreed = collections.Counter(), collections.defaultdict(set)
            for entry in self.entries.values():
                looked[entry["shape"]] += bool(entry["answers"] or entry["key"] in self.busy)
                if self.standing(entry) == "agreed": agreed[entry["passage"]].add(entry["shape"])
            for key, entry in self.entries.items() if len(self.answers) < ANSWERS_PER_ATTACK * len(self.asked) else ():
                if entry["found"] != "gets through" or self.standing(entry) or key in self.busy or len(agreed[entry["passage"]]) >= SHAPES_PER_PASSAGE: continue
                if entry["answers"] or looked[entry["shape"]] < FILES_PER_SHAPE: self.busy.add(key); return self.look_again, entry, key
            passage = self.next_passage(agreed); self.busy.add(passage.line); return self.attack, passage, passage.line

    def next_passage(self, agreed={}):
        free = [passage for passage in self.passages if passage.line not in self.busy] or self.passages
        return min(free, key=lambda one: (one.line in self.nothing, self.rounds[one.line] + len(agreed.get(one.line, ())), SECTIONS.index(one.section), random.random()))

    def attack(self, passage):
        earlier = [entry for entry in self.entries.values() if passage.line in entry["passages"]][-12:]
        tried = "".join(f"- {entry['file']}: `{' / '.join(line.strip() for line in entry['new']) or 'lines taken out'}` {entry['found']}{', ' * bool(entry['detail'])}{entry['detail']}\n" for entry in earlier)
        if self.unusable[passage.line]: tried += f"- {many(self.unusable[passage.line], 'change')} could not be made, since the lines under OLD were not in that file exactly once\n"
        reply, cut_off, cost = self.server.ask(self.system, ATTACK.format(line=passage.line, title=passage.under + "\n(Every check in this section refuses.)" * (passage.section == "3.9"), text=passage.text, files=", ".join(self.files), count=CHANGES_AT_ONCE,
            idea=IDEAS[self.rounds[passage.line] % len(IDEAS)], tried=f"\nTried already, so try something else:\n\n{tried}" if tried else ""))
        changes = changes_in(reply)[:CHANGES_AT_ONCE]; usable = {}
        for change in changes:
            before = self.files.get(change["file"], ""); after = before and changed(before, change["old"], change["new"])
            if not after: self.note(what="unusable", passage=passage.line, **change); continue
            key = hashlib.sha1((change["file"] + "\n" + after).encode()).hexdigest()[:12]
            if key in self.entries: self.note(what="again", key=key, passage=passage.line)
            else: usable[key] = change, before, after
        with concurrent.futures.ThreadPoolExecutor(CHANGES_AT_ONCE) as pool:
            verdicts = dict(zip(usable, pool.map(lambda one: check(self.repo, one[2]), usable.values())))
        for key, (change, before, after) in usable.items():
            found, detail = verdicts[key]
            self.note(what="file", key=key, passage=passage.line, found=found, detail=detail, shape=shape(before, after, self.words), known=known_holes(after), **change)
        self.note(what="asked", passage=passage.line, changes=len(changes), cut_off=cut_off, nothing=not changes and "NOTHING TO BREAK" in reply.upper(), **cost)
        counts = collections.Counter(found for found, _ in verdicts.values())
        several = {"gets through": "get through", "does not read": "do not read", "stops the checks": "stop the checks"}
        said = ", ".join(f"{number} {several.get(what, what) if number > 1 else what}" for what, number in counts.items()) or ("cut off before it was finished" if cut_off else "nothing to break" if "NOTHING TO BREAK" in reply.upper() else "nothing new")
        return f"line {passage.line:<4} {said}", cut_off, len(changes)

    def look_again(self, entry):
        before = self.files[entry["file"]]; after = changed(before, entry["old"], entry["new"]); passage = self.about[entry["passage"]]
        while not self.over() and not self.standing(self.entries[entry["key"]]):
            changed_first = random.random() < 0.5; first, second = (after, before) if changed_first else (before, after)
            shown = parts_that_differ(first, second)
            differ = "\n".join({"-": "version 1: ", "+": "version 2: "}[line[0]] + line[1:] for line in lines_that_differ(first, second) if line[0] in "+-")
            reply, cut_off, cost = self.server.ask(self.system, SECOND_LOOK.format(name=entry["file"], first=shown[0], second=shown[1], differ=differ, line=passage.line, text=passage.text))
            answers, quotes = re.findall(r"ANSWER\W+(VERSION 1|VERSION 2|BOTH|NEITHER)", reply.upper()), re.findall(r"(?im)^\W*SENTENCE\b\W*(.*)$", reply)
            quote = quotes[-1].strip() if quotes else ""; words = plain_words(quote); size = min(WORDS_IN_A_ROW, max(3, len(words)))
            names = {"VERSION 1": "the changed file" if changed_first else "the untouched file", "VERSION 2": "the untouched file" if changed_first else "the changed file"}.get(answers[-1], answers[-1].lower()) if answers else "cut off" if cut_off else "no answer"
            if names == "the changed file" and not any(tuple(words[at:at + size]) in self.runs for at in range(len(words) - size + 1)): names = "words that LANGUAGE.md does not have"
            self.note(what="answer", key=entry["key"], names=names, quote=quote[:400], **cost)
        return f"line {entry['passage']:<4} asked about {entry['file']}: {self.standing(self.entries[entry['key']]) or 'not settled'}", False, 0

    def work(self):
        while not self.over():
            task, subject, busy = self.next_task()
            try: said = task(subject)[0]; self.in_a_row = 0
            except Trouble as trouble:
                said = str(trouble); self.note(what="trouble", said=said); self.in_a_row += 1
                if self.in_a_row >= 10: said += "\nTen in a row, so the night ends here."; self.stopped.set()
            except Exception as error: said = f"a mistake in this script: {error!r}"; self.note(what="trouble", said=said); time.sleep(5)
            with self.lock: self.busy.discard(busy)
            say(time.strftime("%H:%M"), said)

    # ---------------------------------------------------------------- the report

    def write_report(self):
        with open(self.report_path + ".new", "w", encoding="utf-8") as report: report.write(self.report())
        os.replace(self.report_path + ".new", self.report_path)

    def report(self):
        entries = list(self.entries.values()); found = collections.Counter(entry["found"] for entry in entries); agreed = [entry for entry in entries if self.standing(entry) == "agreed"]; kept = {entry["key"] for entry in agreed}
        settled = [entry for entry in entries if self.standing(entry)]; waiting = found["gets through"] - len(settled); named = collections.Counter(answer["names"] for answer in self.answers); questions = self.asked + self.answers
        about = self.about; tally = {line: collections.Counter() for line in about}
        for entry in entries:
            for line in set(entry["passages"]): tally[line][entry["found"]] += 1; tally[line]["agreed"] += entry["key"] in kept
        def is_checked(line): return tally[line]["refused"] and 3 * tally[line]["refused"] >= tally[line]["refused"] + tally[line]["gets through"]
        day = lambda moment: datetime.datetime.fromtimestamp(moment).strftime("%d %B %H:%M").lstrip("0")
        average = lambda what: sum(one[what] for one in questions) / max(1, len(questions))
        out = ["# Etale's checks against a local model", "",
            "For a Claude chat in the Geometry project. Read OPEN.md 7.17 first. The model is small and often wrong, so check each entry against LANGUAGE.md yourself, drop what is wrong, "
            "and bring the person only the real questions, each with its example. Nothing here is decided, and nothing rests on it.", "",
            f"The repo at {self.commit}, {self.server.model or 'no model yet'}, from {day(self.begun)} to {day(time.time())}. {len(questions)} questions, each about {average('seconds'):.0f} seconds and {average('tokens'):.0f} tokens.", "",
            f"- {len(entries)} files made: {found['does not read']} do not read, {found['refused']} are refused, {found['gets through']} get through and {found['stops the checks']} stop the checks. {many(sum(self.unusable.values()), 'more change')} could not be made, since the lines to replace were not in the file exactly once.",
            f"- {len(settled)} of the files that get through were looked at again, and the model kept to its view on {len(agreed)}. {f'{waiting} more were not, or not yet; many are like one that was. ' * (waiting > 0)}Its answers named {', '.join(name + ' ' + many(times, 'time') for name, times in named.most_common()) or 'nothing yet'}.",
            f"- {sum(1 for line in about if self.rounds[line])} of the {len(about)} passages were tried. {many(sum(one['cut_off'] for one in self.asked), 'answer')} to an attack ran out of room."]
        if self.troubles: out.append(f"- Trouble, {many(len(self.troubles), 'time')}. The last: {short(self.troubles[-1], 300)}")
        likely = [line for line, passage in about.items() if passage.section in ("3.3", "3.6", "3.7", "3.8")]; reached = sum(1 for line in likely if self.rounds[line])
        out += ["", "## Is it worth another night?", "", f"These are the holes known on 22 December, which the model was not told of. They could turn up in sections 3.3, 3.6, 3.7 and 3.8, and {reached} of the {len(likely)} passages there were tried. "
            + ("If it found none, stop here." if 2 * reached > len(likely) else "That is too few to judge it by."), ""]
        for hole in KNOWN:
            these = [entry for entry in entries if hole in entry["known"]]
            out.append(f"- {hole}: " + (f"{many(len(these), 'file')}, {sum(entry['found'] == 'gets through' for entry in these)} through the checks, {sum(entry['key'] in kept for entry in these)} kept at the second look" if these else "none"))
        shapes = collections.OrderedDict()
        for entry in agreed: shapes.setdefault(entry["shape"], []).append(entry)
        groups = [(these, list(collections.OrderedDict.fromkeys(line for entry in these for line in entry["passages"]))) for these in shapes.values()]
        past = [group for group in groups if is_checked(group[1][0])]; open_ones = [group for group in groups if group not in past]
        past.sort(key=lambda group: (bool(group[0][0]["known"]), -sum(len(entry["passages"]) for entry in group[0])))
        out += ["", f"## Past a rule that is checked: {len(past)}", "", "The checks refuse a good share of the files made for these passages, and not these. Holes that were not known come first."]
        for these, lines in past[:30]: out += self.entry_lines(these, lines, about, tally)
        out += ["", f"## Where nothing is checked yet: {len(open_ones)}", "", "Few or none of the files made for these passages are refused. Either the check is still to come in stage 5, and these are mistakes for its test, or LANGUAGE.md takes something for granted."]
        shown = collections.Counter()
        for these, lines in sorted(open_ones, key=lambda group: group[1][0]):
            shown[lines[0]] += 1
            if shown[lines[0]] <= 2: out += self.entry_lines(these, lines, about, tally)
        if any(times > 2 for times in shown.values()): out += ["", "More for the same passages, in log.jsonl: " + ", ".join(f"line {line}, {times - 2}" for line, times in shown.items() if times > 2)]
        stops = [entry for entry in entries if entry["found"] == "stops the checks"]
        if stops:
            out += ["", f"## Files that stop the checks: {len(stops)}", "", "The checks end without an answer on these, so a rule looks at something that is not there, or a file reads in two ways."]
            for detail in list(collections.OrderedDict.fromkeys(entry["detail"] for entry in stops))[:8]:
                these = [entry for entry in stops if entry["detail"] == detail]; out += self.entry_lines(these[:1], list(collections.OrderedDict.fromkeys(line for entry in these for line in entry["passages"])), about, tally, detail)
        out += ["", "## Every passage tried", "", "| Line | Passage | Do not read | Refused | Get through | Kept |", "|---|---|---|---|---|---|"]
        out += [f"| {line} | {short(passage.text, 60).replace('|', chr(92) + '|')} | {tally[line]['does not read']} | {tally[line]['refused']} | {tally[line]['gets through']} | {tally[line]['agreed']} |" for line, passage in about.items() if self.rounds[line]]
        return "\n".join(out) + "\n"

    def entry_lines(self, these, lines, about, tally, detail=""):
        entry = these[0]; before = self.files[entry["file"]]; after = changed(before, entry["old"], entry["new"]); times = sum(len(one["passages"]) for one in these); line = lines[0]
        quote = next((answer["quote"] for answer in entry["answers"] if answer["names"] == "the changed file"), "")
        rest = sorted(lines[1:]); others = f" Made for {'line' if len(rest) == 1 else 'lines'} {', '.join(map(str, rest[:8]))}{f' and {len(rest) - 8} more' * (len(rest) > 8)} too." if rest else ""
        out = ["", f"### LANGUAGE.md {line}: {short(about[line].text, 90)}", "",
            f"In {entry['file']}, made {many(times, 'time')}{' in ' + str(len(these)) + ' files' if len(these) > 1 else ''}.{others} Of the files made for line {line}, {tally[line]['refused']} were refused and {tally[line]['gets through']} got through."
            + (f" Known already: {', '.join(entry['known'])}." if entry["known"] else "") + (f" The checks say: {detail}." if detail else ""), "", "```diff"] + lines_that_differ(before, after, 1) + ["```"]
        return out + (["", f"The model: {entry['why']}"] if entry["why"] else []) + (["", f"It quotes: {quote}"] if quote else [])

# ---------------------------------------------------------------- before the night, and the night

def get_ready(night):
    """everything that could waste the night, tried first: the checks, the server, and whether the model sees the whole prompt"""
    say("Running the checks on the repo ...")
    done = run_checks(night.repo, seconds=1200)
    if "every check passed" not in done.stdout:
        wrong = [line for line in done.stdout.split("\n") if line.startswith("WRONG")] or done.stderr.strip().split("\n")[-1:]
        raise Trouble("etale-checks.py does not pass on this repo, so one of them is older than the other. It says:\n  " + "\n  ".join(line[:200] for line in wrong[:5]))
    night.server.find_model(); size = len(night.system); server = night.server
    needs = size / 3.2 + night.options.max_tokens
    room = f"The prompt is {size:,} characters, about {round(size / 3.2, -3):,.0f} tokens, and an answer needs up to {night.options.max_tokens:,} more. Give each chat a context of 65536 tokens:\n" \
        "  Strata:       --context 64k or more (128k unless you chose another)\n  llama-server: -c 65536, times the number of chats at once\n" \
        "  Ollama:       OLLAMA_CONTEXT_LENGTH=65536 set for the server, then restart it\n  vLLM:         --max-model-len 65536 or more"
    if server.context and server.context < needs: raise Trouble(f"{server.model} has a context of {server.context:,} tokens for each chat, which is too small.\n{room}")
    night.at_once = night.options.parallel or server.at_once
    say(f"They pass. The server has {server.model}{f', with {server.context:,} tokens for each chat' * bool(server.context)}, and gets {many(night.at_once, 'question')} at a time. Sending it the whole prompt, {size:,} characters ...")
    def no_room(cost): return Trouble(f"The model ran out of room while still thinking, after {cost['tokens']:,} tokens. Let it think less with --effort low, or give it more room with --max-tokens and a larger context on the server.")
    for _ in range(2):
        words = random.sample("maple anchor copper violet harbor lantern pepper saddle walnut candle meadow button".split(), 3)
        try: reply, cut_off, cost = night.server.ask(night.whole_text(words), 'Three lines above start with "Word to repeat:", one near the top, one in the middle and one at the very end. Answer with only those three words, in that order.')
        except Trouble as trouble: raise Trouble(f"{trouble}\n{room}" if re.search("context|token|length", str(trouble), re.I) else str(trouble))
        if cut_off and not reply.strip(): raise no_room(cost)
        if re.findall(r"[a-z]+", reply.lower())[-3:] == words: break
    else: raise Trouble(f"The model does not see the whole prompt. Asked for the words {' '.join(words)}, it said: {short(reply, 200) or 'nothing'}\n{room}")
    say(f"It sees all of it ({cost['seconds']} seconds). Trying one passage ...")
    said, cut_off, changes = night.attack(night.next_passage()); say(time.strftime("%H:%M"), said)
    if cut_off and not changes: raise no_room(night.asked[-1])
    if not changes and not night.nothing: say("It gave no change in the shape asked for. The night goes on, but look at the report's first lines before a second one.")

def main():
    parser = argparse.ArgumentParser(description="A local model tries, for a night, to get wrong Etale files past the checks.")
    parser.add_argument("server", nargs="?", default="http://localhost:8080", help="the model's server (http://localhost:8080)")
    parser.add_argument("--repo", default=os.path.dirname(HERE), help="another clone of the repo than the one this file is in")
    parser.add_argument("--hours", type=float, default=8, help="how long to go on (8)")
    parser.add_argument("--parallel", type=int, help="questions at once (as many as Strata takes, 1 for another server; vLLM and SGLang can take 8 or more)")
    parser.add_argument("--effort", help="how much the model thinks, such as low or high (what the server is set to)")
    parser.add_argument("--model", help="the model's name, when the server has several")
    parser.add_argument("--max-tokens", type=int, default=16000, help="the longest answer, its thinking included (16000)")
    parser.add_argument("--section", action="append", choices=sorted(SECTIONS), help="only this section of LANGUAGE.md; may be given again")
    parser.add_argument("--out", default=os.path.join(os.path.expanduser("~"), "etale-overnight"), help="the folder for reports (etale-overnight in your home folder)")
    options = parser.parse_args()
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    if hasattr(signal, "SIGHUP"): signal.signal(signal.SIGHUP, signal.SIG_IGN)
    if not os.path.exists(CHECKS): sys.exit(f"The checks are not beside this file, at {CHECKS}")
    try:
        night = Night(options); get_ready(night); night.deadline, night.server.patient = time.time() + options.hours * 3600, True
        say(f"Starting. It ends at {time.strftime('%H:%M', time.localtime(night.deadline))}, and Ctrl-C ends it sooner. Closing this terminal does not. The report: {night.report_path}")
        workers = [threading.Thread(target=night.work, daemon=True) for _ in range(max(1, night.at_once))]
        for worker in workers: worker.start()
        while any(worker.is_alive() for worker in workers): time.sleep(0.5)
    except Trouble as trouble: sys.exit(str(trouble))
    except KeyboardInterrupt:
        if "night" not in locals(): sys.exit(1)
        night.stopped.set()
    with night.lock:
        night.write_report(); entries = night.entries.values(); kinds = sum(any(hole in entry["known"] for entry in entries) for hole in KNOWN)
        say(f"\nDone. {many(len(entries), 'file')} made, {sum(night.standing(entry) == 'agreed' for entry in entries)} in the report. By itself it found {kinds} of the {len(KNOWN)} kinds of hole known on 22 December.\nAttach this to a new chat in the Geometry project, and ask Claude to read it:\n{os.path.abspath(night.report_path)}")
        os._exit(0)                                                                    # a question may still be waiting for its answer

if __name__ == "__main__": main()
