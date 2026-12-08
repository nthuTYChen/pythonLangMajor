# (1)
num_list1 = [7, 6, 8, 1, 10]
num_list2 = [9, 11, 30, 6, 15]

# (2)
nums_tuples = zip(num_list1, num_list2)

# (3)
for num1, num2 in nums_tuples:
    print(num1 + num2)