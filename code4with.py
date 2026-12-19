# conditions
a = 13

if a > 10:
    print("Yes")
else:
    print("False")

money = int(input("please provide me the money :- "))

if money == 10:
    print("i will have a choco bar icecream") # Agar hama 10 ruppes milega to hama choco bar hoga

elif money == 20:
    print("I will have a mago dolly") # Agr 20 mile to mango dolly
 
else:
    print("i will have a pizza") # Agar dono galat to pizza aya ga

           #TASK TO DO

num1 = int(input("please tell your first number"))
num2 = int(input("please tell your second"))

if num1 > num2:
    print(f"{num1} is greater than {num2}")

else:
    print(f"{num2} is greater than {num1}")
                                       

gen = (input("what is your gender (M OR F) :-"))
if gen == 'M':
    print("good morning SIR")

else:
    print("good morning MAM")

    # Odd and Even number

a = int(input("please tell me you number"))
if a%2 == 0:
    print("even number")
else:
    print("odd number")

    #age and name

name = input("please tell me your name")
age = int(input("pleas tell ypur age"))

if age >= 18:
    print(f"hello {name} you are eligible for vote")   # if age is 18 the you are eligbile

elif age < 18:
    print(f"hello {name} you are not eligbile")  # if age is not 18 your are not elgible

else:
    print(f"{name} you are elible after 18")

     # Temprature Measurment

temp = int(input("tell me your tempratre :- "))

if temp < 0:
    print("Its so Cold")

elif temp >= 0 and temp <10:
    print("Very Cold")

elif temp >= 10 and temp <20:
    print("Cold")

elif temp >= 20 and temp <30:
    print("pleasent")

         