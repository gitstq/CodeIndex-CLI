#!/usr/bin/env python3
"""
CLI entry point for CodeIndex-CLI.
Handles command-line argument parsing and dispatches to appropriate subcommands.
"""

import argparse
import sys
import os


def create_parser():
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="codeindex",
        description="🔍 CodeIndex-CLI - Lightweight Terminal AI Code Repository Semantic Indexing Engine",
        epilog="Examples:\n"
               "  codeindex index ./my-project\n"
               "  codeindex search \"authentication middleware\"\n"
               "  codeindex search --top 5 \"database connection pool\"\n"
               "  codeindex stats\n"
               "  codeindex export --format json\n"
               "  codeindex tui\n"
               "  codeindex mcp",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"CodeIndex-CLI v{__import__('codeindex').__version__}"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # index command
    index_parser = subparsers.add_parser(
        "index",
        help="📂 Index a code repository for semantic search",
        description="Scan and index a code repository, building a TF-IDF + BM25 hybrid search index."
    )
    index_parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path to the code repository (default: current directory)"
    )
    index_parser.add_argument(
        "--exclude",
        nargs="*",
        default=["node_modules", ".git", "__pycache__", "vendor", "dist", "build", ".venv", "venv"],
        help="Directory patterns to exclude from indexing"
    )
    index_parser.add_argument(
        "--max-file-size",
        type=int,
        default=500000,
        help="Maximum file size in bytes to process (default: 500KB)"
    )
    index_parser.add_argument(
        "--languages",
        nargs="*",
        default=None,
        help="Specific languages to include (default: all supported)"
    )
    index_parser.add_argument(
        "--output",
        default=".codeindex",
        help="Output directory for index files (default: .codeindex)"
    )
    index_parser.add_argument(
        "--verbose", "-V",
        action="store_true",
        help="Show detailed indexing progress"
    )

    # search command
    search_parser = subparsers.add_parser(
        "search",
        help="🔎 Search the indexed codebase",
        description="Search the indexed codebase using TF-IDF + BM25 hybrid ranking."
    )
    search_parser.add_argument(
        "query",
        help="Search query (natural language or code patterns)"
    )
    search_parser.add_argument(
        "--top", "-n",
        type=int,
        default=10,
        help="Number of top results to return (default: 10)"
    )
    search_parser.add_argument(
        "--index-dir",
        default=".codeindex",
        help="Directory containing the index (default: .codeindex)"
    )
    search_parser.add_argument(
        "--format", "-f",
        choices=["text", "json", "compact"],
        default="text",
        help="Output format (default: text)"
    )
    search_parser.add_argument(
        "--context",
        type=int,
        default=3,
        help="Number of context lines to show around matches (default: 3)"
    )
    search_parser.add_argument(
        "--weights",
        nargs=3,
        type=float,
        default=[0.4, 0.4, 0.2],
        metavar=("TFIDF", "BM25", "STRUCT"),
        help="Search weight distribution: tfidf bm25 struct (default: 0.4 0.4 0.2)"
    )

    # stats command
    stats_parser = subparsers.add_parser(
        "stats",
        help="📊 Show index statistics",
        description="Display statistics about the current index."
    )
    stats_parser.add_argument(
        "--index-dir",
        default=".codeindex",
        help="Directory containing the index (default: .codeindex)"
    )

    # export command
    export_parser = subparsers.add_parser(
        "export",
        help="📤 Export index data",
        description="Export the index data in various formats."
    )
    export_parser.add_argument(
        "--format", "-f",
        choices=["json", "markdown", "csv"],
        default="json",
        help="Export format (default: json)"
    )
    export_parser.add_argument(
        "--output", "-o",
        default=None,
        help="Output file path (default: stdout)"
    )
    export_parser.add_argument(
        "--index-dir",
        default=".codeindex",
        help="Directory containing the index (default: .codeindex)"
    )

    # tui command
    tui_parser = subparsers.add_parser(
        "tui",
        help="🖥️ Launch interactive TUI dashboard",
        description="Launch an interactive terminal UI for browsing and searching the index."
    )
    tui_parser.add_argument(
        "--index-dir",
        default=".codeindex",
        help="Directory containing the index (default: .codeindex)"
    )

    # mcp command
    mcp_parser = subparsers.add_parser(
        "mcp",
        help="🔌 Start MCP server mode",
        description="Start as an MCP (Model Context Protocol) server for AI assistant integration."
    )
    mcp_parser.add_argument(
        "--port", "-p",
        type=int,
        default=8765,
        help="Port for MCP server (default: 8765)"
    )
    mcp_parser.add_argument(
        "--index-dir",
        default=".codeindex",
        help="Directory containing the index (default: .codeindex)"
    )

    # clean command
    clean_parser = subparsers.add_parser(
        "clean",
        help="🧹 Remove index files",
        description="Remove all generated index files."
    )
    clean_parser.add_argument(
        "--index-dir",
        default=".codeindex",
        help="Directory to clean (default: .codeindex)"
    )
    clean_parser.add_argument(
        "--all",
        action="store_true",
        help="Remove index directories in all subdirectories"
    )

    # languages command
    lang_parser = subparsers.add_parser(
        "languages",
        help="🌍 List supported languages",
        description="List all supported programming languages and their file extensions."
    )

    return parser


def main():
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    # Lazy imports to keep startup fast
    try:
        if args.command == "index":
            from codeindex.commands.index_cmd import run_index
            run_index(args)
        elif args.command == "search":
            from codeindex.commands.search_cmd import run_search
            run_search(args)
        elif args.command == "stats":
            from codeindex.commands.stats_cmd import run_stats
            run_stats(args)
        elif args.command == "export":
            from codeindex.commands.export_cmd import run_export
            run_export(args)
        elif args.command == "tui":
            from codeindex.commands.tui_cmd import run_tui
            run_tui(args)
        elif args.command == "mcp":
            from codeindex.commands.mcp_cmd import run_mcp
            run_mcp(args)
        elif args.command == "clean":
            from codeindex.commands.clean_cmd import run_clean
            run_clean(args)
        elif args.command == "languages":
            from codeindex.commands.languages_cmd import run_languages
            run_languages()
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user.")
        sys.exit(130)
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
