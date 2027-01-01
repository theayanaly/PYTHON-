# # DATA Sturcture
# # list

orders = ["chai", "coffee", "cake"]

user = input("what is your order?")
if user in orders:
    print("your order is successful")
else:
    print("sorry we did not have these items")


 
a = ["1,2,4,3,2"] # this is a list and 
print(a[0:5]) # in this they show 0 to 4 values using index number

# APPEDND means add item in list

fruits = ["mango", "apple"] # append item ko last m add karta ha
fruits.append("peer") # we use append to add some item in the list
print (fruits)

num = [1,2,3,4]
num.insert(2, "orange") # insertion y ksis bhi index par item ad karta ha
print (num)

items = ["chai"]
more_items = ["pizaa", "coffee"] # ya ik sath multiple items add karega
items.extend(more_items)
print (items)


# # list m value change karna 
user = ["ali", "jack"]
user[0] = "eyan"  # ab isma index "0" par "ali" replace karka "eyan" kia
print(user)


# TASK TO DO
number = [1,2,3,-2,-3]
print("positive element are ")
for i in number:   # isma agar number "0" s greater h to positive
    if i >=0:
        print(i)
print("negative elements are ")
for i in number: # isma agar number "0" s less ho to negative
    if i <=0:
        print(i)

# -----------------------------------

  
product = ["laptop", "car", "mobile"]
print(product) # upper wala list print karega

product.append("iphone")
print(product) # append list ka last m new value add krta ha


product = ["laptop", "car", "mobile"]
cars = ["gli", "ferrari"]
product.extend(cars)  # extend ik y do list ko ik hi list m add krega
print(product)


product = ["laptop", "car", "mobile"]
product.insert(1,"lcd") 
print(product) # Insert kisi bhi index par new value add karega


product = ["laptop", "car", "mobile"]
product.remove("car")
print(product) # Remove kisi bhi item ko remove karega

order = ["pizza", "burger"]
complete = order.pop(0) # pop ik item ko remove k sath bataya ga kaunsa remove howa ha
print(order) # ya items pending ha
print(complete) # y items complete h aur remove howa ha

# --------------------
 # Tuples

# x = (10,20,30)
# print(2) # isma value fixed rehti h 

x = ("deployment", "deployment", "production", "operations")
count = x.count("deployment")
print(count) # Count batata h koi cheez ktini baar repeat hoyi ha

# ---------------------
  # Sets

s = {1,2,3,4,5}
print(s)

a = {1,2,3,4,5}
b = {6,7,8}

s = a.union(b) # Union sab ko order m print karega
# s = a|b  y bhi union k method h
print(s)

a = {1,2,3,4,5}
b = {6,2,7,8}
# s = a & b  y bhi h method intersection ka
s = a.intersection(b) # intersection means same wala
print(s)

a = {1,2,3,4,5}
b = {6,2,7,8}

s = b-a  # y Difference ha
print(s)


# Dictionaries
# key = value 
# key change nahi hoti Value hota h

#-----------------------------------------------

# Dictionary banana
student = {
    "name": "Ali",
    "age": 21,
    "course": "Python"
}

# Value access karna (Key ke zariye)
print(student["name"])      # Output: Ali
print(student.get("age"))   # Output: 21

# Nayi value add ya update karna
student["age"] = 22         # Update
student["city"] = "Lahore"  # Add new pair
del student["age"]  # delete karna
# Item delete karna
student.pop("course")

d = {10:20,20:10}
d.update({80:68})  # update new value with key
print(d)


d[10] = 70 # update karega
d[76] = 700  # new create karna 

del d[20] # delete karna
print(d)


d = {10:20,20:10}
for i in d:
    print(i) # y key print karega
    print(d[i]) # y value print karega


d1 = {10:20,20:10}
d2 = {30:40,40:30}

for i in d2:
    d1[i] = d2[i]   # ya bhi method h 2 dictionry merge k lia

print(d1)

    #--------------------------

a = [1,2,3,4,5,1]
for i in a:
    if i == 1:
        count +=1

print(count) # ya count karega ik value kitni baar repeat hoyi ha



    # Instagram User Record

user = {
    "username": "ayan123",
    "followers": 500,
    "following": 200,
    "verified": False
}

print(user["followers"])


 

