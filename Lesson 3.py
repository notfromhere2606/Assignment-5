import re

def sum_numbers_in_text(text: str) -> int:
    number_strings = re.findall(r"\d+", text)
    
    total = sum(int(num) for num in number_strings)
    
    return total

# --- Test Cases ---
sample_text = "Today is January 16, 2025. The temperature is 11 degrees Celsius."
print(sum_numbers_in_text(sample_text)) 

sample_text_2 = "I bought 3 apples, 12 bananas, and 1 watermelon."
print(sum_numbers_in_text(sample_text_2)) 

sample_text_3 = "There are no numbers here!"
print(sum_numbers_in_text(sample_text_3)) 