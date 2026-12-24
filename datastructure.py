# # DATA Sturcture
# # list

# orders = ["chai", "coffee", "cake"]

# user = input("what is your order?")
# if user in orders:
#     print("your order is successful")
# else:
#     print("sorry we did not have these items")


 
# a = ["1,2,4,3,2"] # this is a list and 
# print(a[0:5]) # in this they show 0 to 4 values uing index number

# APPEDND means add item in list

# fruits = ["mango", "apple"] # append item ko last m add karta ha
# fruits.append("peer") # we use append to add some item in the list
# print (fruits)

# num = [1,2,3,4]
# num.insert(2, "orange") # insertion y ksis bhi index par item ad karta ha
# print (num)

# items = ["chai"]
# more_items = ["pizaa", "cofee"] # ya ik sath multiple items add karega
# items.extend(more_items)
# print (items)


# # list m value change karna 
# user = ["ali", "jack"]
# user[0] = "eyan"  # ab isma index "0" par "ali" replace karka "eyan" kia
# print(user)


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

