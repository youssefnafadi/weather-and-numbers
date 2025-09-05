# 1. If the temperature is greater than or equal to 30, print: "It's a hot day. Stay hydrated!"
t1 = 31
if t1 >= 30:
    print("It's a hot day. Stay hydrated!")

#2. If the temperature is between 20 and 29 (inclusive), print: "It's a warm day. Enjoy the weather!"
t2 = 25
if t2 > 20 or t2 < 29:
    print("It's a warm day. Enjoy the weather!")

#3. If the temperature is between 10 and 19 (inclusive), print: "It's a cool day. Wear a jacket!"
t3 = 16
if t3 >= 10 or t3 <= 19:
    print("It's a cool day. Wear a jacket!")

#4. If the temperature is below 10, print: "It's a cold day. Stay warm!"
t4 = 9
if t4 < 10 :
    print("It's a cold day. Stay warm!")

#1. Create a list of integers from 1 to 20.
number = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
print(number) 


#2+3. Use a for loop to find all the numbers in the list that are divisible by 3.
for divisible_by_3 in number:
    if divisible_by_3 % 3 == 0:
        print(divisible_by_3)
