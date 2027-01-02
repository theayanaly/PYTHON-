import time

def send_load():
   pin = int(input("enter you 5 digit pin: "))
   
   if pin == 12345:
       amount = int(input("enter amount for laod: "))
       number = int(input("enter your number: "))
       print("\n Processing Request!")
       time.sleep(2)
       
       print(f"Load Successfull, amount: {amount} transfered to {number}")
   else:
     print("pin is incorrect try again")  
     send_load()

send_load()