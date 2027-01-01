# Conditional Statements


# 1. Write a Python program to find person 
# is eligible for voting or not.

# age = int(input("Enter Your Age:"))
# if age >= 18:
#     print ("you are eligible")
# else: 
#     print ("not eligible")


# 2. Write a Python program 
# to find number is even or odd.

# num = int(input("Enter number:" ))
# if num % 2 == 0:
#     print("Even Number")
# else:
#     print("odd Number")


# 3. Write a program to check whether a given 
# number is divisible by 5 or not.

# num = int(input("Enter Number:"))
# if num % 5 == 0:
#     print("Divisible by 5")
# else:
#     print("not divisible")


# 4. Write a Python program to find number
#  is positive, negative or zero.

# num = int(input("Enter Number:"))
# if num < 0:
#     print("Negative Number")    
# if num > 0:
#     print("Positive Number")
# else:
#     print("Zero")


# num = int(input("Enter a number:"))
# if num > 0:
#     print("Number is positive")
# elif num < 0:
#     print ("Number is negative")
# else:
#     print ("Zero")


# 5. Write a Python program to find Grade from percentage. Here range is given below: 
# 91 100    A
# 81 <91    B
# 71 <81    C
# 61 <71    D
# 40 <61    E
# <40            Failed

# percentage = float(input("Enter Percentage:"))
# if percentage >= 91 and percentage <=100:
#     print ("A Grade")
# elif percentage >= 81 and percentage <91:
#     print ("B Grade")
# elif percentage >=71 and percentage <81:
#     print ("C Grade")
# elif percentage >=61 and percentage <71:
#     print ("D grade")
# elif percentage >=40 and percentage <61:
#     print ("E Grade")
# elif percentage >=0 and percentage < 40:
#     print ("Fail")
# else:
#     print ("Wrong Data")


# 6. Write a Python program to find input
#  is alphabet, number or special symbols.

# inp = input("Enter Input:")
# if inp >='a' and inp <= 'z':
#     print ("Alphabet")
# elif inp >='0' and inp <= '9':
#     print ("Numeric Value")
# else:
#     print ("Special Symbol" )



# inp = input("Enter Input:")
# if inp >='a|A' and inp <= 'z|Z' or  inp >='A' and inp <= 'Z':
#     print ("Alphabet")
# elif inp >='0' and inp <= '9':
#     print ("Numeric Value")
# else:
#     print ("Special Symbol" )



# # 7. Write a Python to compare two number.

# num1 = int(input("Enter Number 1:"))
# num2 = int(input("Enter Number 2:"))
# if num1 > num2:
#     print (f"{num1} is greater than {num2}")
# elif num1 < num2:
#     print (f"{num1} is less than {num2}")
# else:
#     print(f"{num1} is equal to {num2}")


# # 8. Write a Python program that asks the person's gender and age.
# # If the person is male and age is above 60 years, discount = 10%.
# #  If the person is female and age is above 60 years, discount = 15%


# gender = input("Enter your Gender(male/female) :")
# age = int(input("Enter your Age :"))
# bill = int(input("Enter your Bill Amount :"))
# if age > 60:
#     if gender == 'male':
#         discount_amt = bill*.10
#         final_amt = bill-discount_amt
#     print(f"Your Discount amount is {discount_amt}")
#     print(f"Your Final Amount is {final_amt}")
#     if gender == 'female':
#         discount_amt = bill*.15
#         final_amt = bill-discount_amt
#     print(f"Your Discount amount is {discount_amt}")
#     print(f"Your Final Amount is {final_amt}")




# 12. Write a Python program to check whether a student is eligible for admission.
# Percentage must be 60% or above.
# Entrance exam marks must be 50 or above.
# percentage = float(input("Enter Your Percentage :"))
# Entrance_marks = int(input("Enter Your Entrance Marks :"))
# if percentage >= 60:
#     if Entrance_marks >=50:
#         print("You are Eligible for Admission" )
# if percentage >= 60:
#     if Entrance_marks <50:
#          print("Percentage is fine but entrance marks are less,So not eligible")
# if percentage < 60:
#     if Entrance_marks >=50:
#         print ("Percentage is less but entrance marks a,So not eligible")
# if percentage < 60:
#     if Entrance_marks <50:
#         print ("You are not Eligible")


# 9. Write a Python program for ATM Withdrawal Validation.

# ATM = input("Insert your ATM Card:")
# password = (1234)
# pin = int(input("Enter your PIN:"))
# total_amount = 10000
# transaction_amount = int(input("Enter Withdraw Amount:"))
# if pin == password:
#     if total_amount >= transaction_amount:
#         balance_amount = total_amount-transaction_amount
#     print(f"Your Total Amount is {total_amount}")
#     print(f"Your Transaction Amount is {transaction_amount}")
#     print(f"Your Balance is {balance_amount}")
#     print("Transaction Successfull")


# # 10. Write a Python to find out minimum from 3 numbers using nested if.

# a = int(input("Enter Number 1 :"))
# b = int(input("Enter Number 2 :"))
# c = int(input("Enter Number 3 :"))
# if a > b:
#     if a > c:
#         print(f"Max is {a}")
#     else:
#         print (f"Max is {c}")
# else:
#     if b > c:
#         print(f"Max is {b}")
#     else:
#         print(f"Max is {c}")



# 11. Write a Python program to calculate a person's 
# using their weight (in kilograms) and height (in centimeter). 
# Based on the calculated BMI value, display the person's 
# weight category according to the following ranges:
# <18.5 →Underweight
# 18.5 ≤ BMI < 25 → Normal Weight
# 25 ≤ BMI < 30 → Overweight
# 30 ≤ BMI < 35 → Obese (Class I)
# 35 ≤ BMI < 40 → Obese (Class II)
# BMI ≥ 40 → Extreme Obesity (Class III)
# BMI=Weight (kg)​ / Height (m) ^ 2

# Weight = float(input("Enter Weight(in kg) :"))
# height = float(input("Enter Height(in cm) :"))
# height_m = (height/100)**2
# BMI = Weight/height_m
# print (BMI)
# if BMI < 18.5:
#     print("Underweight")
# elif BMI < 25:
#     print("NormalWeight")
# elif BMI < 30:
#     print("OverWeight")
# elif BMI < 35:
#     print("Obese (Class I)")
# elif BMI < 40:
#     print("Obese (Class II)")
# else:
#     print("Obese (Class III)")








     