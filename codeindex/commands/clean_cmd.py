#!/usr/bin/env python3
"""
Clean command - Remove index files.
"""

import sys
import os
import shutil


def run_clean(args):
    """Execute the clean command."""
    index_dir = args.index_dir

    if args.all:
        # Find and remove all .codeindex directories
        count = 0
        for root, dirs, files in os.walk("."):
            if ".codeindex" in dirs:
                path = os.path.join(root, ".codeindex")
                shutil.rmtree(path)
                print(f"  🗑️  Removed: {path}")
                count += 1
        if count == 0:
            print("  ℹ️  No .codeindex directories found.")
        else:
            print(f"\n  ✅ Removed {count} index directories.")
    else:
        if os.path.isdir(index_dir):
            shutil.rmtree(index_dir)
            print(f"  🗑️  Removed: {index_dir}")
            print(f"  ✅ Index cleaned successfully.")
        else:
            print(f"  ℹ️  No index found at '{index_dir}'.")
