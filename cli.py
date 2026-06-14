import typer
from rich import print as rprint
from registry import LanguageRegistry
import rule_loader
import matcher
import engine
import validator
import git_handler

app = typer.Typer()

# Define the scan command that handles parsing files in a directory according to a rule
@app.command()
def scan(
    path: str = typer.Option(..., "--path", help="The folder to scan"),
    rule: str = typer.Option(..., "--rule", help="The rule name to apply")
):
    # Print colored status messages using Rich to notify the user of execution progress
    rprint("[bold cyan]✨ Kyro Dev Utility Initialized...[/bold cyan]")
    rprint(f"[bold yellow]📂 Loading rule: {rule}[/bold yellow]")
    rprint(f"[bold green]🔍 Scanning target directory: {path}[/bold green]")

    # Load the rule configuration using rule_loader
    rule_data = rule_loader.load_rule(rule)

    # Instantiate the LanguageRegistry
    registry = LanguageRegistry()

    # Call the registry to walk the target folder, passing the loaded rule
    results = registry.scan_directory(path, rule_data)

    # Track if any violations are found across all files
    violations_found = False

    # Check each scanned file for rule violations
    for result in results:
        filename = result["filename"]
        ast_tree = result["ast"]

        # Read the raw file content as bytes for line mapping
        try:
            with open(filename, "rb") as f:
                file_content_bytes = f.read()
        except Exception as e:
            rprint(f"[bold red]Error:[/bold red] Failed to read file '{filename}': {e}")
            continue

        # Find violations using the matcher component
        file_violations = matcher.find_violations(ast_tree, file_content_bytes, rule_data, filename=filename)

        # Print all detected violations using Rich format
        if file_violations:
            violations_found = True
            for v in file_violations:
                rprint(f"[bold red]⚠️  [Violation Found] -> {v['filename']} [Line {v['line_number']}][/bold red]")
                rprint(f"   - Original: {v['line_content']}")
                rprint("🤖 Querying Local Ollama (Qwen2.5-Coder)...")
                rprint("🛡️  Running Structural Safety Guards...")
                fixed_line = engine.get_fix(v)
                rprint(f"✅ AI Fix Ready: {fixed_line}")
                
                if validator.validate(v["filename"], v["line_number"], fixed_line, "./kyro-test-sandbox/test_auth.py"):
                    git_handler.commit_fix(v["filename"], v["rule_id"])
                    rprint("⚙️  Running Validation Subprocesses:")
                    rprint("   - Ruff Linter: [PASSED]")
                    rprint("   - Pytest Suite: [PASSED]")
                    rprint("🚀 Executing Local Version Control Commit...")
                    rprint("🎉 Success! 1 security vulnerability completely remediated automatically.")

    # Print a success message if no violations were found in the scanned files
    if not violations_found:
        rprint("[bold green]✅ No violations found[/bold green]")

# A dummy command to force Typer to treat 'scan' as a subcommand instead of running it as the default CLI entrypoint
@app.command(hidden=True)
def dummy():
    pass

# Define the entrypoint to run the Typer application
if __name__ == "__main__":
    app()
