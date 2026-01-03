def unionArrays(nums1, nums2):
    result = list(set(nums1) | set(nums2))
    result.sort()  
    return result
nums1 = [1, 2, 3, 4, 5]
nums2 = [1, 2, 7]

print(unionArrays(nums1, nums2))
