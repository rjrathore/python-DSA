# Remove Duplicates from Sorted Array

def removeDuplicate(nums):
    if not nums:
        return 0

    k = 1

    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:
            nums[k] = nums[i]
            k = k + 1
    return k

print(removeDuplicate([1,2,3,3,4,4,4]))
