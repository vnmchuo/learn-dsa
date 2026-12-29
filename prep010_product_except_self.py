def product_except_self_brute(nums: list[int]) -> list[int]:
    n = len(nums)
    result = []

    for i in range(n):
        prod = 1
        for j in range(n):
            if i != j:
                prod *= nums[j]
        result.append(prod)
    return result

print(product_except_self_brute([1,2,3,4]))


def product_except_self_optimal(nums):
    n = len(nums)
    result = [1] * n

    # Langkah 1: Isi result dengan nilai prefix (kiri)
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Langkah 2: Kalikan langsung dengan nilai suffix (kanan)
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result
