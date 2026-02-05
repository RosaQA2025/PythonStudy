#! /usr/bin/python3
# -*- coding:utf-8 -*-
#coding=utf-8

# single traslate
'''
    mutil traslate
'''
import keyword


print("hello world")
print("hello haha")
print("itcase.cn")
print("你好")

password = input("please input the passworld: \n")
print("Your passworld is ", password)

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print(f"The sum is {num1 + num2}")

num3 = 4
num4 = 5
result = num3 + num4

print("keyword: ", keyword.kwlist)

# 格式化输出
age = 18
name = "Rosa"
print("Name is %s, Age is %d" % (name, age)) 

# for break, 结束整个循环
# break, continue 在嵌套循环中，只对最近的一层循环起作用
name1 = "abcdefghi"
for x in name1:
    print("---")
    if x == 'g':
        break
    print(x)

i = 0
while i < 10:
    print("***")
    i += 1
    if i == 5:
        break
    print(i)

# for continue: 结束本次循环，紧接着进行下一次的循环。
for x in name1:
    print("###")
    if x == 'g':
        continue
    print(x)

j = 0
while j < 10:
    print("@@@")
    j += 1
    if j == 5:
        continue
    print(j)

name2 = ""
for x in name2:
    print(x)
else:
    print("No date") 