# 1.  Write a Python program to calculate a person's 
# using their weight (in kilograms) and height 
# (in centimeter). Based on the calculated BMI value,
#  display the person's weight category according to the following ranges:
# <18.5 →Underweight
# 18.5 ≤ BMI < 25 → Normal Weight
# 25 ≤ BMI < 30 → Overweight
# 30 ≤ BMI < 35 → Obese (Class I)
# 35 ≤ BMI < 40 → Obese (Class II)
# BMI ≥ 40 → Extreme Obesity (Class III)            5

# weight = float(input("Enter Your Weight(in kg) :"))
# height = float(input("Enter Your Height (in cm) :"))
# height_m = (height/100)**2
# BMI = weight/height_m
# print(BMI)
# if BMI < 18.5:
#     print("Your BMI is Underweight")
# elif BMI < 25:
#     print("Your BMI is Normal Weight")
# elif BMI < 30:
#     print("Your BMI is Overweight")
# elif BMI < 35:
#     print("Your BMI is Obese (Class I")
# elif BMI < 40:
#     print("Your BMI is Obese (Class II")
# else:
#     print("Your BMI is Obese (Class III")



# 2. Write a Python to find out maximum from 3 numbers using nested if.
                                                    # 5
# a = int(input("Enter number 1 :"))
# b = int(input("Enter number 2 :"))
# c = int(input("Enter number 3 :"))
# if a > b:
#     if a > c:
#         print(f"{a} is the Maximum")
#     else:
#         print(f"{c} is the Maximum")
# else:
#     if b > c:
#         print(f"{b} is the Maximum")
#     else:
#         print(f"{c} is the Maximum")


# 3. Write a Python program to find input is 
# alphabet, number or special symbols.          5

# code = input("Enter anything: ")
# if code >= 'a' and code <= 'z' or code >= 'A' and code <= 'Z':
#     print(f"Code is Alphabet")
# elif code >= '0':
#     print("Code is Numerical Value")
# else:
#     print("Code is a Symbol")



# 4.  Write a Python program to Check whether a 
# character is a vowel or consonant.            5

# ab = input("Enter any Alphabet(abc) :")
# if ab in ['a','e','i','o','u'] or ab in ['A','E','I','O','U']:
#     print("Vowels")
# else:
#     print("Consonant")


# 5.  Write a Python program to find number is even or odd..    5

# num = int(input("Enter a number :"))
# if num %2 == 0:
#     print(f"Number is Even")
# else:
#     print("Number is Odd")


# 6.  Write a Python program to Print multiplication tables from 1 to 10.

# for n in range(1,11,1):
#     for i in range(1,11,1):
#         print(f"{n}X{i}={n*i}")
#     print("________________")


# 7.  Write a Python program to Count the number of digits in a number.
# num = int(input("Enter number:"))
# print(len(str(num)))





# 8.  Write a Python program to Print numbers divisible by 5 from 1 to 100.
    # 5
# for i in range(1,101,1):
#     if i % 5 ==0:
#         print(f"{i} is divisible by 5")

# num = int(input("Enter Number (1-100) :"))
# if num % 5 == 0:
#     if num <=100:
#         print(f"{num} is divisible by 5")
#     else:
#         print(f"{num} is not divisible by 5")

# 9.  Write a Python program to enters two numbers 
# and displays their sum, product, and difference.

# a = int(input("Enter number 1 :"))
# b = int(input("Enter number 2 :"))
# print(f"Sum of the number is {a+b}")
# print(f"Product of the number is {a*b}")
# print(f"Difference of the number is {a-b}")


# 10. Write a Python program to Print the series: 1, 4, 9, 16, 25...
                                                # 5
# for i in range(1,101,1):
#     print(f"{i} >>> {i**2}")


# 45
 








