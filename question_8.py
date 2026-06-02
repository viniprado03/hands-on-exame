def stepsToTheRight(nums, steps):
    if not nums:
        return
    size = len(nums)
    real_steps = steps % size
    if real_steps == 0:
        return nums
    return nums[-real_steps:] + nums[:-real_steps]

if __name__ == "__main__":
    nums = [1,2,3,4,5,6,7]
    result = stepsToTheRight(nums, 3)
    print("Original array: ", nums)
    print("Array after moving 3 steps to the right: ", result)
