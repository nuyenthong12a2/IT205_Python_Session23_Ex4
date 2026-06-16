import random 
import string 

def generate_assignment_code():
    characters = string.ascii_uppercase + string.digits
    random_code = ''.join(random.choices(characters, k=4))
    
    assignment_code = f"PY-{random_code}"
    
    print("--- SINH MÃ BÀI TẬP ---")
    print(f"Mã bài tập của bạn là: {assignment_code}")