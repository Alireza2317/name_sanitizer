# name_sanitizer 🔧

A small command-line utility to batch-rename files and directories by replacing specific characters (e.g., spaces) in their names.

## Key features ✅

- Dry-run mode to preview changes before applying them
- Can operate non-recursively or recursively
- Safe: renames files and directories in correct order to avoid conflicts

## Usage

Run directly with Python:

```bash
python name_sanitizer.py /path/to/dir --chars ' -' --replacement '_' --apply
```

Examples:

- Dry run (default):
  ```bash
  python name_sanitizer.py /path/to/dir --chars ' ' --replacement '_'
  # Shows what would be renamed without applying changes
  ```

- Apply changes:
  ```bash
  python name_sanitizer.py /path/to/dir --chars ' ' --replacement '_' --apply
  ```

- Recursive:
  ```bash
  python name_sanitizer.py /path/to/dir -r --chars ' ' --replacement '_' --apply
  ```

## Options

- `path` (positional) — Directory to scan
- `--chars` — String of characters (like ' ' or ' -') to replace (default: space)
- `--replacement` — Character to replace with (default: `_`)
- `-r, --recursive` — Scan directories recursively
- `--apply` — Apply the changes (omit to run in dry-run mode)

## Notes

- The script renames children before their parent directories to avoid path issues.
- In dry-run mode no changes are written; use `--apply` to persist changes.
