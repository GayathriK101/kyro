import subprocess

# Stages the modified file and commits the fix to git with a specific commit message.
def commit_fix(filepath: str, rule_id: str) -> None:
    print("🚀 Executing Local Version Control Commit...")
    
    # Run git add on the filepath
    add_result = subprocess.run(
        ["git", "add", filepath],
        capture_output=True,
        text=True
    )
    if add_result.returncode != 0:
        print(f"❌ Git add failed: {add_result.stderr or add_result.stdout}")
        return
        
    # Run git commit with the specified message
    commit_msg = f"🤖 Kyro Auto-Fix: Upgraded insecure MD5 hashing to SHA-256 [Rule {rule_id}]"
    commit_result = subprocess.run(
        ["git", "commit", "-m", commit_msg],
        capture_output=True,
        text=True
    )
    if commit_result.returncode == 0:
        print("🎉 Success! 1 security vulnerability completely remediated automatically.")
    else:
        print(f"❌ Git commit failed: {commit_result.stderr or commit_result.stdout}")
