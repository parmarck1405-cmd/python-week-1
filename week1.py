# ==========================================
# Question 1: Python Basics Explanation
# ==========================================
# Official Python Tutorial Link: https://python.org
#
# Explanation:
# In Python, a variable is like a labeled storage container in the computer's memory
# used to store data values (for example, score = 95). A data type defines the kind
# of value a variable holds so Python knows how to work with it. Common data types
# include integers (int for whole numbers), floats (float for decimals), strings
# (str for text), and booleans (bool for True or False). Finally, an if-else statement
# is a conditional tool used for decision-making. It checks whether a specific condition
# is true; if it is, Python runs one block of code, and if it is false, it runs an
# alternative block.


# ==========================================
# Question 2: Simple Calculator Program
# ==========================================
num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero!")
    else:
        print("Result:", num1 / num2)
else:
    print("Invalid operator entered.")


# ==========================================
# Question 3: Student Marks, Percentage, and Grade Program
# ==========================================
sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))
sub4 = float(input("Enter marks for Subject 4: "))
sub5 = float(input("Enter marks for Subject 5: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
percentage = (total / 500) * 100

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print("\n--- Result ---")
print("Total Marks:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
