import os
import json
import sys

# Load a rule configuration from the rules/ directory by name and return it as a dictionary
def load_rule(rule_name: str) -> dict:
    # Build the path to the rule JSON file inside the rules folder
    rules_dir = os.path.join(os.path.dirname(__file__), "rules")
    filepath = os.path.join(rules_dir, f"{rule_name}.json")

    # If the rule file does not exist, print a clear error message and stop execution
    if not os.path.exists(filepath):
        print(f"Error: Rule file '{filepath}' does not exist.")
        sys.exit(1)

    try:
        # Open and load the JSON file contents as a Python dictionary
        with open(filepath, "r", encoding="utf-8") as f:
            rule = json.load(f)
        return rule
    except Exception as e:
        # Print error and exit if JSON parsing or file access fails
        print(f"Error: Failed to read or parse rule file '{filepath}': {e}")
        sys.exit(1)
