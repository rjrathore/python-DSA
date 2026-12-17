arr = [10, 20, 30, 40, 50]
target = 30


low = 0
high = len(arr)-1

while low < high:
    mid = (low + high)//2
    if target == arr[mid]:
        print(arr[mid])
        break
    elif target > arr[mid]:
        low = mid + 1
    else:
        high = mid - 1