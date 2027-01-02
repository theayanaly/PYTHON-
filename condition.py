
# username = (input("Enter Your username"))
# if username == "ayan":
#     print("Login Successfully")
# else:
#     print("Failed Try again")


import time
balance = 25000
pin = int(input("Enter your 5 digit code? "))

if pin == 19825:
      print("\nproceesing...")
      time.sleep(2)
      print(f"success\n")

      amount = int(input("Ente your amount? "))

      if amount == 25000:
         print(f"Withdraw successfull")
      elif amount > balance:
         print("insuffient balnce")
      else: 
         print("\nproceesing...")
         time.sleep(2)
         balance = balance - amount
         print(f"withdrwal success remainig amount: {balance}") 
else:
    print("Invaid pin. Try again")
       
     