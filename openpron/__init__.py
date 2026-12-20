"""Select pronunciations without rewriting the input text."""

import csv
import re
from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

DATA = Path(__file__).parent
TOKEN = re.compile(r"\w+(?:['’]\w+)*|[^\w\s]")
BOUNDARY = re.compile(r"(?<=[.!?])\s+|\n+")
CLAUSE = frozenset(",.:;!?—")
RANK = {"adjacent": 1, "clause": 2, "left": 3, "right": 3, "frame": 4}


def vowel_onset(word):
    """Approximate the next sound from spelling for the optional linking-r example."""
    if word.startswith(("hour", "heir", "honest", "honor", "honour")):
        return True
    if word.startswith(
        ("one", "once", "use", "usual", "euro", "ewe", "unit", "uniqu", "univ", "union")
    ):
        return False
    return word.startswith(tuple("aeiou"))


def normalize(s):
    return s.casefold().replace("’", "'").replace("‑", "-").replace("‐", "-")


def tokens(s):
    return [normalize(t) for t in TOKEN.findall(s)]


@dataclass(frozen=True)
class Reading:
    word: str
    sense: str
    gloss: str
    ipa: str
    arpabet: str | None
    misaki: str | None = None
    espeak: str | None = None


@dataclass(frozen=True)
class Decision:
    start: int
    end: int
    text: str
    reading: Reading | None
    reason: str
    evidence: tuple[str, ...]
    candidates: tuple[str, ...]

    def as_dict(self):
        return asdict(self)


def matches_tokens(words, pattern):
    if len(words) != len(pattern):
        return False
    return all(
        (word == p if isinstance(p, str) else word in p)
        for word, p in zip(words, pattern)
    )


@dataclass(frozen=True)
class Rule:
    id: str
    scope: str
    cues: tuple[tuple[str | frozenset[str], ...], ...]

    @property
    def sense(self):
        return self.id.split(".")[1]

    def matches(self, left, right, neighbors):
        for cue in self.cues:
            if self.scope == "left":
                if matches_tokens(left[-len(cue) :], cue):
                    return True
            elif self.scope == "right":
                if matches_tokens(right[: len(cue)], cue):
                    return True
            elif self.scope == "frame":
                n = cue.index("@")
                if (not n or matches_tokens(left[-n:], cue[:n])) and matches_tokens(
                    right[: len(cue) - n - 1], cue[n + 1 :]
                ):
                    return True
            else:
                windows = neighbors if self.scope == "adjacent" else (left, right)
                for window in windows:
                    if any(
                        matches_tokens(window[i : i + len(cue)], cue)
                        for i in range(len(window) - len(cue) + 1)
                    ):
                        return True
        return False


def load_rows(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, dialect="excel-tab"):
            if None in row or not all(row.values()):
                raise ValueError(f"Invalid row in {path} at {row}")
            yield row


class Resolver:
    def __init__(
        self,
        lexicon=DATA / "en-US.tsv",
        rules=DATA / "rules.tsv",
        *,
        model=None,
        dialect="en-US",
        accent=None,
        features=None,
        classes=DATA / "classes.tsv",
    ):
        if dialect not in ("en-US", "en-GB"):
            raise ValueError("Supported dialects are en-US and en-GB")
        self.dialect = dialect
        self.model = model
        self.espeak = {}
        for row in load_rows(DATA / "espeak.tsv"):
            key = row["word"], row["sense"]
            if key in self.espeak:
                raise ValueError(f"Duplicate eSpeak key {key}")
            self.espeak[key] = row[dialect]
        self.lexicon = defaultdict(dict)
        self.rules = defaultdict(list)
        for row in load_rows(lexicon):
            r = Reading(**row)
            if r.sense in self.lexicon[r.word] or tokens(r.word) != [r.word]:
                raise ValueError(f"Invalid or duplicate entry {r.word}.{r.sense}")
            self.lexicon[r.word][r.sense] = (
                r if dialect == "en-US" else replace(r, arpabet=None)
            )
        if dialect == "en-GB":
            seen_uk = set()
            for row in load_rows(DATA / "en-GB.tsv"):
                word, sense = row["word"], row["sense"]
                if (word, sense) in seen_uk:
                    raise ValueError(f"Duplicate British mapping {word}.{sense}")
                seen_uk.add((word, sense))
                if sense in self.lexicon.get(word, {}):
                    self.lexicon[word][sense] = replace(
                        self.lexicon[word][sense], ipa=row["ipa"], misaki=row["misaki"]
                    )
        self.features = dict(features or {})
        self.regional = {}
        if self.features:
            if dialect != "en-US":
                raise ValueError("Regional feature tables currently target en-US")
            for row in load_rows(DATA / "regional.tsv"):
                name, choice, word = row["feature"], row["choice"], row["word"]
                if self.features.get(name) != choice:
                    continue
                if word in self.lexicon:
                    raise ValueError(f"Conflicting regional reading for {word}")
                self.lexicon[word]["regional"] = Reading(
                    word,
                    "regional",
                    f"{name}={choice}",
                    row["ipa"],
                    row["arpabet"],
                    row["misaki"],
                )
                self.regional[word] = name
                self.espeak[word, "regional"] = row["espeak"]
            missing = set(self.features) - set(self.regional.values())
            if missing:
                raise ValueError(
                    f"Unknown regional feature or choice for {sorted(missing)}"
                )
        if accent:
            seen_accent = set()
            for row in load_rows(accent):
                word, sense = row["word"], row["sense"]
                key = (word, sense)
                if key in seen_accent or sense not in self.lexicon.get(word, {}):
                    raise ValueError(f"Duplicate or missing sense {word}.{sense}")
                if any(c in row["espeak"] + row["misaki"] for c in "[]/()"):
                    raise ValueError(f"Invalid markup in {word}.{sense}")
                seen_accent.add(key)
                self.espeak[key] = row["espeak"]
                self.lexicon[word][sense] = replace(
                    self.lexicon[word][sense],
                    ipa=row["ipa"],
                    misaki=row["misaki"],
                    arpabet=row.get("arpabet"),
                )
        if not self.lexicon:
            raise ValueError("Empty lexicon")
        groups = {
            "$" + r["name"]: frozenset(r["members"].split()) for r in load_rows(classes)
        }
        seen = set()
        for row in load_rows(rules):
            key, scope = row["id"], row["scope"]
            word, sense, name = key.split(".")
            if (
                key in seen
                or scope not in RANK
                or not name
                or sense not in self.lexicon.get(word, {})
            ):
                raise ValueError(f"Invalid or duplicate rule {key}")
            cues = []
            for t in row["cues"].split():
                parts = t.split("_")
                if any(p.startswith("$") and p not in groups for p in parts):
                    raise ValueError(f"Unknown word class for {key}")
                cues.append(tuple(groups.get(p, p) for p in parts))
            cues = tuple(cues)
            if not cues or any(
                "" in c or c.count("@") != int(scope == "frame") for c in cues
            ):
                raise ValueError(f"Invalid cues for {key}")
            self.rules[word].append(Rule(key, scope, cues))
            seen.add(key)

    def resolve(self, text, *, previous="", following=""):
        """Offsets count Unicode code points in text only, with an exclusive end."""
        parts = []
        start = 0
        for gap in BOUNDARY.finditer(text):
            if start < gap.start():
                parts.append((start, text[start : gap.start()]))
            start = gap.end()
        if start < len(text):
            parts.append((start, text[start:]))
        neighbors = [tuple(tokens(previous))]
        neighbors.extend(tuple(tokens(part)) for _, part in parts)
        neighbors.append(tuple(tokens(following)))
        out = []
        for i, (offset, part) in enumerate(parts, 1):
            words = neighbors[i]
            context = neighbors[i - 1], neighbors[i + 1]
            for j, match in enumerate(TOKEN.finditer(part)):
                word = words[j]
                if word not in self.lexicon:
                    continue
                a = b = j
                while a and words[a - 1] not in CLAUSE and j - a < 12:
                    a -= 1
                while b + 1 < len(words) and words[b + 1] not in CLAUSE and b - j < 12:
                    b += 1
                left, right = words[a:j], words[j + 1 : b + 1]
                hits = [r for r in self.rules[word] if r.matches(left, right, context)]
                rank = max((RANK[r.scope] for r in hits), default=0)
                best = [r for r in hits if RANK[r.scope] == rank]
                senses = {r.sense for r in best}
                reading = (
                    self.lexicon[word][best[0].sense] if len(senses) == 1 else None
                )
                reason = "rule" if reading else ("conflict" if hits else "unknown")
                if not hits and len(self.lexicon[word]) == 1:
                    reading = next(iter(self.lexicon[word].values()))
                    reason = "regional" if word in self.regional else "lexicon"
                elif self.model and not hits:
                    from .model import predict

                    label = predict(
                        self.model,
                        part,
                        match.start(),
                        match.end(),
                        previous=" ".join(context[0]),
                        following=" ".join(context[1]),
                    )
                    reading = self.lexicon[word].get(label)
                    if reading:
                        reason = "model"
                evidence = tuple(r.id for r in best)
                if reason == "regional":
                    feature = self.regional[word]
                    evidence = (f"{feature}={self.features[feature]}",)
                    if (
                        feature == "postvocalic-r"
                        and self.features[feature] == "linking"
                        and word.endswith("r")
                        and right
                        and vowel_onset(right[0])
                    ):
                        reading = replace(
                            reading,
                            ipa=reading.ipa + "ɹ",
                            arpabet=reading.arpabet + " R",
                            misaki=reading.misaki + "ɹ",
                            espeak=self.espeak[word, "regional"] + "r",
                        )
                        evidence += ("linking-r.before-vowel",)
                out.append(
                    Decision(
                        offset + match.start(),
                        offset + match.end(),
                        match.group(),
                        reading,
                        reason,
                        evidence,
                        tuple(self.lexicon[word]),
                    )
                )
        return out

    def render(self, text, *, format="ssml", **context):
        """Render plain input. Misaki markup is intended for trusted text only."""
        if format not in ("ssml", "misaki", "espeak"):
            raise ValueError("Expected ssml, misaki or espeak")
        ssml = format == "ssml"
        if not ssml and any(c in text for c in "[]"):
            raise ValueError("Markup adapter needs plain text without brackets")
        encode = escape if ssml else str
        out, start = [], 0
        for d in self.resolve(text, **context):
            if d.reading is None:
                continue
            out.append(encode(text[start : d.start]))
            if ssml:
                out.append(
                    f'<phoneme alphabet="ipa" ph={quoteattr(d.reading.ipa)}>{escape(d.text)}</phoneme>'
                )
            elif format == "espeak":
                phones = d.reading.espeak or self.espeak.get(
                    (d.reading.word, d.reading.sense)
                )
                if not phones:
                    raise ValueError(f"No eSpeak mapping for {d.text}")
                out.append(f"[[{phones}]]")
            else:
                if not d.reading.misaki:
                    raise ValueError(
                        f"No Misaki mapping for {d.reading.word}.{d.reading.sense}"
                    )
                out.append(f"[{d.text}](/{d.reading.misaki}/)")
            start = d.end
        out.append(encode(text[start:]))
        body = "".join(out)
        return (
            f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{self.dialect}">{body}</speak>'
            if ssml
            else body
        )
