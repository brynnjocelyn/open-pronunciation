import argparse
import json
import sys
from pathlib import Path

from . import DATA, Resolver
from .evaluate import evaluate
from .frontend import align, load_cmu
from .improve import improve
from .model import examples, train


def main():
    parser = argparse.ArgumentParser(
        description="Choose English pronunciations offline"
    )
    subs = parser.add_subparsers(dest="cmd", required=True)
    resolve = subs.add_parser("resolve")
    resolve.add_argument("text", nargs="?")
    resolve.add_argument("--dialect", choices=["en-US", "en-GB"])
    resolve.add_argument(
        "--profile",
        type=Path,
        help="Speaker JSON with dialect and optional regional features",
    )
    resolve.add_argument("--accent", type=Path)
    resolve.add_argument("--model", type=Path)
    resolve.add_argument(
        "--cmu", type=Path, help="Path to cmudict.dict for word-aligned ARPAbet"
    )
    resolve.add_argument("--previous", default="")
    resolve.add_argument("--following", default="")
    resolve.add_argument(
        "--format", choices=["json", "ssml", "misaki", "espeak"], default="json"
    )
    fit = subs.add_parser("train")
    fit.add_argument("data")
    score = subs.add_parser("evaluate")
    score.add_argument("data")
    score.add_argument("--model", type=Path)
    score.add_argument("--by-word", action="store_true")
    for sub in (resolve, score):
        sub.add_argument("--rules", type=Path)
    learn = subs.add_parser(
        "improve", help="Discover and check rules on labeled examples"
    )
    learn.add_argument("train")
    learn.add_argument("dev")
    learn.add_argument("output", type=Path)
    learn.add_argument("--protect", required=True)
    learn.add_argument("--rules", type=Path, default=DATA / "rules.tsv")
    learn.add_argument("--model", type=Path)
    args = parser.parse_args()
    if args.cmd == "improve":
        weights = (
            json.loads(args.model.read_text(encoding="utf-8")) if args.model else None
        )
        print(
            json.dumps(
                improve(
                    args.train, args.dev, args.protect, args.rules, args.output, weights
                ),
                indent=2,
                ensure_ascii=False,
            )
        )
        return
    custom = {"rules": args.rules} if getattr(args, "rules", None) else {}
    if args.cmd == "resolve":
        t = sys.stdin.read() if args.text is None else args.text
        ctx = {"previous": args.previous, "following": args.following}
        profile = (
            json.loads(args.profile.read_text(encoding="utf-8")) if args.profile else {}
        )
        if not isinstance(profile, dict) or set(profile) - {"dialect", "features"}:
            parser.error("Only dialect and features are allowed in a speaker profile")
        if not isinstance(profile.get("features", {}), dict):
            parser.error("Speaker features must be a JSON object")
        if args.dialect:
            profile["dialect"] = args.dialect
        weights = (
            json.loads(args.model.read_text(encoding="utf-8")) if args.model else None
        )
        r = Resolver(**custom, **profile, accent=args.accent, model=weights)
        if args.cmu and r.dialect != "en-US":
            parser.error("CMUdict supplies US English only")
        if args.cmu:
            if args.format != "json":
                parser.error("--cmu requires JSON output")
            print(
                json.dumps(
                    list(align(r, load_cmu(args.cmu), t, **ctx)),
                    ensure_ascii=False,
                    indent=2,
                )
            )
            return
        if args.format != "json":
            print(r.render(t, format=args.format, **ctx))
            return
        out = [d.as_dict() for d in r.resolve(t, **ctx)]
    elif args.cmd == "train":
        out = train(examples(args.data))
    else:
        m = json.loads(args.model.read_text(encoding="utf-8")) if args.model else None
        out = evaluate(Resolver(**custom), examples(args.data), m)
        if not args.by_word:
            out = {k: v for k, v in out.items() if k in ("all", "dictionary")}
    print(
        json.dumps(out, ensure_ascii=False, indent=None if args.cmd == "train" else 2)
    )


if __name__ == "__main__":
    main()
