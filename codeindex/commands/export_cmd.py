#!/usr/bin/env python3
"""
Export command - Export index data in various formats.
"""

import sys
import json
import csv
import os
import io

from codeindex.engine import SearchIndex


def run_export(args):
    """Execute the export command."""
    index_dir = args.index_dir

    if not os.path.isdir(index_dir):
        print(f"❌ Error: Index not found at '{index_dir}'.", file=sys.stderr)
        sys.exit(1)

    try:
        index = SearchIndex.load(index_dir)
    except FileNotFoundError as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.format == "json":
        _export_json(index, args.output)
    elif args.format == "markdown":
        _export_markdown(index, args.output)
    elif args.format == "csv":
        _export_csv(index, args.output)


def _export_json(index, output_path):
    """Export index data as JSON."""
    data = {
        "stats": index.get_stats(),
        "files": [],
    }

    for filepath, entry in index.files.items():
        data["files"].append({
            "path": filepath,
            "language": entry.language,
            "lines": entry.lines_count,
            "functions": [{"name": n, "signature": s, "line": l} for n, s, l in entry.functions],
            "classes": [{"name": n, "type": t, "line": l} for n, t, l in entry.classes],
            "imports": entry.imports[:20],
        })

    content = json.dumps(data, indent=2, ensure_ascii=False)

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ Exported to {output_path}")
    else:
        print(content)


def _export_markdown(index, output_path):
    """Export index data as Markdown."""
    lines = []
    stats = index.get_stats()

    lines.append("# CodeIndex-CLI - Repository Analysis Report\n")
    lines.append(f"**Repository:** `{stats['repository_path']}`\n")
    lines.append(f"**Files:** {stats['total_files']} | **Tokens:** {stats['total_tokens']:,} | **Unique Terms:** {stats['unique_tokens']:,}\n")
    lines.append("---\n")

    # Language distribution
    lines.append("## 🌐 Language Distribution\n")
    lines.append("| Language | Files | Percentage |")
    lines.append("|----------|-------|------------|")
    sorted_langs = sorted(stats['languages'].items(), key=lambda x: x[1], reverse=True)
    for lang, count in sorted_langs:
        pct = count / stats['total_files'] * 100 if stats['total_files'] > 0 else 0
        lines.append(f"| {lang} | {count} | {pct:.1f}% |")
    lines.append("")

    # Functions
    lines.append("## ⚡ Functions\n")
    func_count = 0
    for filepath, entry in sorted(index.files.items()):
        for name, sig, line in entry.functions:
            lines.append(f"- `{name}` in `{filepath}:{line}` — `{sig}`")
            func_count += 1
            if func_count >= 200:
                lines.append("\n> ... and more (showing top 200)\n")
                break
    lines.append("")

    # Classes
    lines.append("## 🏗️ Classes & Interfaces\n")
    class_count = 0
    for filepath, entry in sorted(index.files.items()):
        for name, ctype, line in entry.classes:
            lines.append(f"- `{name}` ({ctype}) in `{filepath}:{line}`")
            class_count += 1
            if class_count >= 100:
                lines.append("\n> ... and more (showing top 100)\n")
                break
    lines.append("")

    content = "\n".join(lines)

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ Exported to {output_path}")
    else:
        print(content)


def _export_csv(index, output_path):
    """Export index data as CSV."""
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["File Path", "Language", "Lines", "Functions", "Classes", "Imports"])

    for filepath, entry in sorted(index.files.items()):
        funcs = "; ".join(f[0] for f in entry.functions[:10])
        classes = "; ".join(f[0] for f in entry.classes[:10])
        imports = "; ".join(entry.imports[:10])
        writer.writerow([filepath, entry.language, entry.lines_count, funcs, classes, imports])

    content = output.getvalue()

    if output_path:
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write(content)
        print(f"✅ Exported to {output_path}")
    else:
        print(content)
