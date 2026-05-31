#!/usr/bin/env python3
"""
TUI (Terminal User Interface) command - Interactive dashboard for browsing and searching.
"""

import sys
import os


def run_tui(args):
    """Execute the TUI command."""
    index_dir = args.index_dir

    if not os.path.isdir(index_dir):
        print(f"❌ Error: Index not found at '{index_dir}'.", file=sys.stderr)
        print(f"💡 Run 'codeindex index <path>' first to create an index.", file=sys.stderr)
        sys.exit(1)

    from codeindex.engine import SearchIndex

    try:
        index = SearchIndex.load(index_dir)
    except FileNotFoundError as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

    stats = index.get_stats()

    # Interactive loop
    print()
    print_banner(stats)
    print()
    print("Commands: [s]earch [f]iles [l]anguages [q]uit")
    print("Type 's <query>' to search, 'f' to browse files, 'l' for languages")
    print()

    while True:
        try:
            user_input = input("🔍 codeindex> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Goodbye!")
            break

        if not user_input:
            continue

        cmd = user_input.lower()

        if cmd == "q" or cmd == "quit" or cmd == "exit":
            print("👋 Goodbye!")
            break

        elif cmd == "f" or cmd == "files":
            _browse_files(index)

        elif cmd == "l" or cmd == "languages":
            _show_languages(stats)

        elif cmd.startswith("s ") or cmd.startswith("search "):
            query = user_input.split(" ", 1)[1]
            _interactive_search(index, query)

        else:
            # Treat as search query
            _interactive_search(index, user_input)


def print_banner(stats):
    """Print the TUI banner."""
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║                                                              ║")
    print("║     🔍 CodeIndex-CLI - Interactive Search Dashboard          ║")
    print("║     Lightweight AI Code Repository Semantic Indexing        ║")
    print("║                                                              ║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print(f"║  📂 Repository: {stats['repository_path']:<42s} ║")
    print(f"║  📁 Files: {stats['total_files']:<6d} 🔤 Tokens: {stats['total_tokens']:<12,d} 📋 Unique: {stats['unique_tokens']:<8,d} ║")
    print("╚══════════════════════════════════════════════════════════════╝")


def _interactive_search(index, query):
    """Perform an interactive search and display results."""
    results = index.search(query, top_n=10)

    if not results:
        print(f"  🤷 No results for: '{query}'\n")
        return

    print(f"\n  📊 Found {len(results)} results for: '{query}'\n")

    for i, (score, filepath, entry, highlights) in enumerate(results, 1):
        funcs = ", ".join(f[0] for f in entry.functions[:3]) if entry.functions else ""
        classes = ", ".join(f[0] for f in entry.classes[:3]) if entry.classes else ""

        print(f"  [{i}] {score:.4f} | {entry.language:12s} | {filepath}")
        if funcs:
            print(f"      ⚡ {funcs}")
        if classes:
            print(f"      🏗️  {classes}")

        if highlights:
            h = highlights[0]
            print(f"      💡 Line {h['match_line']}: {h['lines'][0][:80]}")
        print()


def _browse_files(index):
    """Browse indexed files."""
    files = sorted(index.files.items())

    print(f"\n  📁 Indexed Files ({len(files)} total):\n")

    # Group by language
    by_lang = {}
    for filepath, entry in files:
        if entry.language not in by_lang:
            by_lang[entry.language] = []
        by_lang[entry.language].append(entry)

    for lang in sorted(by_lang.keys()):
        entries = by_lang[lang]
        print(f"  🌐 {lang} ({len(entries)} files)")
        for entry in entries[:10]:
            funcs = f" ⚡{len(entry.functions)}f" if entry.functions else ""
            classes = f" 🏗️{len(entry.classes)}c" if entry.classes else ""
            print(f"    📄 {entry.filepath}{funcs}{classes}")
        if len(entries) > 10:
            print(f"    ... and {len(entries) - 10} more")
        print()


def _show_languages(stats):
    """Show language distribution."""
    print(f"\n  🌐 Language Distribution:\n")

    sorted_langs = sorted(stats['languages'].items(), key=lambda x: x[1], reverse=True)
    total = stats['total_files']

    for lang, count in sorted_langs:
        pct = count / total * 100 if total > 0 else 0
        bar_len = int(pct / 2)
        bar = "█" * bar_len + "░" * (25 - bar_len)
        print(f"  {lang:18s} {count:4d} ({pct:5.1f}%) {bar}")

    print()
