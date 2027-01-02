# Operator Types
a = 12         #Arthematic Operators
b = 12
print(a + b)  #Addition
print(a - b)  #Subtration
print(b * a) #Multiplication
print(b/a) #Divide
print(a//b) 
print(5**100) #power
print(32%5)   # 5 ko 32 p divide karo to 5(6) = 30 ata h piche32 - 30 = 2 (Reminder) also called mode.

            #Python Follows BOADMAS Rule
print(12+4/2) #first divide hoga phir add hoga

# Assigment Operator
a = 3  # = is a assisgment operators
# python ma ham value change karskhta hai

#Compound assignmet Operation

a = 20 # first value y thi
a = a + 20 # 20 k upper 20 add kiya    # YA asa bhi add hota ha 
a = a + 40 # 40 k upper 40 add kiya      But is ki jagh we use comound assignmets
print(a) # 80 answer

#Compound Assisgment Operators
a = 20
a += 40
a += 20
print(a) # 80 aya ga ANSWER 

a = 30
a *= 5
a -=20
a /=2

# Comprasion Operator
a = 12  
b = 12     # L.H.S = R.H.S
print(a == b)

print(a != b)  # L.H.S NOT Equal to R.H.S

print(a > b)  # "a" is greater than "b"
print(a < b)  # less than
print( 4 < 67)  # 67 is greater than 4
print(2 >= 3) # 2 is greater aur equal to 3
print(5 >=5)

# ASCII value through compare two strings
print(ord("A")) #65
print(ord("B")) #66

print("A" > "B") #False Because it comapre through Ascii value 

 # We cannnot compare string aur integers We only compare string aur strings


 # Logical operators
   # we combine camparsion operator through logical operator
print(2 >= 2 and 1 == 1 ) # Because in "AND" both value are high means both are correct then they print true 
print( 12 > 2 and 1 > 2)  # Because both are not true thats why answer is false
    # we can add multiple value in this but coditn is that all of this is true for "AND"

print(1 == 2 or 10 < 13 ) # Because oNE is true for "OR" operators

print(not 12 == 12) # Both value are True but "NOT" can reverse into False
