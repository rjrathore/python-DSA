arr = [10, 45, 20, 90, 30]

smallest = arr[0]

for i in arr:
    if i < smallest:
        smallest = i
print(smallest)

first = float('inf')
second = float('inf')

for i in arr:
    if i < first:
        second = first
        first = i
    elif i != first and i < second:
        second = i
print(second)
    