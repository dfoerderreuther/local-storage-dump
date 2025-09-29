#!/usr/bin/env python3
"""
Dump all keys and values from a LevelDB database.
Usage:
    python ldb_dump.py /path/to/leveldb
"""

import sys
import os
import plyvel

def main():
    if len(sys.argv) != 2:
        print("Usage: python ldb_dump.py /path/to/leveldb")
        sys.exit(1)

    db_path = os.path.expanduser(sys.argv[1])

    if not os.path.exists(db_path):
        print(f"Error: Path does not exist: {db_path}")
        sys.exit(1)

    try:
        db = plyvel.DB(db_path, create_if_missing=False)
    except Exception as e:
        print(f"Failed to open LevelDB at {db_path}: {e}")
        sys.exit(1)

    print(f"Dumping LevelDB at: {db_path}")
    print("=" * 60)

    for key, value in db:
        try:
            k = key.decode("utf-8", errors="ignore")
        except:
            k = repr(key)

        try:
            v = value.decode("utf-8", errors="ignore")
        except:
            v = repr(value)

        print(f"KEY: {k}")
        print(f"VALUE: {v}")
        print("-" * 40)

    db.close()

if __name__ == "__main__":
    main()

