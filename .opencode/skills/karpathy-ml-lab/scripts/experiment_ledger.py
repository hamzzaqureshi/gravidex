#!/usr/bin/env python3
"""Standard-library experiment ledger manager for autoresearch results.tsv files.

Subcommands:
  init <path>                 Create a TSV ledger with the canonical header row.
  log <path> --commit ...     Validate and append one experiment row.
  summary <path>              Summarize counts, best kept val_bpb, and peak VRAM.
"""

import argparse
import sys
from pathlib import Path

HEADER = "commit\tval_bpb\tmemory_gb\tstatus\tdescription\n"
VALID_STATUSES = ("keep", "discard", "crash")


def cmd_init(args):
    p = Path(args.ledger)
    if p.exists() and not args.force:
        print(f"Error: {p} already exists (use --force to overwrite).", file=sys.stderr)
        return 1
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(HEADER, encoding="utf-8")
    print(f"Initialized ledger at {p}")
    return 0


def cmd_log(args):
    p = Path(args.ledger)
    if not p.is_file():
        print(f"Error: ledger {p} does not exist. Run 'init' first.", file=sys.stderr)
        return 1
    if args.status not in VALID_STATUSES:
        print(f"Error: status must be one of {VALID_STATUSES}.", file=sys.stderr)
        return 1
    desc = args.description.replace("\t", " ").replace("\n", " ").strip()
    commit = args.commit.strip()[:7]
    row = f"{commit}\t{args.val_bpb:.6f}\t{args.memory_gb:.1f}\t{args.status}\t{desc}\n"
    with open(p, "a", encoding="utf-8") as f:
        f.write(row)
    print(row.strip())
    return 0


def cmd_summary(args):
    p = Path(args.ledger)
    if not p.is_file():
        print(f"Error: ledger {p} does not exist.", file=sys.stderr)
        return 1
    lines = [l for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    if not lines:
        print("Empty ledger.")
        return 1
    rows = lines[1:]
    counts = {s: 0 for s in VALID_STATUSES}
    best = None
    peak_mem = 0.0
    for line in rows:
        parts = line.split("\t", 4)
        if len(parts) < 5:
            continue
        commit, bpb_s, mem_s, status, desc = parts
        if status in counts:
            counts[status] += 1
        bpb = float(bpb_s)
        mem = float(mem_s)
        if mem > peak_mem:
            peak_mem = mem
        if status == "keep" and bpb > 0.0:
            if best is None or bpb < best[1]:
                best = (commit, bpb, mem, desc)

    print(f"Total experiments: {len(rows)}")
    print(f"Keep: {counts['keep']} | Discard: {counts['discard']} | Crash: {counts['crash']}")
    print(f"Peak memory (GB): {peak_mem:.1f}")
    if best:
        print(f"Best kept: {best[0]} val_bpb={best[1]:.6f} memory_gb={best[2]:.1f} ({best[3]})")
    else:
        print("Best kept: none")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Autoresearch results.tsv ledger CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize a new results.tsv ledger")
    p_init.add_argument("ledger")
    p_init.add_argument("--force", action="store_true")
    p_init.set_defaults(func=cmd_init)

    p_log = sub.add_parser("log", help="Append one experiment row")
    p_log.add_argument("ledger")
    p_log.add_argument("--commit", required=True)
    p_log.add_argument("--val-bpb", type=float, required=True)
    p_log.add_argument("--memory-gb", type=float, required=True)
    p_log.add_argument("--status", required=True, choices=VALID_STATUSES)
    p_log.add_argument("--description", required=True)
    p_log.set_defaults(func=cmd_log)

    p_sum = sub.add_parser("summary", help="Summarize experiment ledger")
    p_sum.add_argument("ledger")
    p_sum.set_defaults(func=cmd_summary)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
