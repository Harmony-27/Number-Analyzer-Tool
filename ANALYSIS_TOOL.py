num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

if num2 != 0:
    division = num1 / num2
    remainder = num1 % num2
    divisible = remainder == 0
else:
    division, remainder, divisible = "Undefined", "Undefined", "Undefined"

power = num1 ** num2

print("="*50, end="\n\n")
print(f"{' Results ':=^50}", end="\n\n") # Heading
print("="*50, end="\n\n")

print(f"{'Addition':25}: {addition}")
print(f"{'Subtraction':25}: {subtraction}")
print(f"{'Multiplication':25}: {multiplication}")
print(f"{'Division':25}: {division}")
print(f"{'Remainder':25}: {remainder}")
print(f"{'Power':25}: {power}", end="\n\n")

print("Are both numbers equal?", num1 == num2)
print("Is first number greater than second?", num1 > num2)
print("Is first number less than second?", num1 < num2)
print("Is at least one number even?", num1 % 2 == 0 or num2 % 2 == 0)
print("Are both numbers positive?", num1 > 0 and num2 > 0)
print("Is first number divisible by second?", divisible, end="\n\n")

print("="*50, end="\n\n")