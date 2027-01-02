a = int(input("Tell me your number :-"))
try: # store the error code chance in try block
    if a < 0:
        raise ValueError("Negative number is not allowed") 
    print(f"You entered: {a}")
except ValueError as e:  # error ko sambhalta hai
    print(f"Error: {e}")


i = int(input("Enter your number: "))
try:
    print(10/a)  # excute karta hai

except:
    print("Error: Division by zero is not allowed")
        # error handle karta h
else:
    print("Division successful") # error nahi aya to y print karo 

finally:
    print("I will run no matter what")
# yani aise zaroori kaam karne ke 
# liye jo har haal mein hone 
# chahiye, chahe program mein error aaye ya na aaye.