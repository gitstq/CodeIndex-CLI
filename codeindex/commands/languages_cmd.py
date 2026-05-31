#!/usr/bin/env python3
"""
Languages command - List supported programming languages.
"""

from codeindex.languages import get_supported_languages, get_language_extensions


def run_languages():
    """Execute the languages command."""
    languages = get_supported_languages()

    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║     🌍 CodeIndex-CLI - Supported Languages                 ║")
    print("╠══════════════════════════════════════════════════════════════╣")

    for i, lang in enumerate(languages, 1):
        extensions = get_language_extensions(lang)
        ext_str = ", ".join(sorted(extensions)[:5])
        if len(extensions) > 5:
            ext_str += f" (+{len(extensions) - 5} more)"
        print(f"║  {i:2d}. {lang:18s} {ext_str:<40s} ║")

    print("╚══════════════════════════════════════════════════════════════╝")
    print(f"\n  📊 Total: {len(languages)} languages supported\n")
