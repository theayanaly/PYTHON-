# Loops and Types
# For loops for integers
a = range(1,20,1)
for i in a:    # For loop m hama pata hota h ki kaha s kaha tak print karan h koi cheez
    print(i)  # for loop k y bhi ik tariqa ha

for i in range(1,21,2):
    print(i)   # ya bhi tariqa h

for i in range(16,1,-1): 
    print(i)

for i in range(5,51,5): #isma 5 k table h aur 5 marta add karna hota h isliye last m 5 likha
    print(i)


n = int(input("what table do you want "))
for i in range(6,61,6):
    print(i)

# For loop for strings

a = "ali"
for i in range(3):  # is range m dega ali dega
    print(a[i])
    print(len(a))  #length print karga


# #   # task to do
  # isma user s input liya aur multiple time print kiya number jitna number dnga utna print karega
a = int(input("please tell me your number"))
for i in range(n):
    print("hello world")

n = int(input("plaese tell me your number"))
for i in range(1,n+1):  # user s input laka natural number print kia
    print(i)


n = int(input("which table you want :- "))
for i in range(1,11):  # isma jo number add karenga wo "i" k sath multiply karega
    print(f"{n} * {i} = {n*i}")


     # While Loop 

a = 0
while a:  # isma condition lagya ha aur y true hai
    if a > 20:
        break
    else:
        print(a)
        a += 2

a = 256
while a > 0:
    print(a % 10)
    a = a //10



while True:
    num1 = float(input("what is your first numebr"))
    operator = input("+,-,/,*")
    num2 = float(input("what is your second numbver"))

    if operator == "+":
       result =  num1 + num2

    
    elif operator == "-":
       result =  num1 - num2


    elif operator == "*":
       result =  num1 * num2

    else:
       print ("invalid operator!")
       break

    print("Result:", int(result))

   # while loop

a = 1
while a <=30:
   print(a)
   a = a + 1

cpu = 40
while True:
   cpu <= 80
   print("ruuning")
   cpu += 10
   cpu >= 80
   break

def hello():
   print("this is hello function")

hello()

def sum(a,b): #parameter ha
   print(f"the sum of the numvbers is {a + b}")
                                
sum(12,45) #arguments ha

  
def withdraw_cash():
   pin = int(input("enter your 5 digit pin: "))
   amount = int(input("enter your amount: "))    # ATM MACHINE
   if pin == 1234:
    print(f"amount withdrawn {amount}")
   else:
    print("wrong pin, try again")
    withdraw_cash()

withdraw_cash()


import time

def send_load():
   pin = int(input("enter you 5 digit pin: "))
  
   if pin == 12345:
       amount = int(input("enter amount for laod: "))
       number = int(input("enter your number: "))
       print("\n Processing Request!")
       time.sleep(2)
       
       print(f"load succesful, amount: {amount} transfered to {number}")
   else:
     print("pin is incorrect try again")  
     send_load()

send_load()


import time      # balance Check

order = ["burger", "shake", "caker"]

def delivery(food):
     amount = int(input("tell me food quanitty: "))
     print("\n proceesing food...")
     time.sleep(2)
     print(f"your order is placed succesfully")
       
def order_food(callback):
    food = input("what do you like to eat:? ")
    if food in order:
        callback(food)
         
    else:
        print("sorry we have not this item")

order_food(delivery)

