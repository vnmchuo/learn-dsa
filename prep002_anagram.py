def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    count_s = {}
    count_t = {}

    for char in s:
        count_s[char] = count_s.get(char, 0) + 1
    for char in t:
        count_t[char] = count_t.get(char, 0) + 1

    return count_s == count_t

    # Lanjutkan di sini


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
print(is_anagram("rac", "car"))


count = {}

for char in "aab":
    count[char] = count.get(char, 0) + 1

print(count)


def count_frequency(s: str) -> dict:
    # Hitung frekuensi setiap karakter
    count = {}
    for char in s:
        count[char] = count.get(char, 0) + 1
    
    return count


print(count_frequency("baxnanab"))