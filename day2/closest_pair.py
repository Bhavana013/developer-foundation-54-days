def closest_pair(nums):
    nums.sort()
    min_diff = float("inf")
    pair = ()

    for i in range(len(nums) - 1):
        diff = nums[i + 1] - nums[i]

        if diff < min_diff:
            min_diff = diff
            pair = (nums[i], nums[i + 1])

    return pair


nums = [2, 8, 3, 10, 4]
print(closest_pair(nums))
