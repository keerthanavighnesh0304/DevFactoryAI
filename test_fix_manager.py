
from copy import deepcopy

from core.fix_manager import apply_approved_fixes


# Original implementation
implementation = {
    "files": [
        {
            "path": "main.py",
            "content": """
from calculator import add

def main():
    num1 = float(input("First number: "))
    num2 = float(input("Second number: "))
    print(add(num1, num2))
"""
        }
    ],
    "summary": "Original calculator implementation."
}


# Simulated Debugging Agent report
debugging_report = {
    "summary": "Two issues fixed in main.py.",
    "fixes": [
        {
            "finding_ids": ["F1", "F2"],
            "file_path": "main.py",
            "issue": "Subtraction and input validation are missing.",
            "explanation": "Added operation selection and input validation.",
            "corrected_content": """
from calculator import add, subtract

def main():
    choice = input("Choose + or -: ").strip()

    if choice not in ("+", "-"):
        print("Invalid operation.")
        return

    try:
        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))
    except ValueError:
        print("Invalid numeric input.")
        return

    if choice == "+":
        result = add(num1, num2)
    else:
        result = subtract(num1, num2)

    print("Result:", result)
"""
        }
    ]
}


# Keep a copy to check whether the original changes
original_copy = deepcopy(implementation)


# TEST 1: Attempt without approval
print("\n========== TEST 1: WITHOUT APPROVAL ==========")

try:
    apply_approved_fixes(
        implementation,
        debugging_report,
        approved=False
    )
except PermissionError as error:
    print("Approval correctly rejected:", error)


# TEST 2: Apply with approval
print("\n========== TEST 2: WITH APPROVAL ==========")

updated_implementation = apply_approved_fixes(
    implementation,
    debugging_report,
    approved=True
)

print("Approved fixes applied successfully.")

for file in updated_implementation["files"]:
    print("\nFile:", file["path"])
    print(file["content"])


# TEST 3: Verify original implementation is unchanged
print("\n========== TEST 3: ORIGINAL PRESERVED ==========")

if implementation == original_copy:
    print("PASS: Original implementation remains unchanged.")
else:
    print("FAIL: Original implementation was modified.")


# TEST 4: Verify updated implementation contains the fixes
print("\n========== TEST 4: FIX VERIFICATION ==========")

updated_code = updated_implementation["files"][0]["content"]

if "subtract" in updated_code and "except ValueError" in updated_code:
    print("PASS: Both proposed corrections are present.")
else:
    print("FAIL: Expected corrections are missing.")
