# Objective

# Build a function that greets a user based on their age.

# User Stories

# You should define a function named greet_user.

# The function should take two arguments: name (string) and age (integer).

# If age is less than 18, the function should return "Hello <name>, you are underage."

# If age is 18 or older, the function should return "Hello <name>, you are an adult."

# The function should return a string and should not print anything.

# Tests

# greet_user("Ana", 15) should return "Hello Ana, you are underage."

# greet_user("Budi", 21) should return "Hello Budi, you are an adult."

def greet_user(name, age):
    if not isinstance(name, str):
        raise TypeError("Name must be a string")
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 18:
        return f"Hello {name}, you are underage."
    else:
        return f"Hello {name}, you are an adult."
    
ana = greet_user("Ana", 15)
budi = greet_user("Budi", 21)

print(ana)
print(budi)