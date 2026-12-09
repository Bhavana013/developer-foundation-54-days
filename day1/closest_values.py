
def closest_values(nums):
    nums.sort()
    return nums[0], nums[1]

nums = [10, 3, 8, 20, 9, 15]
print(closest_values(nums))