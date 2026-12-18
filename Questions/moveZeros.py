def moveZeros(nums):
    left = 0
    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left = left + 1
    return nums

print(moveZeros([1,0,5,7,0,7,9]))
