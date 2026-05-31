#!/usr/bin/env python3
"""
Core indexing engine for CodeIndex-CLI.
Handles file scanning, tokenization, TF-IDF/BM25 index building, and persistence.
"""

import os
import json
import math
import time
from collections import defaultdict

from codeindex.languages import detect_language, get_keywords, get_comment_pattern
from codeindex.tokenizer import (
    tokenize_code, compute_tf, compute_idf, compute_bm25_scores,
    extract_function_signatures, extract_class_definitions, extract_imports,
    split_identifier, STOP_WORDS,
)


class FileEntry:
    """Represents an indexed file with its metadata and content analysis."""

    def __init__(self, filepath, language, content, tokens, tf, functions, classes, imports, lines_count):
        self.filepath = filepath
        self.language = language
        self.content = content
        self.tokens = tokens
        self.tf = tf
        self.functions = functions
        self.classes = classes
        self.imports = imports
        self.lines_count = lines_count
        self.unique_tokens = set(tokens)

    def to_dict(self):
        """Serialize to dictionary."""
        return {
            "filepath": self.filepath,
            "language": self.language,
            "tokens_count": len(self.tokens),
            "unique_tokens_count": len(self.unique_tokens),
            "functions": [(n, s, l) for n, s, l in self.functions],
            "classes": [(n, t, l) for n, t, l in self.classes],
            "imports": self.imports,
            "lines_count": self.lines_count,
        }


class SearchIndex:
    """
    The main search index containing TF-IDF weights, BM25 parameters,
    and document metadata for semantic code search.
    """

    def __init__(self):
        self.files = {}           # filepath -> FileEntry
        self.idf = {}              # token -> idf value
        self.doc_freq = {}         # token -> number of docs containing it
        self.total_docs = 0
        self.avg_doc_len = 0
        self.total_tokens = 0
        self.language_stats = defaultdict(int)
        self.index_time = 0
        self.repository_path = ""

    def add_file(self, entry):
        """Add a file entry to the index."""
        self.files[entry.filepath] = entry
        self.total_docs += 1
        self.total_tokens += len(entry.tokens)
        self.language_stats[entry.language] += 1

        # Update document frequency
        for token in entry.unique_tokens:
            self.doc_freq[token] = self.doc_freq.get(token, 0) + 1

    def finalize(self):
        """Finalize the index by computing IDF values and average document length."""
        if self.total_docs > 0:
            self.avg_doc_len = self.total_tokens / self.total_docs
            self.idf = compute_idf([f.unique_tokens for f in self.files.values()])

    def search(self, query, top_n=10, weights=None):
        """
        Search the index with a query string.

        Args:
            query: Search query string
            top_n: Number of results to return
            weights: Tuple of (tfidf_weight, bm25_weight, struct_weight)

        Returns:
            List of (score, filepath, highlights) tuples, sorted by score descending
        """
        if weights is None:
            weights = (0.4, 0.4, 0.2)

        query_tokens = tokenize_code(query.lower())
        if not query_tokens:
            return []

        # Also split query into sub-identifiers
        expanded_tokens = []
        for token in query_tokens:
            expanded_tokens.append(token)
            expanded_tokens.extend(split_identifier(token))
        query_tokens = list(set(expanded_tokens))

        results = []

        for filepath, entry in self.files.items():
            # TF-IDF score
            tfidf_score = 0.0
            for token in query_tokens:
                if token in entry.tf and token in self.idf:
                    tfidf_score += entry.tf[token] * self.idf[token]

            # BM25 score
            bm25_score = compute_bm25_scores(
                query_tokens, entry.tf, self.doc_freq, self.avg_doc_len
            )

            # Structural score (function/class name matching)
            struct_score = 0.0
            query_lower = query.lower()
            for func_name, _, _ in entry.functions:
                if query_lower in func_name.lower():
                    struct_score += 2.0
            for class_name, _, _ in entry.classes:
                if query_lower in class_name.lower():
                    struct_score += 3.0

            # Combined score
            total_score = (
                weights[0] * tfidf_score +
                weights[1] * bm25_score +
                weights[2] * struct_score
            )

            if total_score > 0:
                # Generate highlights
                highlights = self._get_highlights(entry, query_tokens)
                results.append((total_score, filepath, entry, highlights))

        # Sort by score descending
        results.sort(key=lambda x: x[0], reverse=True)
        return results[:top_n]

    def _get_highlights(self, entry, query_tokens, context_lines=3):
        """Extract relevant code snippets as highlights."""
        lines = entry.content.split('\n')
        highlights = []
        seen_lines = set()

        for i, line in enumerate(lines):
            line_lower = line.lower()
            matched_tokens = [t for t in query_tokens if t in line_lower]
            if matched_tokens and i not in seen_lines:
                start = max(0, i - context_lines)
                end = min(len(lines), i + context_lines + 1)
                snippet = lines[start:end]
                line_numbers = list(range(start + 1, end + 1))
                highlights.append({
                    "lines": snippet,
                    "line_numbers": line_numbers,
                    "match_line": i + 1,
                    "matched_tokens": matched_tokens[:3],
                })
                for j in range(start, end):
                    seen_lines.add(j)

        return highlights[:5]  # Limit to 5 highlights

    def get_stats(self):
        """Get index statistics."""
        return {
            "total_files": self.total_docs,
            "total_tokens": self.total_tokens,
            "avg_doc_len": round(self.avg_doc_len, 1),
            "unique_tokens": len(self.idf),
            "languages": dict(self.language_stats),
            "index_time": self.index_time,
            "repository_path": self.repository_path,
        }

    def save(self, index_dir):
        """Save the index to disk."""
        os.makedirs(index_dir, exist_ok=True)

        # Save metadata
        meta = {
            "version": "1.0.0",
            "total_files": self.total_docs,
            "total_tokens": self.total_tokens,
            "avg_doc_len": self.avg_doc_len,
            "unique_tokens": len(self.idf),
            "language_stats": dict(self.language_stats),
            "index_time": self.index_time,
            "repository_path": self.repository_path,
        }
        with open(os.path.join(index_dir, "meta.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2, ensure_ascii=False)

        # Save IDF values
        with open(os.path.join(index_dir, "idf.json"), "w", encoding="utf-8") as f:
            json.dump(self.idf, f, ensure_ascii=False)

        # Save document frequency
        with open(os.path.join(index_dir, "doc_freq.json"), "w", encoding="utf-8") as f:
            json.dump(self.doc_freq, f, ensure_ascii=False)

        # Save file entries (without full content to save space)
        files_data = {}
        for filepath, entry in self.files.items():
            files_data[filepath] = {
                **entry.to_dict(),
                "tf": entry.tf,
            }
        with open(os.path.join(index_dir, "files.json"), "w", encoding="utf-8") as f:
            json.dump(files_data, f, indent=2, ensure_ascii=False)

    @classmethod
    def load(cls, index_dir):
        """Load an index from disk."""
        index = cls()

        meta_path = os.path.join(index_dir, "meta.json")
        if not os.path.exists(meta_path):
            raise FileNotFoundError(f"Index not found at {index_dir}")

        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)

        index.total_docs = meta["total_files"]
        index.total_tokens = meta["total_tokens"]
        index.avg_doc_len = meta["avg_doc_len"]
        index.language_stats = defaultdict(int, meta.get("languages", {}))
        index.index_time = meta.get("index_time", 0)
        index.repository_path = meta.get("repository_path", "")

        with open(os.path.join(index_dir, "idf.json"), "r", encoding="utf-8") as f:
            index.idf = json.load(f)

        with open(os.path.join(index_dir, "doc_freq.json"), "r", encoding="utf-8") as f:
            index.doc_freq = json.load(f)

        with open(os.path.join(index_dir, "files.json"), "r", encoding="utf-8") as f:
            files_data = json.load(f)

        for filepath, data in files_data.items():
            entry = FileEntry(
                filepath=data["filepath"],
                language=data["language"],
                content="",
                tokens=[],
                tf=data.get("tf", {}),
                functions=[(n, s, l) for n, s, l in data.get("functions", [])],
                classes=[(n, t, l) for n, t, l in data.get("classes", [])],
                imports=data.get("imports", []),
                lines_count=data.get("lines_count", 0),
            )
            entry.tokens_count = data.get("tokens_count", 0)
            entry.unique_tokens_count = data.get("unique_tokens_count", 0)
            entry.unique_tokens = set(entry.tf.keys())
            index.files[filepath] = entry

        return index


def scan_repository(path, exclude_dirs=None, max_file_size=500000, languages_filter=None):
    """
    Scan a code repository and yield (filepath, language, content) tuples.
    """
    if exclude_dirs is None:
        exclude_dirs = [
            "node_modules", ".git", "__pycache__", "vendor", "dist",
            "build", ".venv", "venv", ".tox", ".mypy_cache", ".pytest_cache",
            "coverage", ".next", ".nuxt", "target", "bin", "obj",
        ]

    abs_path = os.path.abspath(path)
    if not os.path.isdir(abs_path):
        raise NotADirectoryError(f"Not a directory: {abs_path}")

    for root, dirs, files in os.walk(abs_path):
        # Filter out excluded directories
        dirs[:] = [d for d in dirs if d not in exclude_dirs and not d.startswith('.')]

        for filename in sorted(files):
            filepath = os.path.join(root, filename)
            rel_path = os.path.relpath(filepath, abs_path)

            # Skip hidden files
            if filename.startswith('.'):
                continue

            # Check file size
            try:
                file_size = os.path.getsize(filepath)
                if file_size > max_file_size:
                    continue
                if file_size == 0:
                    continue
            except OSError:
                continue

            # Detect language
            language = detect_language(filepath)
            if language is None:
                continue

            # Apply language filter
            if languages_filter and language not in languages_filter:
                continue

            # Read file content
            try:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                yield rel_path, language, content
            except (IOError, OSError):
                continue


def build_index(path, exclude_dirs=None, max_file_size=500000, languages_filter=None,
                 output_dir=".codeindex", verbose=False):
    """
    Build a search index for a code repository.

    Args:
        path: Path to the code repository
        exclude_dirs: List of directory names to exclude
        max_file_size: Maximum file size in bytes
        languages_filter: List of languages to include (None = all)
        output_dir: Directory to save the index
        verbose: Show detailed progress

    Returns:
        SearchIndex object
    """
    start_time = time.time()
    index = SearchIndex()
    index.repository_path = os.path.abspath(path)

    file_count = 0

    for filepath, language, content in scan_repository(
        path, exclude_dirs, max_file_size, languages_filter
    ):
        # Tokenize content
        tokens = tokenize_code(content, language)
        tf = compute_tf(tokens)

        # Extract structural information
        functions = extract_function_signatures(content, language)
        classes = extract_class_definitions(content, language)
        imports = extract_imports(content, language)
        lines_count = content.count('\n') + 1

        # Create file entry
        entry = FileEntry(
            filepath=filepath,
            language=language,
            content=content,
            tokens=tokens,
            tf=tf,
            functions=functions,
            classes=classes,
            imports=imports,
            lines_count=lines_count,
        )

        index.add_file(entry)
        file_count += 1

        if verbose and file_count % 50 == 0:
            print(f"  📄 Indexed {file_count} files...")

    # Finalize the index
    index.finalize()
    index.index_time = round(time.time() - start_time, 2)

    # Save to disk
    index.save(output_dir)

    if verbose:
        print(f"  ✅ Indexed {file_count} files in {index.index_time}s")
        print(f"  📊 {index.total_tokens} tokens, {len(index.idf)} unique terms")

    return index
