def is_valid(s: str) -> bool:
    if len(s) % 2 != 0:
        return False

    pairs = {"(": ")", "[": "]", "{": "}"}
    stack = []

    for ch in s:
        if ch in pairs:
            stack.append(ch)
        else:
            if not stack:
                return False

            # Ambil kurung pembuka terakhir
            open_brac = stack.pop()
            # Periksa apakah pasangannya sesuai
            if ch != pairs[open_brac]:
                return False

    return stack == []
