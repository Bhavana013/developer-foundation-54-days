
def closest_values(nums):
    nums = sorted(nums)
    return min(zip(nums, nums[1:]), key=lambda x: x[1]-x[0])

print(closest_values([10, 3, 8, 20, 9, 15]))
