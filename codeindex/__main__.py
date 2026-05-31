#!/usr/bin/env python3
"""
CodeIndex-CLI - Lightweight Terminal AI Code Repository Semantic Indexing & Context Optimization Engine

A zero-dependency CLI tool that indexes code repositories using TF-IDF and BM25 hybrid search,
enabling AI coding assistants to quickly find relevant code context without scanning entire codebases.
"""

import sys
import os

# Ensure the package is importable when running from source
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from codeindex.cli import main

if __name__ == "__main__":
    main()
