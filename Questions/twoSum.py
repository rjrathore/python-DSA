def twoSum(arr, target):
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i]+arr[j] == target:
                return {i, j}

print(twoSum([3,6,8,4,8], 16))
