import re

def is_valid_hex_color(color_code: str) -> bool:
    pattern = r"^#[A-Fa-f0-9]{6}$"

    return bool(re.fullmatch(pattern, color_code))

# --- Test Cases ---
print(is_valid_hex_color("#FFFFFF"))
print(is_valid_hex_color("#ff0000"))
print(is_valid_hex_color("#1a2B3c"))

print(is_valid_hex_color("FFFFFF"))
print(is_valid_hex_color("#FFF")) 
print(is_valid_hex_color("#1234567"))
print(is_valid_hex_color("#12345G"))
print(is_valid_hex_color(" #000000")) 