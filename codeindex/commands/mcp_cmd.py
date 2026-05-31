#!/usr/bin/env python3
"""
MCP (Model Context Protocol) server command.
Starts a lightweight HTTP server that exposes the index as an MCP-compatible API.
"""

import sys
import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

from codeindex.engine import SearchIndex


class MCPHandler(BaseHTTPRequestHandler):
    """HTTP request handler for MCP API."""

    index = None  # Class-level reference to the search index

    def log_message(self, format, *args):
        """Suppress default logging."""
        pass

    def _send_json(self, data, status=200):
        """Send a JSON response."""
        response = json.dumps(data, indent=2, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):
        """Handle GET requests."""
        parsed = urlparse(self.path)
        path = parsed.path
        params = parse_qs(parsed.query)

        if path == "/":
            self._send_json({
                "name": "CodeIndex-CLI MCP Server",
                "version": "1.0.0",
                "description": "AI Code Repository Semantic Indexing Engine",
                "endpoints": {
                    "/search?q=<query>&top=<n>": "Search the indexed codebase",
                    "/stats": "Get index statistics",
                    "/files": "List all indexed files",
                    "/languages": "Get language distribution",
                    "/health": "Health check",
                },
            })

        elif path == "/health":
            self._send_json({"status": "ok", "files": len(self.index.files)})

        elif path == "/stats":
            self._send_json(self.index.get_stats())

        elif path == "/files":
            files = []
            for filepath, entry in sorted(self.index.files.items()):
                files.append({
                    "path": filepath,
                    "language": entry.language,
                    "lines": entry.lines_count,
                    "functions": [f[0] for f in entry.functions],
                    "classes": [f"{c[0]} ({c[1]})" for c in entry.classes],
                })
            self._send_json({"files": files, "total": len(files)})

        elif path == "/languages":
            stats = self.index.get_stats()
            self._send_json({"languages": stats["languages"]})

        elif path == "/search":
            query = params.get("q", [""])[0]
            top = int(params.get("top", ["10"])[0])

            if not query:
                self._send_json({"error": "Missing 'q' parameter"}, 400)
                return

            results = self.index.search(query, top_n=top)
            output = []
            for score, filepath, entry, highlights in results:
                output.append({
                    "score": round(score, 4),
                    "filepath": filepath,
                    "language": entry.language,
                    "lines": entry.lines_count,
                    "functions": [f[0] for f in entry.functions],
                    "classes": [f"{c[0]} ({c[1]})" for c in entry.classes],
                    "highlights": [
                        {
                            "match_line": h["match_line"],
                            "snippet": "\n".join(h["lines"][:5]),
                        }
                        for h in highlights[:3]
                    ],
                })
            self._send_json({"query": query, "results": output, "total": len(output)})

        else:
            self._send_json({"error": "Not found"}, 404)

    def do_OPTIONS(self):
        """Handle CORS preflight requests."""
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()


def run_mcp(args):
    """Execute the MCP server command."""
    index_dir = args.index_dir

    if not os.path.isdir(index_dir):
        print(f"❌ Error: Index not found at '{index_dir}'.", file=sys.stderr)
        print(f"💡 Run 'codeindex index <path>' first to create an index.", file=sys.stderr)
        sys.exit(1)

    try:
        index = SearchIndex.load(index_dir)
    except FileNotFoundError as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

    MCPHandler.index = index

    server = HTTPServer(("0.0.0.0", args.port), MCPHandler)

    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║     🔌 CodeIndex-CLI MCP Server                         ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print(f"║  🌐 URL:       http://localhost:{args.port:<30d} ║")
    print(f"║  📁 Index:     {index_dir:<40s} ║")
    print(f"║  📁 Files:     {len(index.files):<40d} ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  Endpoints:                                              ║")
    print(f"║    GET /search?q=<query>&top=<n>                         ║")
    print(f"║    GET /stats                                           ║")
    print(f"║    GET /files                                          ║")
    print(f"║    GET /languages                                       ║")
    print(f"║    GET /health                                          ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    print("Press Ctrl+C to stop the server.")
    print()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n🛑 MCP Server stopped.")
        server.server_close()
