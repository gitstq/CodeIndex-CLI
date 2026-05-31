#!/usr/bin/env python3
"""
Search command - Search the indexed codebase.
"""

import sys
import json
import os

from codeindex.engine import SearchIndex


def run_search(args):
    """Execute the search command."""
    index_dir = args.index_dir

    if not os.path.isdir(index_dir):
        print(f"❌ Error: Index not found at '{index_dir}'.", file=sys.stderr)
        print(f"💡 Run 'codeindex index <path>' first to create an index.", file=sys.stderr)
        sys.exit(1)

    try:
        index = SearchIndex.load(index_dir)
    except FileNotFoundError as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

    weights = tuple(args.weights)
    results = index.search(args.query, top_n=args.top, weights=weights)

    if args.format == "json":
        _output_json(results, index)
    elif args.format == "compact":
        _output_compact(results)
    else:
        _output_text(results, index, args.context)


def _output_text(results, index, context_lines):
    """Output search results in human-readable text format."""
    query = sys.argv[sys.argv.index("search") + 1] if "search" in sys.argv else ""

    if not results:
        print("🔍 No results found.")
        return

    print(f"🔍 Found {len(results)} results:\n")

    for i, (score, filepath, entry, highlights) in enumerate(results, 1):
        print(f"{'─' * 60}")
        print(f"  [{i}] Score: {score:.4f}")
        print(f"  📄 {filepath}")
        print(f"  🌐 {entry.language} | {entry.lines_count} lines")

        if entry.functions:
            funcs = [f[0] for f in entry.functions[:5]]
            print(f"  ⚡ Functions: {', '.join(funcs)}")

        if entry.classes:
            classes = [f[0] for f in entry.classes[:5]]
            print(f"  🏗️  Classes: {', '.join(classes)}")

        if highlights:
            print()
            for h in highlights[:2]:
                print(f"  💡 Match at line {h['match_line']}:")
                for line, lineno in zip(h['lines'], h['line_numbers']):
                    marker = " →" if lineno == h['match_line'] else "  "
                    # Truncate long lines
                    display_line = line[:100] + "..." if len(line) > 100 else line
                    print(f"    {marker} {lineno:4d} | {display_line}")

        print()

    print(f"{'─' * 60}")
    print(f"  Total: {len(results)} results")


def _output_json(results, index):
    """Output search results in JSON format."""
    output = []
    for score, filepath, entry, highlights in results:
        result = {
            "score": round(score, 4),
            "filepath": filepath,
            "language": entry.language,
            "lines": entry.lines_count,
            "functions": [f[0] for f in entry.functions],
            "classes": [f"{c[0]} ({c[1]})" for c in entry.classes],
            "imports": entry.imports[:10],
            "highlights": [
                {
                    "match_line": h["match_line"],
                    "matched_tokens": h["matched_tokens"],
                    "snippet": "\n".join(h["lines"]),
                }
                for h in highlights
            ],
        }
        output.append(result)

    print(json.dumps(output, indent=2, ensure_ascii=False))


def _output_compact(results):
    """Output search results in compact format."""
    if not results:
        print("No results found.")
        return

    for i, (score, filepath, entry, _) in enumerate(results, 1):
        funcs = ", ".join(f[0] for f in entry.functions[:3]) if entry.functions else "-"
        print(f"  [{i:2d}] {score:.3f} | {entry.language:12s} | {filepath}")
        if funcs != "-":
            print(f"       ⚡ {funcs}")
