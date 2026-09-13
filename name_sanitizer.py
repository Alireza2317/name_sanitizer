import argparse
from pathlib import Path


def sanitize_directory(
    target_dir: Path,
    chars_to_replace: str,
    replace_with: str,
    recursive: bool,
    dry_run: bool,
) -> None:
    """
    Sanitize filenames in the specified directory by replacing unwanted characters.
    """
    if not target_dir.exists() or not target_dir.is_dir():
        print(f"Invalid directory: {target_dir}")
        return

    print("--- Configuration ---")
    print(f"Target:      {target_dir.resolve()}")
    print(f"Replace:     {list(chars_to_replace)} with '{replace_with}'")
    print(f"Recursive:   {recursive}")
    print(
        f"Mode:        {'DRY RUN (No changes will be applied)' if dry_run else 'LIVE (Changes WILL be applied)'}"
    )
    print("-" * 20)

    if recursive:
        all_paths = list(target_dir.rglob("*"))
    else:
        all_paths = list(target_dir.glob("*"))

    # add the path itself
    all_paths.append(target_dir)

    # sort paths to ensure directories are renamed after their contents
    # sort by depth (number of parts in the path)
    sorted_paths = sorted(all_paths, key=lambda p: p.parts, reverse=True)

    renamed_dirs_count: int = 0
    renamed_files_count: int = 0

    for path in sorted_paths:
        original_name = path.name
        new_name = original_name
        original_full_path = path

        # make up the new name
        for char in chars_to_replace:
            new_name = new_name.replace(char, replace_with)

        if new_name:
            new_full_path = original_full_path.with_name(new_name)
        else:
            continue

        # rename if changed
        if original_name != new_name:
            is_directory: bool = path.is_dir()

            if dry_run:
                print(
                    f"[DRY RUN] Would rename: '{original_full_path}' -> '{new_full_path}'"
                )
            else:
                try:
                    path.rename(new_full_path)
                    print(f"✔ Renamed: '{original_full_path}' -> '{new_full_path}'")
                    if is_directory:
                        renamed_dirs_count += 1
                    else:
                        renamed_files_count += 1
                except (OSError, FileNotFoundError) as e:
                    print(f"❌ Error renaming {original_full_path}: {e}")
    if dry_run:
        return

    if (renamed_dirs_count + renamed_files_count) == 0:
        print("No renaming was needed!")
    else:
        output_message = f"✅ Renamed {renamed_files_count} "
        output_message += "file" if renamed_files_count <= 1 else "files"
        output_message += " and "
        output_message += f"{renamed_dirs_count} "
        output_message += "directory." if renamed_dirs_count <= 1 else "directories."
        print(output_message)


def main():
    parser = argparse.ArgumentParser(
        description="Batch rename files by replacing specific characters."
    )

    # Arguments
    parser.add_argument("path", type=str, help="The directory to scan")
    parser.add_argument(
        "--chars",
        type=str,
        default=" ",
        help="String of characters to replace (default: space)",
    )
    parser.add_argument(
        "--replacement",
        type=str,
        default="_",
        help="The character to replace with (default: underscore)",
    )

    # Flags
    parser.add_argument(
        "-r", "--recursive", action="store_true", help="Enable recursive scanning"
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually apply changes (default is Dry Run)",
    )

    args = parser.parse_args()

    sanitize_directory(
        target_dir=Path(args.path),
        chars_to_replace=args.chars,
        replace_with=args.replacement,
        recursive=args.recursive,
        dry_run=not args.apply,
    )


if __name__ == "__main__":
    main()
