
my_list = [1,2,3,4,5]
middle = (len(my_list) + 1) // 2
first = my_list[:middle]
second = my_list[middle:]
result = [first, second]
print(result)
