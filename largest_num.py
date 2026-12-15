arr = [55, 23, 78, 12, 34]
largest = arr[0]

for i in arr:
    if i > largest:
        largest = i
print(largest)

first = float('-inf')
second = float('-inf')

for num in arr:
    if  num > first:
        second = first 
        first = num
    elif num != first and num > second:
        second = num
print(second)