import os
from uuid import uuid4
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




def update_generated_files(
    fixes: list,
    output_root: str,
    allowed_files: list[str],
    approved: bool = False
) -> list[str]:
    """
    Update existing generated files after explicit approval.

    Only files created by the current project can be updated.
    All proposed updates are validated before writing begins.
    """

    # 1. Require explicit approval
    if approved is not True:
        raise PermissionError(
            "Updating files requires explicit approval."
        )

    if not isinstance(fixes, list) or not fixes:
        raise ValueError("No approved fixes were provided.")

    if not isinstance(allowed_files, list) or not allowed_files:
        raise ValueError("No authorized project files provided.")

    root = Path(output_root).resolve()

    # 2. Validate the authorized project files
    allowed_destinations = set()

    for allowed_path in allowed_files:
        resolved_allowed_path = Path(allowed_path).resolve()

        try:
            relative_path = resolved_allowed_path.relative_to(root)
        except ValueError:
            raise PermissionError(
                f"Allowed file is outside the project directory: {allowed_path}"
            )

        destination = validate_file_path(
            relative_path.as_posix(),
            root
        )

        allowed_destinations.add(destination)

    # 3. Validate every proposed update before writing
    validated_updates = []
    seen_paths = set()

    for fix in fixes:
        if not isinstance(fix, dict):
            raise ValueError("Invalid fix entry.")

        relative_path = fix.get("file_path")
        content = fix.get("corrected_content")

        if not isinstance(content, str) or not content.strip():
            raise ValueError("Corrected content cannot be empty.")

        destination = validate_file_path(relative_path, root)

        if destination not in allowed_destinations:
            raise PermissionError(
                f"File is not authorized for updating: {relative_path}"
            )

        if destination in seen_paths:
            raise ValueError(
                f"Duplicate update path: {relative_path}"
            )

        if not destination.exists() or not destination.is_file():
            raise FileNotFoundError(
                f"Generated file does not exist: {destination}"
            )

        seen_paths.add(destination)

        validated_updates.append((destination, content))

    # 4. Write using temporary files and atomic replacement
    updated_files = []
    temporary_files = []

    try:
        for destination, content in validated_updates:
            temporary_path = destination.with_name(
                f".{destination.name}.{uuid4().hex}.tmp"
            )

            temporary_files.append(temporary_path)

            with temporary_path.open(
                "x",
                encoding="utf-8"
            ) as file:
                file.write(content)

            os.replace(temporary_path, destination)

            temporary_files.remove(temporary_path)
            updated_files.append(str(destination))

    finally:
        # Clean up any temporary files left behind
        for temporary_path in temporary_files:
            if temporary_path.exists():
                temporary_path.unlink()

    return updated_files
