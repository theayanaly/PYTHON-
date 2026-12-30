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



      # LAMBDA FUNCTION


square = lambda x: x * x

print(square(5))   # lamnbda Function


add = lambda a, b: a + b

print(add(10, 20)) # isma 2 numbers add honga