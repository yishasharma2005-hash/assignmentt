#to check whether the given number is in between 1 and 100 or not
num = int(input("Enter a number: "))

if 1 <= num <= 100:
    print(f"{num} is between 1 and 100.")
else:
    print(f"{num} is NOT between 1 and 100.")






# to check the  number is even or odd 
num = int(input ("Enter a number: "))
if num % 2 == 0:
  print("The given number is even")
else:
    print("The given number is odd")


 #  to ask the user for a number in range of 1 to 12
 
num = int(input("Enter a number between 1 and 12: "))   
if num == 1:
    print("January")
elif num == 2:
    print("February")
elif num == 3:
    print("March")          
elif num == 4:
    print("April")
elif num == 5:  
    print("May")
elif num == 6:  
    print("June")
elif num == 7:      
    print("July")
elif num == 8:
    print("August")
elif num == 9:
    print("September")
elif num == 10:
    print("October")
elif num == 11:
    print("November")
elif num == 12:
    print("December")
else:   print("Invalid input. Please enter a number between 1 and 12.") 



# to ask to enter marks and print the corresponding grade
marks = int(input("Enter your marks: "))

if marks < 25:
    print("Grade = F")
elif marks < 45:
    print("Grade = E")
elif marks < 50:
    print("Grade = D")
elif marks < 60:
    print("Grade = C")
elif marks <= 80:
    print("Grade = B")
else:
    print("Grade = A")



# to check whether a number is divisible by 7 or not
num=int(input("Enter a number"))
if num%7==0:
    print("The given number is divisible by 7")
else:
    print("The given number is not divisible by 7")



# to accept two numbers and mathmatical operators and perform operators accordingly
def calculate(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Cannot divide by zero!"
    else:
        return "Error: Invalid operator!"
    
num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))
operator = input("Enter operator (+, -, *, /): ")

result = calculate(num1, num2, operator)
print(f"Your Answer is: {result}")



# to write a python program to check car loan eligibility
salary=int(input("Enter your salary"))
credit_score=int(input("Enter your credit score"))
if salary >=50000 and credit_score >=700:
    print("Eligible")
else:
    print("Not eligible")


# to write a python program that takes integer input n n 
a=int(input("Enter an integer:"))
if a%3==0 and a%5==0:
    print("FizzBuzz")
elif a%5==0:
    print("Buzz")
elif a%3==0:
    print("Fizz")
else:
    print("a")



# to write a python program that takes a charachter input and checks its vowel or consonanr
word=input("Enter a character").lower()
if word in "aeiou":
    print("The character is vowel")
else:
    print("The character is consonant")


# to write a Python program to input marks and determine the grade based on conditions
marks = float(input("Enter your marks: "))

if marks >= 90 and marks <= 100:
    print("Grade: A")
elif marks >= 80 and marks <= 89:
    print("Grade: B")
elif marks >= 70 and marks <= 79:
    print("Grade: C")
elif marks < 70:
    print("Grade: Fail")
else:
    print("Invalid marks! Please enter marks between 0 and 100")


# to write a Python program to categorize a person’s age
age=int(input("Enter your age:"))
if age<13 :
    print("Child")
elif 13<=age<=19:
    print("Teenager")
else: #age>19
    print("Adult")


# to write a Python program to check if a given character is uppercase, lowercase, or a digit
char = input("Enter a character: ")

if char.isupper():
    print("Uppercase")
elif char.islower():
    print("Lowercase")
elif char.isdigit():
    print("Digit")
else:
    print("Other character (special symbol or space)")



# to write a Python program that takes a color as input and outputs the corresponding action
color=input("Enter a color (Red,Yellow,Green):")
if color=="Red":
    print("Stop")
elif color=="Yellow":
    print("Get Ready")
elif color=="Green":
    print("Go")
else:
    print("Invalid color")



# to write  a Python program to check eligibility for a job based on age and experience

age=int(input("Enter your age:"))
experience=int(input("Enter your years of experience:"))           
if age>=18 and experience>=2:
    print("Eligible for the job")
else:
    print("Not eligible for the job")



 #to write a Python program to give advice based on the temperature

temp = float(input("Enter the temperature in °C: "))

if temp > 30:
    print("It's hot, stay hydrated!")
elif 15 <= temp <= 30:
    print("Enjoy the weather!")
else:  # temp < 15
    print("It's cold, wear warm clothes!")



# to write a Python program that takes a menu option ("Pizza", "Burger", "Pasta") and prints its price
menu = input("Enter a menu option (Pizza, Burger, Pasta): ")

if menu == "Pizza":
    print("Price: $10")
elif menu == "Burger":
    print("Price: $7")
elif menu == "Pasta":
    print("Price: $8")
else:
    print("Invalid menu option")


# to write a  Python program to select players based on height
h=float(input("Enter your height in feet:"))
if h>=6:
    print("Selected")
else:
    print("Not selected")



# to write a Python program to check if a person is eligible to watch a movie based on their age
a=int(input("Enter your age:"))
if a>=18:
    print("Eligible to watch the movie")
else:
    print("Not eligible to watch the movie")    


# to write a Python program to check login credentials
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access Denied")



# to write  Python program that takes a month number (1–12) and outputs the corresponding season

month = int(input("Enter a month number (1-12): "))     
if month in [12, 1, 2]:
    print("Season: Winter")
elif month in [3, 4, 5]:
    print("Season: Spring")
elif month in [6, 7, 8]:
    print("Season: Summer")     
elif month in [9, 10, 11]:
    print("Season: Autumn")
else:
    print("Invalid month number! Please enter a number between 1 and 12.")

