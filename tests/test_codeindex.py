#!/usr/bin/env python3
"""
Unit tests for CodeIndex-CLI.
Run with: python -m pytest tests/ -v
Or: python tests/test_codeindex.py
"""

import sys
import os
import json
import tempfile
import shutil

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from codeindex.languages import detect_language, get_keywords, get_supported_languages
from codeindex.tokenizer import tokenize_code, compute_tf, compute_idf, compute_bm25_scores, extract_function_signatures, extract_class_definitions, split_identifier
from codeindex.engine import SearchIndex, FileEntry, build_index, scan_repository


class TestLanguageDetection:
    """Test language detection from file extensions."""

    def test_python(self):
        assert detect_language("main.py") == "Python"
        assert detect_language("app.pyw") == "Python"

    def test_javascript(self):
        assert detect_language("index.js") == "JavaScript"
        assert detect_language("app.jsx") == "JavaScript"

    def test_typescript(self):
        assert detect_language("main.ts") == "TypeScript"
        assert detect_language("app.tsx") == "TypeScript"

    def test_java(self):
        assert detect_language("Main.java") == "Java"

    def test_go(self):
        assert detect_language("main.go") == "Go"

    def test_rust(self):
        assert detect_language("lib.rs") == "Rust"

    def test_cpp(self):
        assert detect_language("main.cpp") == "C++"
        assert detect_language("header.hpp") == "C++"

    def test_dockerfile(self):
        assert detect_language("Dockerfile") == "Dockerfile"

    def test_unknown(self):
        assert detect_language("readme.txt") is None
        assert detect_language("data.bin") is None

    def test_supported_languages_count(self):
        langs = get_supported_languages()
        assert len(langs) >= 40


class TestTokenizer:
    """Test code tokenization."""

    def test_basic_tokenize(self):
        tokens = tokenize_code("def hello_world():")
        assert "hello" in tokens
        assert "world" in tokens

    def test_camel_case_split(self):
        tokens = split_identifier("camelCase")
        assert "camel" in tokens
        assert "case" in tokens

    def test_pascal_case_split(self):
        tokens = split_identifier("PascalCase")
        assert "pascal" in tokens
        assert "case" in tokens

    def test_snake_case_split(self):
        tokens = split_identifier("snake_case")
        assert "snake" in tokens
        assert "case" in tokens

    def test_const_case_split(self):
        tokens = split_identifier("CONST_CASE")
        assert "const" in tokens
        assert "case" in tokens

    def test_http_request_split(self):
        tokens = split_identifier("HTTPRequest")
        assert "http" in tokens
        assert "request" in tokens

    def test_compute_tf(self):
        tokens = ["hello", "world", "hello", "python"]
        tf = compute_tf(tokens)
        assert tf.get("hello", 0) == 2
        assert tf.get("world", 0) == 1

    def test_compute_idf(self):
        docs = [{"hello", "world"}, {"hello", "python"}, {"world", "python"}]
        idf = compute_idf(docs)
        assert "hello" in idf
        assert "world" in idf
        assert "python" in idf

    def test_bm25_scores(self):
        query_tokens = ["hello", "world"]
        doc_tokens = {"hello": 2, "world": 1, "python": 3}
        doc_freq = {"hello": 5, "world": 3, "python": 10, "other": 20}
        score = compute_bm25_scores(query_tokens, doc_tokens, doc_freq, avg_doc_len=10)
        assert score > 0


class TestFunctionExtraction:
    """Test function signature extraction."""

    def test_python_functions(self):
        code = """
def hello(name):
    pass

def get_user_by_id(user_id, active=True):
    return None

class MyClass:
    def method(self, arg1, arg2):
        pass
"""
        funcs = extract_function_signatures(code, "Python")
        assert len(funcs) == 3
        assert funcs[0][0] == "hello"
        assert funcs[1][0] == "get_user_by_id"

    def test_javascript_functions(self):
        code = """
function hello(name) {
    return name;
}

const getUser = (id) => id;
"""
        funcs = extract_function_signatures(code, "JavaScript")
        assert len(funcs) >= 2
        names = [f[0] for f in funcs]
        assert "hello" in names

    def test_go_functions(self):
        code = """
func main() {
    fmt.Println("hello")
}

func addUser(name string) error {
    return nil
}
"""
        funcs = extract_function_signatures(code, "Go")
        assert len(funcs) == 2
        assert funcs[0][0] == "main"


class TestClassExtraction:
    """Test class definition extraction."""

    def test_python_classes(self):
        code = """
class Animal:
    pass

class Dog(Animal):
    pass
"""
        classes = extract_class_definitions(code, "Python")
        assert len(classes) == 2
        assert classes[0][0] == "Animal"
        assert classes[0][1] == "class"

    def test_typescript_interfaces(self):
        code = """
interface User {
    name: string;
}

class Admin implements User {
    name: string;
}
"""
        classes = extract_class_definitions(code, "TypeScript")
        assert len(classes) >= 2


class TestSearchIndex:
    """Test the search index functionality."""

    def test_create_index(self):
        index = SearchIndex()
        assert index.total_docs == 0

    def test_add_file_and_search(self):
        index = SearchIndex()
        entry = FileEntry(
            filepath="test.py",
            language="Python",
            content="def authenticate_user(username, password):\n    return verify(username, password)",
            tokens=["authenticate", "user", "username", "password", "return", "verify"],
            tf={"authenticate": 1, "user": 1, "username": 1, "password": 1, "return": 1, "verify": 1},
            functions=[("authenticate_user", "def authenticate_user(username, password)", 1)],
            classes=[],
            imports=[],
            lines_count=2,
        )
        index.add_file(entry)
        index.finalize()

        results = index.search("authenticate user")
        assert len(results) > 0
        assert results[0][1] == "test.py"

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            index = SearchIndex()
            entry = FileEntry(
                filepath="main.py",
                language="Python",
                content="def main():\n    print('hello')",
                tokens=["main", "print", "hello"],
                tf={"main": 1, "print": 1, "hello": 1},
                functions=[("main", "def main()", 1)],
                classes=[],
                imports=[],
                lines_count=2,
            )
            index.add_file(entry)
            index.finalize()
            index.repository_path = "/test/repo"
            index.index_time = 0.5
            index.save(tmpdir)

            loaded = SearchIndex.load(tmpdir)
            assert loaded.total_docs == 1
            assert "main.py" in loaded.files
            assert loaded.repository_path == "/test/repo"


class TestRepositoryScanning:
    """Test repository scanning and indexing."""

    def test_scan_repository(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test files
            os.makedirs(os.path.join(tmpdir, "src"))
            with open(os.path.join(tmpdir, "src", "main.py"), "w") as f:
                f.write("def main():\n    print('hello')\n")
            with open(os.path.join(tmpdir, "src", "utils.js"), "w") as f:
                f.write("function helper() {\n    return true;\n}\n")

            files = list(scan_repository(tmpdir))
            assert len(files) == 2

    def test_build_index(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            repo_dir = os.path.join(tmpdir, "repo")
            os.makedirs(repo_dir)

            with open(os.path.join(repo_dir, "app.py"), "w") as f:
                f.write("""
def authenticate(username, password):
    '''Verify user credentials'''
    if check_password(username, password):
        return create_session(username)
    return None

def create_session(username):
    '''Create a new user session'''
    return {'user': username, 'token': generate_token()}

class UserManager:
    def get_user(self, user_id):
        return db.query(user_id)
""")

            index_dir = os.path.join(tmpdir, "idx")
            index = build_index(repo_dir, output_dir=index_dir)

            assert index.total_docs == 1
            assert "Python" in index.language_stats

            results = index.search("authenticate user")
            assert len(results) > 0


def run_tests():
    """Run all tests and report results."""
    import traceback

    test_classes = [
        TestLanguageDetection,
        TestTokenizer,
        TestFunctionExtraction,
        TestClassExtraction,
        TestSearchIndex,
        TestRepositoryScanning,
    ]

    total = 0
    passed = 0
    failed = 0
    errors = []

    for cls in test_classes:
        instance = cls()
        methods = [m for m in dir(instance) if m.startswith("test_")]

        for method_name in methods:
            total += 1
            try:
                getattr(instance, method_name)()
                passed += 1
                print(f"  ✅ {cls.__name__}.{method_name}")
            except Exception as e:
                failed += 1
                errors.append((cls.__name__, method_name, str(e)))
                print(f"  ❌ {cls.__name__}.{method_name}: {e}")

    print()
    print("=" * 50)
    print(f"  📊 Test Results: {passed}/{total} passed, {failed} failed")
    print("=" * 50)

    if errors:
        print("\n❌ Failed tests:")
        for cls, method, error in errors:
            print(f"  - {cls}.{method_name}: {error}")

    return failed == 0


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
