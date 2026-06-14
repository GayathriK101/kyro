import requests
import guard

# Sends the code violation to local Ollama model to get a corrected version of the code line.
def get_fix(violation: dict) -> str:
    line_content = violation["line_content"]
    fix_instruction = violation["fix_instruction"]

    system_prompt = (
        "You are a deterministic refactoring engine. \n"
        "You output ONLY the single corrected line of code. \n"
        "Do not chat. Do not add markdown backticks. \n"
        "Do not explain your work."
    )

    user_prompt = (
        f"Rewrite this line to fix the violation.\n"
        f"Fix instruction: {fix_instruction}\n"
        f"Line to fix: {line_content}\n"
        f"Output ONLY the raw replacement line. No markdown. No explanation."
    )

    url = "http://localhost:11434/api/chat"
    payload = {
        "model": "qwen2.5-coder:1.5b",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "stream": False
    }

    last_exception = None
    for attempt in range(1, 4):
        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            
            response_json = response.json()
            raw_response = response_json["message"]["content"]
            
            # Pass to guard.py's check_response() function
            clean_fixed_line = guard.check_response(raw_response)
            return clean_fixed_line
        except (ValueError, requests.RequestException) as e:
            last_exception = e

    raise RuntimeError(
        f"Failed to get a valid fix from Ollama after 3 attempts. Last error: {last_exception}"
    )
