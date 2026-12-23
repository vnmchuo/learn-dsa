def contains_duplicate(nums: list[int]) -> bool:
    if len(nums) <= 1:
        return False
    seen = set()

    for i in range(len(nums)):
        if nums[i] in seen:
            return True
        seen.add(nums[i])

    return False


print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))
print(contains_duplicate([5, 5]))
print(contains_duplicate([]))
print(contains_duplicate([7]))