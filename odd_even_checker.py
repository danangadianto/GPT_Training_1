# Python code​​​​​​‌‌‌​‌‌​‌‌​‌‌‌‌​​‌‌​​‌​‌‌‌ below
# Use print("messages...") to debug your solution.

show_expected_result = False
show_hints = False

def count_numbers(which, numbers):
    # Your code goes here
    if which not in ("even", "odd"):
        return -1
    
    result = []

    for n in numbers:
        if which == "even" and n % 2 == 0:
            result.append(n)
        elif which == "odd" and n % 2 == 1:
            result.append(n)

    return len(result)


print(count_numbers("even", [2, 5, 20, 30, 55]))
# result 3
print(count_numbers("blarg", [20, 30, 55]))
# result -1 