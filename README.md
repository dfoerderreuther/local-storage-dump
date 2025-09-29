# LevelDB Local Storage Dumper

A Python utility to dump all keys and values from LevelDB databases, commonly used by Chrome and other applications for local storage.

## Setup

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Dump LevelDB to file
```bash
python ldb_dump.py /path/to/leveldb > dump.txt
```

### Import dump file to LevelDB
```bash
python ldb_import.py dump.txt /path/to/new/leveldb
```

## Example

```bash
# Dump Chrome's Local Storage
python ldb_dump.py ~/Library/Application\ Support/Google/Chrome/Default/Local\ Storage/leveldb > chrome_storage.dmp

# Import to a new database
python ldb_import.py chrome_storage.dmp ./restored_chrome_db
```

The script safely handles binary data and encoding issues, displaying both keys and values in a readable format.

**Note:** Close Chrome/applications before dumping their databases to avoid lock conflicts.
