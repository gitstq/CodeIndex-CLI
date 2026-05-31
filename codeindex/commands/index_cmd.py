#!/usr/bin/env python3
"""
Index command - Scan and index a code repository.
"""

import sys
import os

from codeindex.engine import build_index


def run_index(args):
    """Execute the index command."""
    path = os.path.abspath(args.path)

    if not os.path.isdir(path):
        print(f"❌ Error: '{args.path}' is not a valid directory.", file=sys.stderr)
        sys.exit(1)

    print(f"🔍 CodeIndex-CLI - Indexing repository...")
    print(f"📂 Path: {path}")
    print(f"📁 Output: {args.output}")
    print()

    index = build_index(
        path=path,
        exclude_dirs=args.exclude,
        max_file_size=args.max_file_size,
        languages_filter=args.languages,
        output_dir=args.output,
        verbose=args.verbose,
    )

    stats = index.get_stats()
    print()
    print("=" * 50)
    print("📊 Index Summary")
    print("=" * 50)
    print(f"  📁 Files indexed:    {stats['total_files']}")
    print(f"  🔤 Total tokens:     {stats['total_tokens']:,}")
    print(f"  📋 Unique terms:     {stats['unique_tokens']:,}")
    print(f"  📏 Avg doc length:   {stats['avg_doc_len']}")
    print(f"  ⏱️  Index time:       {stats['index_time']}s")
    print()

    if stats['languages']:
        print("🌍 Language Distribution:")
        sorted_langs = sorted(stats['languages'].items(), key=lambda x: x[1], reverse=True)
        for lang, count in sorted_langs[:15]:
            bar = "█" * min(count, 30)
            print(f"  {lang:20s} {count:4d} {bar}")
        if len(sorted_langs) > 15:
            remaining = sum(c for _, c in sorted_langs[15:])
            print(f"  {'Other':20s} {remaining:4d}")

    print()
    print(f"✅ Index saved to: {args.output}/")
    print(f"💡 Run 'codeindex search \"your query\"' to search the index.")
