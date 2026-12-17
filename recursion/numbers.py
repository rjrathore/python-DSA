def nums(n):
    if n==0:
        return 0
    nums(n-1)
    print(n)
print(nums(10))