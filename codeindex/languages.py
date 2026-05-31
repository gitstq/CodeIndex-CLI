#!/usr/bin/env python3
"""
Language detection and file extension mapping for 40+ programming languages.
"""

# File extension to language mapping
EXTENSION_MAP = {
    # Python
    ".py": "Python",
    ".pyw": "Python",
    ".pyx": "Python",
    ".pyi": "Python",
    # JavaScript
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".mjs": "JavaScript",
    ".cjs": "JavaScript",
    # TypeScript
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".mts": "TypeScript",
    ".cts": "TypeScript",
    # Java
    ".java": "Java",
    # Kotlin
    ".kt": "Kotlin",
    ".kts": "Kotlin",
    # Go
    ".go": "Go",
    # Rust
    ".rs": "Rust",
    # C
    ".c": "C",
    ".h": "C",
    # C++
    ".cpp": "C++",
    ".cc": "C++",
    ".cxx": "C++",
    ".hpp": "C++",
    ".hxx": "C++",
    # C#
    ".cs": "C#",
    # PHP
    ".php": "PHP",
    # Ruby
    ".rb": "Ruby",
    # Swift
    ".swift": "Swift",
    # Objective-C
    ".m": "Objective-C",
    ".mm": "Objective-C",
    # Dart
    ".dart": "Dart",
    # Scala
    ".scala": "Scala",
    # R
    ".r": "R",
    ".R": "R",
    # Lua
    ".lua": "Lua",
    # Perl
    ".pl": "Perl",
    ".pm": "Perl",
    # Shell
    ".sh": "Shell",
    ".bash": "Shell",
    ".zsh": "Shell",
    # PowerShell
    ".ps1": "PowerShell",
    ".psm1": "PowerShell",
    # SQL
    ".sql": "SQL",
    # HTML
    ".html": "HTML",
    ".htm": "HTML",
    # CSS
    ".css": "CSS",
    ".scss": "CSS",
    ".sass": "CSS",
    ".less": "CSS",
    # Vue
    ".vue": "Vue",
    # Svelte
    ".svelte": "Svelte",
    # Markdown
    ".md": "Markdown",
    ".mdx": "Markdown",
    # YAML
    ".yml": "YAML",
    ".yaml": "YAML",
    # JSON
    ".json": "JSON",
    # TOML
    ".toml": "TOML",
    # XML
    ".xml": "XML",
    # GraphQL
    ".graphql": "GraphQL",
    ".gql": "GraphQL",
    # Dockerfile
    "Dockerfile": "Dockerfile",
    # Makefile
    "Makefile": "Makefile",
    # Elixir
    ".ex": "Elixir",
    ".exs": "Elixir",
    # Haskell
    ".hs": "Haskell",
    # Clojure
    ".clj": "Clojure",
    ".cljs": "Clojure",
    # Zig
    ".zig": "Zig",
    # Nim
    ".nim": "Nim",
    # Julia
    ".jl": "Julia",
    # Fortran
    ".f": "Fortran",
    ".f90": "Fortran",
    # COBOL
    ".cob": "COBOL",
    ".cbl": "COBOL",
    # Assembly
    ".asm": "Assembly",
    ".s": "Assembly",
    # Terraform
    ".tf": "Terraform",
    # Nix
    ".nix": "Nix",
}

# Language to comment patterns (for stripping comments)
COMMENT_PATTERNS = {
    "Python": {"line": "#", "block_start": '"""', "block_end": '"""'},
    "JavaScript": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "TypeScript": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Java": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Kotlin": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Go": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Rust": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "C": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "C++": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "C#": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "PHP": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Ruby": {"line": "#", "block_start": "=begin", "block_end": "=end"},
    "Swift": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Dart": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Scala": {"line": "//", "block_start": "/*", "block_end": "*/"},
    "Shell": {"line": "#", "block_start": None, "block_end": None},
    "PowerShell": {"line": "#", "block_start": "<#", "block_end": "#>"},
    "SQL": {"line": "--", "block_start": "/*", "block_end": "*/"},
    "HTML": {"line": None, "block_start": "<!--", "block_end": "-->"},
    "CSS": {"line": None, "block_start": "/*", "block_end": "*/"},
    "Lua": {"line": "--", "block_start": "--[[", "block_end": "]]"},
    "Perl": {"line": "#", "block_start": "=pod", "block_end": "=cut"},
    "Elixir": {"line": "#", "block_start": None, "block_end": None},
    "Haskell": {"line": "--", "block_start": "{-", "block_end": "-}"},
    "Clojure": {"line": ";", "block_start": None, "block_end": None},
    "Zig": {"line": "//", "block_start": None, "block_end": None},
    "Nim": {"line": "#", "block_start": None, "block_end": None},
    "Julia": {"line": "#", "block_start": "#=", "block_end": "=#"},
    "Fortran": {"line": "!", "block_start": None, "block_end": None},
    "Terraform": {"line": "#", "block_start": "/*", "block_end": "*/"},
    "Nix": {"line": "#", "block_start": "/*", "block_end": "*/"},
    "R": {"line": "#", "block_start": None, "block_end": None},
    "Vue": {"line": "//", "block_start": "<!--", "block_end": "-->"},
    "Svelte": {"line": "//", "block_start": "<!--", "block_end": "-->"},
    "GraphQL": {"line": "#", "block_start": '"""', "block_end": '"""'},
    "Assembly": {"line": ";", "block_start": None, "block_end": None},
}

# Language to keyword patterns for structural analysis
LANGUAGE_KEYWORDS = {
    "Python": [
        "def", "class", "import", "from", "return", "if", "else", "elif",
        "for", "while", "try", "except", "finally", "with", "as", "async",
        "await", "yield", "lambda", "raise", "assert", "global", "nonlocal",
        "pass", "break", "continue", "and", "or", "not", "in", "is",
    ],
    "JavaScript": [
        "function", "class", "const", "let", "var", "return", "if", "else",
        "for", "while", "switch", "case", "break", "continue", "try", "catch",
        "finally", "throw", "new", "this", "import", "export", "default",
        "async", "await", "yield", "typeof", "instanceof", "in", "of",
    ],
    "TypeScript": [
        "function", "class", "const", "let", "var", "return", "if", "else",
        "for", "while", "switch", "case", "break", "continue", "try", "catch",
        "finally", "throw", "new", "this", "import", "export", "default",
        "async", "await", "yield", "typeof", "instanceof", "interface", "type",
        "enum", "namespace", "declare", "abstract", "implements", "extends",
    ],
    "Java": [
        "public", "private", "protected", "class", "interface", "abstract",
        "static", "final", "void", "return", "if", "else", "for", "while",
        "switch", "case", "break", "continue", "try", "catch", "finally",
        "throw", "new", "this", "super", "import", "package", "extends",
        "implements", "synchronized", "volatile", "transient", "native",
    ],
    "Go": [
        "func", "package", "import", "return", "if", "else", "for", "range",
        "switch", "case", "break", "continue", "go", "chan", "select", "defer",
        "type", "struct", "interface", "map", "var", "const", "make", "new",
        "append", "len", "cap", "nil", "true", "false", "error",
    ],
    "Rust": [
        "fn", "let", "mut", "pub", "struct", "enum", "impl", "trait", "type",
        "use", "mod", "return", "if", "else", "for", "while", "loop", "match",
        "break", "continue", "async", "await", "move", "ref", "self", "super",
        "crate", "where", "dyn", "static", "const", "unsafe",
    ],
    "C": [
        "int", "char", "float", "double", "void", "struct", "union", "enum",
        "typedef", "return", "if", "else", "for", "while", "switch", "case",
        "break", "continue", "do", "default", "sizeof", "static", "extern",
        "const", "unsigned", "signed", "long", "short", "auto", "register",
        "volatile", "goto",
    ],
    "C++": [
        "int", "char", "float", "double", "void", "class", "struct", "union",
        "enum", "namespace", "template", "typename", "public", "private",
        "protected", "virtual", "override", "const", "static", "return",
        "if", "else", "for", "while", "switch", "case", "break", "continue",
        "new", "delete", "this", "try", "catch", "throw", "using", "auto",
        "nullptr", "constexpr", "decltype", "noexcept", "inline", "explicit",
    ],
    "Ruby": [
        "def", "end", "class", "module", "if", "else", "elsif", "unless",
        "while", "until", "for", "do", "begin", "rescue", "ensure", "raise",
        "return", "yield", "block_given", "require", "include", "extend",
        "attr_reader", "attr_writer", "attr_accessor", "self", "super", "nil",
        "true", "false", "and", "or", "not", "lambda", "proc",
    ],
    "PHP": [
        "function", "class", "public", "private", "protected", "static",
        "return", "if", "else", "elseif", "for", "foreach", "while", "switch",
        "case", "break", "continue", "try", "catch", "finally", "throw",
        "new", "echo", "print", "var", "const", "use", "namespace", "require",
        "include", "abstract", "interface", "trait", "extends", "implements",
    ],
    "Swift": [
        "func", "class", "struct", "enum", "protocol", "extension", "let",
        "var", "return", "if", "else", "for", "while", "switch", "case",
        "break", "continue", "guard", "defer", "throw", "try", "catch",
        "import", "typealias", "associatedtype", "public", "private",
        "internal", "fileprivate", "open", "override", "mutating", "init",
        "deinit", "subscript", "optional", "required", "convenience",
    ],
    "Kotlin": [
        "fun", "class", "object", "interface", "val", "var", "return", "if",
        "else", "when", "for", "while", "do", "break", "continue", "try",
        "catch", "finally", "throw", "import", "package", "as", "is",
        "in", "typealias", "data", "sealed", "enum", "annotation", "companion",
        "init", "constructor", "suspend", "inline", "reified", "crossinline",
    ],
    "Dart": [
        "class", "enum", "mixin", "extension", "typedef", "import", "export",
        "library", "part", "return", "if", "else", "for", "while", "do",
        "switch", "case", "break", "continue", "try", "catch", "finally",
        "throw", "rethrow", "new", "const", "final", "var", "late", "static",
        "void", "dynamic", "async", "await", "yield", "get", "set",
    ],
    "Scala": [
        "def", "val", "var", "class", "object", "trait", "case", "match",
        "if", "else", "for", "while", "do", "return", "yield", "import",
        "package", "new", "this", "super", "override", "abstract", "sealed",
        "implicit", "lazy", "final", "private", "protected", "with", "extend",
        "type", "enum", "given", "using", "extension", "then",
    ],
}

# Default keywords for languages not explicitly listed
DEFAULT_KEYWORDS = [
    "function", "class", "def", "return", "if", "else", "for", "while",
    "import", "export", "const", "let", "var", "new", "this", "self",
    "try", "catch", "throw", "async", "await", "public", "private",
    "protected", "static", "void", "null", "true", "false",
]


def detect_language(filepath):
    """Detect the programming language from a file path."""
    filename = os.path.basename(filepath)
    _, ext = os.path.splitext(filepath)

    # Check exact filename matches first (Dockerfile, Makefile)
    if filename in EXTENSION_MAP:
        return EXTENSION_MAP[filename]

    # Check extension
    if ext in EXTENSION_MAP:
        return EXTENSION_MAP[ext]

    return None


def get_keywords(language):
    """Get language-specific keywords for structural analysis."""
    return LANGUAGE_KEYWORDS.get(language, DEFAULT_KEYWORDS)


def get_comment_pattern(language):
    """Get comment patterns for a language."""
    return COMMENT_PATTERNS.get(language, {"line": "#", "block_start": None, "block_end": None})


def get_supported_languages():
    """Get a sorted list of all supported languages."""
    return sorted(set(EXTENSION_MAP.values()))


def get_language_extensions(language):
    """Get all file extensions for a given language."""
    return [ext for ext, lang in EXTENSION_MAP.items() if lang == language]


# Need os import at module level
import os
