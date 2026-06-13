import os
from tree_sitter import Tree
from tree_sitter_languages import get_parser

class LanguageRegistry:
    """
    A registry to manage languages, detect file extensions,
    and parse files into Abstract Syntax Trees (ASTs).
    """

    # Initialize the LanguageRegistry with a dictionary mapping file extensions to language names
    def __init__(self):
        # A dictionary mapping supported file extensions to tree-sitter language names
        self.supported_extensions = {
            ".py": "python",
            ".js": "javascript"
        }

    # Retrieve the language name corresponding to a given file extension
    def get_language(self, file_extension: str) -> str | None:
        return self.supported_extensions.get(file_extension)

    # Read the file contents, detect its language, and parse it into an AST using tree-sitter-languages
    def parse_file(self, filepath: str) -> tuple[Tree | None, bytes | None]:
        # Get the file extension
        _, ext = os.path.splitext(filepath)
        
        # Look up the language name associated with the extension
        lang_name = self.get_language(ext)

        # Print a warning and skip the file if its extension is not supported
        if not lang_name:
            print(f"[Warning] File extension '{ext}' is not supported. Skipping file: {filepath}")
            return None, None

        try:
            # Read the entire file content from disk as bytes
            with open(filepath, "rb") as f:
                content = f.read()

            # Retrieve the appropriate parser for the language
            parser = get_parser(lang_name)

            # Parse the byte content to build the Abstract Syntax Tree
            tree = parser.parse(content)
            return tree, content
        except Exception as e:
            # Print an error if reading or parsing the file fails
            print(f"[Error] Failed to parse file '{filepath}': {e}")
            return None, None

    # Walk through the given directory, parse all supported .py and .js files, and return a list of results
    def scan_directory(self, path: str, rule: dict = None) -> list[dict]:
        results = []
        # Walk recursively through the specified directory
        for root, _, files in os.walk(path):
            for file in files:
                # Construct the full file path
                filepath = os.path.join(root, file)
                _, ext = os.path.splitext(file)

                # Process the file only if its extension is supported (.py or .js)
                if ext in self.supported_extensions:
                    tree, _ = self.parse_file(filepath)
                    if tree is not None:
                        results.append({
                            "filename": filepath,
                            "ast": tree
                        })
        return results
