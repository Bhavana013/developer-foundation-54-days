def closest_values(nums):
    nums.sort()
    return nums[0], nums[1]

nums = [2, 8, 3, 10, 4]
print(closest_values(nums))