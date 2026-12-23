import time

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