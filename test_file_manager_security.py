
from core.file_manager import write_generated_files


# TEST 1: Path traversal
print("\n========== TEST 1: PATH TRAVERSAL ==========")

unsafe_implementation = {
    "files": [
        {
            "path": "../../.env",
            "content": "MALICIOUS CONTENT"
        }
    ]
}

try:
    write_generated_files(
        unsafe_implementation,
        "generated_projects/SecurityTest",
        approved=True
    )
except ValueError as error:
    print("Path traversal blocked:", error)


# TEST 2: Overwriting an existing file
print("\n========== TEST 2: OVERWRITE PROTECTION ==========")

normal_implementation = {
    "files": [
        {
            "path": "README.md",
            "content": "# First version"
        }
    ]
}

output_directory = "generated_projects/OverwriteTest"

# First creation should succeed
write_generated_files(
    normal_implementation,
    output_directory,
    approved=True
)

try:
    # Second creation should fail
    write_generated_files(
        normal_implementation,
        output_directory,
        approved=True
    )
except FileExistsError as error:
    print("Overwrite blocked:", error)


# TEST 3: Approval protection
print("\n========== TEST 3: APPROVAL PROTECTION ==========")

try:
    write_generated_files(
        normal_implementation,
        "generated_projects/ApprovalTest",
        approved=False
    )
except PermissionError as error:
    print("Unapproved write blocked:", error)


print("\n========== SECURITY TESTS COMPLETED ==========")
