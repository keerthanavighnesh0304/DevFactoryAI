
def apply_approved_fixes(
    implementation: dict,
    debugging_report: dict,
    approved: bool = False
) -> dict:
    """
    Apply approved debugging fixes to an implementation.

    This function updates the in-memory implementation only.
    It does not write anything to disk.
    """

    # 1. Check explicit approval
    if approved is not True:
        raise PermissionError(
            "Fixes cannot be applied without explicit approval."
        )

    # 2. Validate inputs
    if not isinstance(implementation, dict):
        raise ValueError("Implementation must be a dictionary.")

    if not isinstance(debugging_report, dict):
        raise ValueError("Debugging report must be a dictionary.")

    files = implementation.get("files")
    fixes = debugging_report.get("fixes")

    if not isinstance(files, list) or not files:
        raise ValueError("No implementation files provided.")

    if not isinstance(fixes, list):
        raise ValueError("Invalid debugging fixes.")

    # 3. Create a copy of the original implementation
    updated_implementation = {
        **implementation,
        "files": [dict(file) for file in files]
    }

    # 4. Build a lookup of existing files
    file_lookup = {}

    for file in updated_implementation["files"]:
        if not isinstance(file, dict):
            raise ValueError("Invalid implementation file.")

        path = file.get("path")
        content = file.get("content")

        if not isinstance(path, str) or not path.strip():
            raise ValueError("Invalid original file path.")

        if not isinstance(content, str):
            raise ValueError("Invalid original file content.")

        if path in file_lookup:
            raise ValueError(f"Duplicate original file: {path}")

        file_lookup[path] = file

    # 5. Validate all proposed fixes before applying any
    seen_paths = set()

    for fix in fixes:
        if not isinstance(fix, dict):
            raise ValueError("Invalid fix entry.")

        path = fix.get("file_path")
        corrected_content = fix.get("corrected_content")
        finding_ids = fix.get("finding_ids")

        if not isinstance(path, str) or not path.strip():
            raise ValueError("Invalid fix file path.")

        if path not in file_lookup:
            raise ValueError(
                f"Fix references an unknown file: {path}"
            )

        if path in seen_paths:
            raise ValueError(
                f"Multiple fixes found for the same file: {path}"
            )

        if not isinstance(corrected_content, str) or not corrected_content.strip():
            raise ValueError("Corrected content cannot be empty.")

        if not isinstance(finding_ids, list) or not finding_ids:
            raise ValueError("Fix must contain finding IDs.")

        if not all(
            isinstance(item, str) and item.strip()
            for item in finding_ids
        ):
            raise ValueError("Invalid finding IDs.")

        seen_paths.add(path)

    # 6. Apply the validated corrections to the copied implementation
    for fix in fixes:
        path = fix["file_path"]

        file_lookup[path]["content"] = fix["corrected_content"]

    return updated_implementation
