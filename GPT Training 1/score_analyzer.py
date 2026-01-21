# Objective

# Analyze a list of numbers and return basic statistics.

# User Stories

# You should define a function named analyze_scores.

# The function should take one argument: a list of integers.

# The function should return a dictionary with the following keys:

# "highest"

# "lowest"

# "average"

# "average" should be the arithmetic mean of the scores.

# You should not use any external libraries.

# Tests

# analyze_scores([80, 90, 70]) should return
# { "highest": 90, "lowest": 70, "average": 80 }

# analyze_scores([100, 100, 100]) should return
# { "highest": 100, "lowest": 100, "average": 100 }

def score_analyzer(scores):
    if not scores:
        return "No scores provided"

    total = 0
    highest = scores[0]
    lowest = scores[0]

    for score in scores:
        total += score

        if score > highest:
            highest = score

        if score < lowest:
            lowest = score

    average = total / len(scores)

    status = "Pass" if average >= 75 else "Fail"

    return {
        "total": total,
        "average": average,
        "highest": highest,
        "lowest": lowest,
        "status": status
    }
