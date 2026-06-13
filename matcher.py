import os
import tree_sitter_languages
from tree_sitter import Tree

# Find all occurrences in the AST tree that violate the given rule
def find_violations(tree: Tree, file_content_bytes: bytes, rule: dict, filename: str = "unknown") -> list[dict]:
    violations = []
    
    # Map file extensions to language names supported by tree-sitter-languages
    ext_map = {
        ".py": "python",
        ".js": "javascript"
    }
    
    # Detect language name from file extension
    _, ext = os.path.splitext(filename)
    lang_name = ext_map.get(ext)
    
    # Fallback to the first language in the rule definition if extension is not recognized
    if not lang_name:
        langs = rule.get("languages", [])
        lang_name = langs[0] if langs else "python"
        
    try:
        # Load the tree-sitter language object
        lang = tree_sitter_languages.get_language(lang_name)
        
        # Compile the AST query pattern from the rule definition
        query = lang.query(rule["ast_query"])
    except Exception:
        # If query compilation fails for the language (e.g. invalid query syntax), skip
        return []

    # Retrieve all matched nodes and their capture tags from the AST
    captures = query.captures(tree.root_node)
    
    # Split the raw file content bytes into lines for line text lookup
    file_lines = file_content_bytes.split(b"\n")
    
    # Loop through each captured node to check for policy violations
    for node, _ in captures:
        # Decode the text of the matched node
        node_text = node.text.decode("utf-8", errors="ignore")
        
        # Check if the node text matches the condition specified in the rule
        if rule["condition"] in node_text:
            # Determine the 1-indexed line number of the violation
            row = node.start_point[0]
            line_number = row + 1
            
            # Retrieve the exact text content of the violating line
            if row < len(file_lines):
                line_content = file_lines[row].decode("utf-8", errors="ignore").rstrip("\r")
            else:
                line_content = ""
                
            # Append the violation information to the results list
            violations.append({
                "filename": filename,
                "line_number": line_number,
                "line_content": line_content,
                "rule_id": rule.get("rule_id"),
                "fix_instruction": rule.get("fix_instruction")
            })
            
    return violations
