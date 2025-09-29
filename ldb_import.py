#!/usr/bin/env python3
"""
Import keys and values from a dump file into a LevelDB database.
Usage:
    python ldb_import.py dump_file.dmp /path/to/leveldb
"""

import sys
import os
import plyvel
import re

def parse_dump_file(dump_path):
    """Parse the dump file and yield (key, value) pairs."""
    with open(dump_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
    
    i = 0
    # Skip header lines
    while i < len(lines) and not lines[i].startswith('KEY:'):
        i += 1
    
    while i < len(lines):
        # Look for KEY: line
        if lines[i].startswith('KEY:'):
            key_line = lines[i].strip()
            key = key_line[5:]  # Remove 'KEY: ' prefix
            
            # Look for VALUE: line
            i += 1
            if i < len(lines) and lines[i].startswith('VALUE:'):
                value_line = lines[i].strip()
                value = value_line[7:]  # Remove 'VALUE: ' prefix
                
                yield key, value
            
            # Skip separator line
            i += 1
            if i < len(lines) and lines[i].startswith('---'):
                i += 1
        else:
            i += 1

def decode_string(s):
    """Decode a string that might be a repr() of bytes."""
    if not s:
        return b''
    
    # Check if it looks like a repr of bytes (starts with b' and ends with ')
    if s.startswith("b'") and s.endswith("'"):
        try:
            # Use ast.literal_eval to safely evaluate the bytes literal
            import ast
            return ast.literal_eval(s)
        except:
            pass
    
    # Try to encode as UTF-8 bytes
    try:
        return s.encode('utf-8')
    except:
        return s.encode('utf-8', errors='ignore')

def main():
    if len(sys.argv) != 3:
        print("Usage: python ldb_import.py dump_file.dmp /path/to/leveldb")
        sys.exit(1)

    dump_path = os.path.expanduser(sys.argv[1])
    db_path = os.path.expanduser(sys.argv[2])

    if not os.path.exists(dump_path):
        print(f"Error: Dump file does not exist: {dump_path}")
        sys.exit(1)

    # Create the database directory if it doesn't exist
    os.makedirs(db_path, exist_ok=True)

    try:
        db = plyvel.DB(db_path, create_if_missing=True)
    except Exception as e:
        print(f"Failed to open/create LevelDB at {db_path}: {e}")
        sys.exit(1)

    print(f"Importing from: {dump_path}")
    print(f"Into LevelDB at: {db_path}")
    print("=" * 60)

    count = 0
    try:
        for key_str, value_str in parse_dump_file(dump_path):
            # Convert strings to bytes
            key_bytes = decode_string(key_str)
            value_bytes = decode_string(value_str)
            
            # Put into database
            db.put(key_bytes, value_bytes)
            count += 1
            
            if count % 1000 == 0:
                print(f"Imported {count} key-value pairs...")

        print(f"Successfully imported {count} key-value pairs")
        
    except Exception as e:
        print(f"Error during import: {e}")
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    main()
