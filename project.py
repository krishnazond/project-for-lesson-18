def check_age():
    try:
        age_input = input("Enter your age: ")
        
        if '.' in age_input:
            raise ValueError("Decimal values are not allowed for age.")
        
        age = int(age_input)
        
        if age < 0:
            raise ValueError("Age cannot be negative.")
        
        if age > 150:
            raise ValueError("Age value is unrealistically large.")
        
        if age % 2 == 0:
            print(f"The age {age} is EVEN.")
        else:
            print(f"The age {age} is ODD.")
            
    except ValueError as e:
        print(f"Value Error: {e}")

check_age()