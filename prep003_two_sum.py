def two_sum(nums: list[int], target: int) -> list[int]:
    # Implement your solution
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


print(two_sum([2, 7, 11, 15], 9))


def two_sum_opt(nums: list[int], target: int) -> list[int]:
    seen = {}

    for i in range(len(nums)):
        complement = target - nums[i]

        # Periksa apakah complement ada di seen
        if complement in seen:
        # Jika ada, kembalikan kedua indeks
            return[seen[complement], i]

        # Jika tidak ada, simpan angka dan indeksnya
        seen[nums[i]] = i

    return []

print(two_sum_opt([2, 7, 11, 15], 9))