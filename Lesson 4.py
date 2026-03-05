import re

def redact_phone_numbers(text: str) -> str:
    pattern = r"\+84\d+|\b\d{10}\b"
    
    redacted_text = re.sub(pattern, "[REDACTED]", text)
    
    return redacted_text

# --- Test Case ---
sample_text = "You may reach Mr. DungDz through his office number: +842439999999 during work hours, or his cell phone number: 0987654321,"

print(redact_phone_numbers(sample_text))
