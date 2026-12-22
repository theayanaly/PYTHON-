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
    