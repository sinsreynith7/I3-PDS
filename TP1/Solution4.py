#Problem 4 : Type-Conversion Detective
def safe_int(text):
    text = text.strip()
    if text.lstrip("-").isdigit():
        return int(text)
    try:
        return int(float(text))
    except ValueError:
        return None

for sample in ["42", " -8", "3.9", "abc", ""]:
    print(repr(sample), "->", safe_int(sample))

user_input1 = input("Enter the first number: ")
user_input2 = input("Enter the second number: ")

num1 = safe_int(user_input1)
num2 = safe_int(user_input2)
if num1 is not None and num2 is not None:
    sum = num1 + num2
    print(f"The sum of {num1} and {num2} is: {sum}")
else:
    print("Friendly message: One or both of your inputs are not valid numbers!")