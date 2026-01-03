def findMaxConsecutiveOnes(nums):
    max_count = 0   # to store maximum streak
    count = 0       # current streak of 1s

    for num in nums:
        if num == 1:
            count += 1          # increase current streak
            max_count = max(max_count, count)  # update max
        else:
            count = 0           # reset streak if 0

    return max_count
# Test cases
test1 = [1, 1, 0, 0, 1, 1, 1, 0]
test2 = [1, 1, 1, 1]
test3 = [0, 0, 0, 0]
test4 = [1, 0, 1, 1, 0, 1]

print(findMaxConsecutiveOnes(test1))  # Expected: 3
print(findMaxConsecutiveOnes(test2))  # Expected: 4
print(findMaxConsecutiveOnes(test3))  # Expected: 0
print(findMaxConsecutiveOnes(test4))  # Expected: 2