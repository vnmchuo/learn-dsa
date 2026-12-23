def first_unique_char(s: str) -> int:
    count = {}

    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for i, ch in enumerate(s):
        if count[ch] == 1:
            return i

    return -1

# print(first_unique_char("loveleetcode"))



def first_repeated_char(s: str) -> str | None:
    seen = set()

    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)

    return "None"

print(first_repeated_char("abccba"))