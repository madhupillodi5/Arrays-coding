def rotateLeft(nums, k):
    n = len(nums)
    k = k % n
    nums[:] = nums[k:] + nums[:k]

nums = [1, 2, 3, 4, 5, 6]
k = 2
rotateLeft(nums, k)
print(nums)
