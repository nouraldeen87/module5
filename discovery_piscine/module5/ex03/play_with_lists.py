#!/usr/bin/python3
original_list=[2, 8, 9, 48, 8, 22, -12, 2]

modified_list=[]

for i in original_list:
    if i>5:
        modified_list.append(i+2)


print(original_list)
print(set(modified_list))
