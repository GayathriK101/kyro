import subprocess

# Opens a file, replaces the specified line number with the fixed line, preserving its newline character.
def apply_fix(filepath: str, line_number: int, fixed_line: str) -> None:
    print("🔧 Applying In-Place Line Fix...")
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    original_line = lines[line_number - 1]
    if original_line.endswith("\r\n"):
        newline = "\r\n"
    elif original_line.endswith("\n"):
        newline = "\n"
    else:
        newline = ""
        
    # Preserve the leading indentation of the original line
    leading_whitespace = ""
    for char in original_line:
        if char.isspace() and char not in ("\r", "\n"):
            leading_whitespace += char
        else:
            break
            
    clean_fixed = fixed_line.strip()
    lines[line_number - 1] = leading_whitespace + clean_fixed + newline
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.writelines(lines)

# Executes the Ruff linter check on the specified file and reports whether it passed.
def run_linter(filepath: str) -> bool:
    result = subprocess.run(
        ["py", "-3.11", "-m", "ruff", "check", filepath],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("✅ Ruff Linter: [PASSED]")
        return True
    else:
        print("❌ Ruff Linter: [FAILED]")
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr)
        return False

# Executes pytest on the given test file and reports whether all tests passed.
def run_tests(test_filepath: str) -> bool:
    result = subprocess.run(
        ["py", "-3.11", "-m", "pytest", test_filepath, "-v"],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("✅ Pytest Suite: [PASSED]")
        return True
    else:
        print("❌ Pytest Suite: [FAILED]")
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr)
        return False

# Orchestrates the applying of the fix, running the linter, and executing the test suite.
def validate(filepath: str, line_number: int, fixed_line: str, test_filepath: str) -> bool:
    apply_fix(filepath, line_number, fixed_line)
    linter_passed = run_linter(filepath)
    tests_passed = run_tests(test_filepath)
    
    if linter_passed and tests_passed:
        return True
    else:
        print("❌ Validation failed: either the linter or the tests did not pass.")
        return False
