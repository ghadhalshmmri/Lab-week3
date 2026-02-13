#!/usr/bin/env python
# coding: utf-8

# In[1]:


password = input("Enter oassword:")
if password == "admin| 23":
    print("Access Granted")
else:
    print("Access Denied")


# In[4]:


age = int(input("Enter your age:"))
if age < 13:
    print("Child")
elif age >= 13 and age <= 19:
    print ("Teen")
elif age >= 20 and age <= 59:
    print("Adult")
else:
    print("Senior")


# In[5]:


number = int(input("Enter a number:"))
if number > 0:
    print("Positive")
else:
    print("Not number is between 10 and 50")
    if number >= 10 and number <= 50:
        print("The number is between 10 and 50")


# In[13]:


print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Choose an option (1-4):")

num1 = float(input("Enter first number:"))
num2 = float(input("Enter cacond number:"))

match choice:
    case "1":
        print("Result:", num1 + num2)
    case "2":          
        print("Result:", num1 - num2)
    case "3":
        print("Result:", num1 * num2)
    case "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid choice")


# In[24]:


score = int(input("Enter student score: "))
                  
 #pass or Fail
if score >= 50:
    print ("Passed")
else:
 
    print("Failed")
#Grade
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)

#Message using match
match grade:
    case "A":
        print("Excellent work!")
    case "B":
        print("Very good!")
    case "C":      
        print("Good job!")
    case "D":
        print("you passed, but try harder")
    case "F":
        print("you failed. Study more.")


# In[26]:


color = input("Enter a color (red, yellow, green): ")
if color == "":
    print("Input cannot be empty")
else:
    match color:
        case "red":
            print("Stop")
        case "yellow":
            print("Get Ready")
        case "green":
            print("Go")
        case _:
            print("Unknown color")

