import re

def is_valid_course_code(code: str) -> bool:
    pattern = r"^[A-Z]{2,3}\d{3}$"
    
    return bool(re.fullmatch(pattern, code))

# --- Test Cases ---
print(is_valid_course_code("TEC001"))  
print(is_valid_course_code("AU006"))   

print(is_valid_course_code("A001"))    
print(is_valid_course_code("COMP001")) 
print(is_valid_course_code("TEC01"))   
print(is_valid_course_code("tec001"))  
print(is_valid_course_code(" TEC001")) 
