def max_vowels(s: str, k: int) -> int:
    vowels = {"a", "e", "i", "o", "u"}

    window_count = 0

    for i in range(k):
        if s[i] in vowels:
            window_count +=1

    max_count = window_count

    for right in range(k, len(s)):
        if s[right] in vowels:
            window_count += 1
        if s[right-k] in vowels:
            window_count -= 1

        max_count = max(max_count, window_count)


    return max_count


print(max_vowels("leetcode", 3))
