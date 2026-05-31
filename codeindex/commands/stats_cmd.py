#!/usr/bin/env python3
"""
Stats command - Show index statistics.
"""

import sys
import os

from codeindex.engine import SearchIndex


def run_stats(args):
    """Execute the stats command."""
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

    stats = index.get_stats()

    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║          📊 CodeIndex-CLI - Index Statistics            ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print(f"║  📂 Repository:  {stats['repository_path']:<40s} ║")
    print(f"║  📁 Files:      {stats['total_files']:<40d} ║")
    print(f"║  🔤 Tokens:     {stats['total_tokens']:<40,d} ║")
    print(f"║  📋 Unique:     {stats['unique_tokens']:<40,d} ║")
    print(f"║  📏 Avg Length:  {stats['avg_doc_len']:<40.1f} ║")
    print(f"║  ⏱️  Index Time: {stats['index_time']:<40s} ║")
    print("╠══════════════════════════════════════════════════════════╣")

    if stats['languages']:
        print("║  🌐 Language Distribution:                                ║")
        sorted_langs = sorted(stats['languages'].items(), key=lambda x: x[1], reverse=True)
        for lang, count in sorted_langs[:10]:
            pct = count / stats['total_files'] * 100 if stats['total_files'] > 0 else 0
            bar = "█" * int(pct / 3)
            print(f"║    {lang:15s} {count:4d} ({pct:5.1f}%) {bar:<15s} ║")
        if len(sorted_langs) > 10:
            remaining = sum(c for _, c in sorted_langs[10:])
            print(f"║    {'Other':15s} {remaining:4d}                          ║")

    print("╚══════════════════════════════════════════════════════════╝")
    print()
