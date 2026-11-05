#Problem 5 : Letter Grade
def letter_grade(score):
    if score < 0 or score > 100:
        return "Invalid"
    if score >= 97:
        return "A+"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

for score in [99, 90, 85.5, 72, 60, 59.9, -5, 101]:
    print(f"{score:4} -> {letter_grade(score)}")

print("We must test for A+ before A because Python checks conditions from top to bottom and returns the first true condition. If we swap them, then for score 97 and above will be considered A instead and no one will get A+.")