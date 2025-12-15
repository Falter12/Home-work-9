#TASK!

# def multiply_list(numbers):
#     product = 1
#     for num in numbers:
#         product *= num
#     return product
# 
# # вызов функции
# my_list = [2, 3, 7, 5]
# result = multiply_list(my_list)
# print(result)

#TASK2

# def remove_duplicates(lst):
#     return list(set(lst))
# 
# numbers = [1, 2, 2, 3, 4, 4, 5, 6]
# result = remove_duplicates(numbers)
# print(result)

#TASK3

def has_common_element(list1, list2):
    for item in list1:
        if item in list2:
            return True
    return False

print(has_common_element(['a', 'b'], ['b', 'c']))
print(has_common_element([1, 2], [3, 4]))          



