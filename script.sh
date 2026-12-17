#!/bin/bash
name="ayan"
echo "hello, $name!"

num1=5
num2=4
sum=$((num1 + num2))
difference=$((num1 - num2))
echo "the sum of $num1 and $num2 is: $sum"
echo "the difference of $num1 and $num2 is: $difference"

: << 'COMMENT'
this is 
a comment
COMMENT

VAR_NAME="eyan"
echo "hello, $VAR_NAME!"


HOSTNAME=$(hostname) # linux comand h hostname aur wo store kraka real hostname batya
echo "the hostname is $HOSTNAME"
#read only h chnag enahi akrhsta varbale ki value

readonly devops="eyoo"
echo "the devops is $devops"

devops="ali" # readonly variable ki value change nahi ho sakti y new wala nahi aya ga

#Arrays

myArray=(1 2 hey eyo hello)
echo ${myArray[0]}
echo "my age is ${myArray[1]}" # ik ik karka value dega

echo ${myArray[*]} # all value print kr dega
echo "the number of elements in the array is ${#myArray[*]}" # value kitni store aur length baty ga

echo "value of index 2-3 ${myArray[*]:2:2}" # 2 index se start hoga aur 2 value print karega

#updating our array
myArray+=(hey 30 40) # new value add kr dega array me
echo ${myArray[*]} # all value print kr dega


a=("hello" "world" "eyan")
echo${a[*]}


A=15
if [ $a -gt 10 ]; then
    echo "A is gretaer then 10"
elif
    echo "A is equal to 15"
else
    echo "no"
 fi
   