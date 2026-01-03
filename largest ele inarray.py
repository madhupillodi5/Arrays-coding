
def largestElement(nums):
    largest = nums[0]
    for i in nums:
        if i > largest:
            largest = i
    return largest

nums = [3, 3, 6, 1]
print(largestElement(nums))   

