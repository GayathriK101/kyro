# Validates and cleans the raw response text from the AI refactoring engine.
def check_response(raw_response: str) -> str:
    # Ensure raw_response is a string
    if not isinstance(raw_response, str):
        raise ValueError("The raw response must be a string.")

    # Strip leading/trailing whitespace first to handle outer spaces
    content = raw_response.strip()

    # Strip markdown code fences (``` or ```python) or inline backticks
    if content.startswith("```python"):
        content = content[len("```python"):]
    elif content.startswith("```"):
        content = content[len("```"):]
    elif content.startswith("`"):
        content = content[len("`"):]

    if content.endswith("```"):
        content = content[:-len("```")]
    elif content.endswith("`"):
        content = content[:-len("`")]

    # Strip any leading or trailing whitespace again after removing fences
    clean_response = content.strip()

    # Check that clean_response is not empty
    if not clean_response:
        raise ValueError("The cleaned response is empty.")

    # Check that the cleaned response consists of exactly one line
    lines = clean_response.splitlines()
    if len(lines) != 1:
        raise ValueError(f"The cleaned response contains {len(lines)} lines instead of exactly 1 line.")

    return clean_response
