#!/usr/bin/env python3
"""
Tokenizer and text processing utilities for code indexing.
Handles code-aware tokenization, identifier extraction, and text normalization.
"""

import re
import math
import string


# Common English stop words for filtering
STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "is", "it", "as", "be", "was", "were",
    "are", "been", "being", "have", "has", "had", "do", "does", "did",
    "will", "would", "could", "should", "may", "might", "can", "shall",
    "not", "no", "nor", "so", "if", "then", "than", "too", "very",
    "just", "about", "above", "after", "again", "all", "also", "any",
    "because", "before", "between", "both", "each", "few", "more", "most",
    "other", "over", "own", "same", "some", "such", "that", "their",
    "there", "these", "they", "this", "those", "through", "under", "until",
    "up", "when", "where", "which", "while", "who", "whom", "how", "what",
    "here", "only", "into", "during", "out", "we", "you", "he", "she",
    "its", "my", "your", "his", "her", "our", "their",
}


def tokenize_code(text, language=None):
    """
    Tokenize source code text into meaningful tokens.
    
    Handles:
    - CamelCase and snake_case splitting
    - String literal extraction
    - Identifier recognition
    - Keyword preservation
    - Number extraction
    """
    tokens = []

    # Extract string literals (preserve their content as tokens)
    string_pattern = r'(?:"([^"]*)"|\'([^\']*)\')'
    for match in re.finditer(string_pattern, text):
        content = match.group(1) or match.group(2) or ""
        if content and len(content) > 1:
            tokens.extend(split_identifier(content.lower()))

    # Remove string literals and comments for identifier extraction
    clean_text = re.sub(string_pattern, " ", text)

    # Split identifiers using camelCase and snake_case patterns
    # Pattern matches: camelCase, PascalCase, snake_case, kebab-case, CONST_CASE
    identifier_pattern = r'[a-zA-Z_][a-zA-Z0-9_]*'
    for match in re.finditer(identifier_pattern, clean_text):
        identifier = match.group()
        # Split compound identifiers
        sub_tokens = split_identifier(identifier)
        tokens.extend(sub_tokens)

    # Extract numbers
    number_pattern = r'\b\d+\.?\d*\b'
    for match in re.finditer(number_pattern, clean_text):
        tokens.append(match.group())

    # Extract operators and special tokens
    operator_pattern = r'(=>|->|::|\.\.\.|\+\+|--|==|!=|<=|>=|&&|\|\||<<|>>)'
    for match in re.finditer(operator_pattern, clean_text):
        tokens.append(match.group())

    return [t for t in tokens if t and len(t) > 0]


def split_identifier(identifier):
    """
    Split a compound identifier into sub-tokens.

    Examples:
        camelCase -> ["camel", "case"]
        PascalCase -> ["pascal", "case"]
        snake_case -> ["snake", "case"]
        kebab-case -> ["kebab", "case"]
        CONST_CASE -> ["const", "case"]
        HTTPRequest -> ["http", "request"]
        get_user_name -> ["get", "user", "name"]
    """
    # Normalize: replace hyphens with underscores
    normalized = identifier.replace("-", "_")

    # Split on underscores
    parts = normalized.split("_")

    # Further split camelCase parts
    result = []
    for part in parts:
        if not part:
            continue
        # Split camelCase: handle transitions between lowercase and uppercase
        # Also handle consecutive uppercase (HTTP, URL, etc.)
        sub_parts = re.split(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', part)
        if not sub_parts or len(sub_parts) == 1:
            sub_parts = [part]
        result.extend(s.lower() for s in sub_parts if s)

    return result


def tokenize_query(query):
    """
    Tokenize a search query with special handling for code patterns.
    """
    # Handle quoted phrases
    phrases = re.findall(r'"([^"]+)"', query)
    query = re.sub(r'"[^"]+"', "", query)

    # Regular tokenization
    tokens = tokenize_code(query)

    # Add phrase tokens
    for phrase in phrases:
        tokens.append(f'"{phrase}"')
        tokens.extend(split_identifier(phrase.lower()))

    return tokens


def normalize_text(text):
    """
    Normalize text for indexing: lowercase, strip whitespace, normalize unicode.
    """
    # Normalize unicode
    text = text.encode('utf-8', errors='ignore').decode('utf-8')
    # Lowercase
    text = text.lower()
    # Normalize whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    # Remove non-alphanumeric (except spaces and basic punctuation)
    text = re.sub(r'[^\w\s]', ' ', text)
    return text


def compute_tf(tokens):
    """
    Compute term frequency for a list of tokens.
    Returns a dict of {token: frequency}.
    """
    tf = {}
    for token in tokens:
        if token in STOP_WORDS:
            continue
        tf[token] = tf.get(token, 0) + 1
    return tf


def compute_idf(documents):
    """
    Compute inverse document frequency across all documents.
    documents: list of sets, each set containing unique tokens in a document.
    Returns a dict of {token: idf_value}.
    """
    n = len(documents)
    if n == 0:
        return {}

    # Count document frequency for each token
    df = {}
    for doc_tokens in documents:
        for token in doc_tokens:
            df[token] = df.get(token, 0) + 1

    # Compute IDF with smoothing
    idf = {}
    for token, freq in df.items():
        idf[token] = math.log((n + 1) / (freq + 1)) + 1

    return idf


def compute_bm25_scores(query_tokens, doc_tokens, doc_freq, avg_doc_len, k1=1.5, b=0.75):
    """
    Compute BM25 score for a document against a query.
    
    Args:
        query_tokens: List of query tokens
        doc_tokens: Dict of {token: frequency} for the document
        doc_freq: Dict of {token: number of documents containing token}
        avg_doc_len: Average document length across the corpus
        k1: BM25 parameter (term frequency saturation)
        b: BM25 parameter (length normalization)
    
    Returns:
        BM25 score (float)
    """
    score = 0.0
    doc_len = sum(doc_tokens.values())

    for token in query_tokens:
        if token not in doc_tokens:
            continue

        tf = doc_tokens[token]
        df = doc_freq.get(token, 0)
        n = len(doc_freq) if doc_freq else 1

        # IDF component
        idf = math.log((n - df + 0.5) / (df + 0.5) + 1)

        # TF component with length normalization
        tf_norm = (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * doc_len / avg_doc_len))

        score += idf * tf_norm

    return score


def extract_function_signatures(text, language):
    """
    Extract function/method signatures from source code.
    Returns list of (name, signature, line_number) tuples.
    """
    signatures = []

    if language == "Python":
        pattern = r'def\s+(\w+)\s*\(([^)]*)\)'
        for i, match in enumerate(re.finditer(pattern, text)):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2).strip()
            sig = f"def {name}({params})"
            signatures.append((name, sig, line_num))

    elif language in ("JavaScript", "TypeScript"):
        # function declarations
        pattern = r'function\s+(\w+)\s*\(([^)]*)\)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2).strip()
            sig = f"function {name}({params})"
            signatures.append((name, sig, line_num))
        # arrow functions and const functions
        pattern2 = r'(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s+)?(?:\([^)]*\)|\w+)\s*=>'
        for match in re.finditer(pattern2, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            sig = f"const {name} = ..."
            signatures.append((name, sig, line_num))

    elif language in ("Java", "Kotlin", "C#", "Dart"):
        pattern = r'(?:public|private|protected|static|final|abstract|synchronized|native|override|open|lateinit|suspend|inline|companion|internal|external)?\s*(?:[\w<>\[\],\s\?]+\s+)?(\w+)\s*\(([^)]*)\)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            if name in ("if", "for", "while", "switch", "catch", "new", "return", "throw", "class", "interface", "enum"):
                continue
            params = match.group(2).strip()
            sig = f"{name}({params})"
            signatures.append((name, sig, line_num))

    elif language in ("Go"):
        pattern = r'func\s+(?:\([^)]*\)\s+)?(\w+)\s*\(([^)]*)\)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2).strip()
            sig = f"func {name}({params})"
            signatures.append((name, sig, line_num))

    elif language in ("Rust"):
        pattern = r'fn\s+(\w+)\s*\(([^)]*)\)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2).strip()
            sig = f"fn {name}({params})"
            signatures.append((name, sig, line_num))

    elif language in ("C", "C++"):
        pattern = r'(?:[\w\s\*&]+)\s+(\w+)\s*\(([^)]*)\)\s*(?:\{|$)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            if name in ("if", "for", "while", "switch", "return", "sizeof", "class", "struct"):
                continue
            params = match.group(2).strip()
            sig = f"{name}({params})"
            signatures.append((name, sig, line_num))

    elif language == "Ruby":
        pattern = r'def\s+(\w+[\!\?]?)\s*(?:\(([^)]*)\))?'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2) or ""
            sig = f"def {name}({params})"
            signatures.append((name, sig, line_num))

    elif language == "PHP":
        pattern = r'function\s+(\w+)\s*\(([^)]*)\)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2).strip()
            sig = f"function {name}({params})"
            signatures.append((name, sig, line_num))

    elif language == "Swift":
        pattern = r'func\s+(\w+)\s*(?:<[^>]*>)?\s*\(([^)]*)\)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2).strip()
            sig = f"func {name}({params})"
            signatures.append((name, sig, line_num))

    else:
        # Generic pattern for other languages
        pattern = r'(?:function|def|fn|func|sub|proc)\s+(\w+)\s*\(([^)]*)\)'
        for match in re.finditer(pattern, text):
            line_num = text[:match.start()].count('\n') + 1
            name = match.group(1)
            params = match.group(2).strip()
            sig = f"{name}({params})"
            signatures.append((name, sig, line_num))

    return signatures


def extract_class_definitions(text, language):
    """
    Extract class/struct/interface definitions from source code.
    Returns list of (name, type, line_number) tuples.
    """
    definitions = []

    if language == "Python":
        for match in re.finditer(r'class\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            definitions.append((match.group(1), "class", line_num))

    elif language in ("JavaScript", "TypeScript"):
        for match in re.finditer(r'(?:class|interface|type)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            def_type = "class" if "class" in match.group(0) else "interface"
            definitions.append((match.group(1), def_type, line_num))

    elif language in ("Java", "Kotlin", "C#", "Dart"):
        for match in re.finditer(r'(?:class|interface|enum|object|sealed|data\s+class)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            def_type = "class"
            if "interface" in match.group(0):
                def_type = "interface"
            elif "enum" in match.group(0):
                def_type = "enum"
            definitions.append((match.group(1), def_type, line_num))

    elif language in ("Go", "Rust"):
        for match in re.finditer(r'(?:type|struct|enum|trait|impl)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            def_type = "struct"
            if "enum" in match.group(0):
                def_type = "enum"
            elif "trait" in match.group(0):
                def_type = "trait"
            definitions.append((match.group(1), def_type, line_num))

    elif language in ("C", "C++"):
        for match in re.finditer(r'(?:class|struct|union|enum)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            def_type = match.group(0).split()[0]
            definitions.append((match.group(1), def_type, line_num))

    elif language == "Ruby":
        for match in re.finditer(r'(?:class|module)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            def_type = "class" if "class" in match.group(0) else "module"
            definitions.append((match.group(1), def_type, line_num))

    elif language == "PHP":
        for match in re.finditer(r'(?:class|interface|trait)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            def_type = "class" if "class" in match.group(0) else "interface"
            definitions.append((match.group(1), def_type, line_num))

    elif language == "Swift":
        for match in re.finditer(r'(?:class|struct|enum|protocol|extension)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            def_type = match.group(0).split()[0]
            definitions.append((match.group(1), def_type, line_num))

    else:
        # Generic pattern
        for match in re.finditer(r'(?:class|struct|interface|enum|type)\s+(\w+)', text):
            line_num = text[:match.start()].count('\n') + 1
            definitions.append((match.group(1), "class", line_num))

    return definitions


def extract_imports(text, language):
    """
    Extract import/require statements from source code.
    Returns list of import strings.
    """
    imports = []

    if language == "Python":
        for match in re.finditer(r'(?:import|from)\s+([\w.]+)', text):
            imports.append(match.group(1))

    elif language in ("JavaScript", "TypeScript"):
        for match in re.finditer(r'(?:import|require)\s+.*?[\'"]([\w@./-]+)[\'"]', text):
            imports.append(match.group(1))

    elif language in ("Java", "Kotlin"):
        for match in re.finditer(r'import\s+([\w.]+)', text):
            imports.append(match.group(1))

    elif language == "Go":
        for match in re.finditer(r'import\s+(?:\(\s*)?["\']([\w./-]+)["\']', text):
            imports.append(match.group(1))

    elif language in ("C", "C++"):
        for match in re.finditer(r'#include\s*[<"]([\w./-]+)[>"]', text):
            imports.append(match.group(1))

    elif language == "Rust":
        for match in re.finditer(r'use\s+([\w:]+)', text):
            imports.append(match.group(1))

    elif language == "PHP":
        for match in re.finditer(r'(?:use|require|include)\s+([\w\\_]+)', text):
            imports.append(match.group(1))

    elif language == "Swift":
        for match in re.finditer(r'import\s+(\w+)', text):
            imports.append(match.group(1))

    elif language == "Ruby":
        for match in re.finditer(r'(?:require|include|extend)\s+[\'"]?([\w:/]+)[\'"]?', text):
            imports.append(match.group(1))

    else:
        for match in re.finditer(r'(?:import|require|use|include)\s+([\w./:-]+)', text):
            imports.append(match.group(1))

    return imports
