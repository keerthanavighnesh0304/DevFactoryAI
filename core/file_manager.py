
from pathlib import Path, PurePosixPath, PureWindowsPath


def validate_file_path(relative_path: str, output_root: Path) -> Path:
    """
    Validate a generated relative path and ensure that
    its resolved destination stays inside output_root.
    """

    if not isinstance(relative_path, str) or not relative_path.strip():
        raise ValueError("File path cannot be empty.")

    # Normalize Windows separators to forward slashes
    normalized_path = relative_path.replace("\\", "/")

    posix_path = PurePosixPath(normalized_path)
    windows_path = PureWindowsPath(relative_path)

    # Reject absolute paths and parent-directory traversal
    if (
        posix_path.is_absolute()
        or windows_path.is_absolute()
        or windows_path.drive
        or ".." in posix_path.parts
        or not posix_path.parts
        or ":" in normalized_path
    ):
        raise ValueError(f"Unsafe file path: {relative_path}")

    # Resolve the output directory and proposed destination
    root = output_root.resolve()
    destination = (root / Path(*posix_path.parts)).resolve()

    # Ensure the destination is inside the output directory
    if not destination.is_relative_to(root):
        raise ValueError(f"Path escapes the output directory: {relative_path}")

    return destination


def write_generated_files(
    implementation: dict,
    output_root: str,
    approved: bool = False
) -> list[str]:
    """
    Save generated files after approval and validation.

    Existing files are never overwritten.
    Returns a list of successfully created file paths.
    """

    if not approved:
        raise PermissionError(
            "File creation requires explicit approval."
        )

    if not isinstance(implementation, dict):
        raise ValueError("Implementation must be a dictionary.")

    files = implementation.get("files")

    if not isinstance(files, list) or not files:
        raise ValueError("No generated files were provided.")

    root = Path(output_root).resolve()

    # Validate every file before writing any of them
    validated_files = []
    seen_paths = set()

    for file in files:
        if not isinstance(file, dict):
            raise ValueError("Invalid generated file entry.")

        relative_path = file.get("path")
        content = file.get("content")

        if not isinstance(content, str):
            raise ValueError("File content must be a string.")

        destination = validate_file_path(relative_path, root)

        if destination in seen_paths:
            raise ValueError(f"Duplicate file path: {relative_path}")

        if destination.exists():
            raise FileExistsError(
                f"File already exists: {destination}"
            )

        seen_paths.add(destination)
        validated_files.append((destination, content))

    # Create the output directory
    root.mkdir(parents=True, exist_ok=True)

    created_files = []

    # Write each validated file
    for destination, content in validated_files:
        destination.parent.mkdir(parents=True, exist_ok=True)

        # Exclusive creation: fail if the file already exists
        with destination.open("x", encoding="utf-8") as file:
            file.write(content)

        created_files.append(str(destination))

    return created_files
