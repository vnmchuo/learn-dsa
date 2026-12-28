def longest_substring(s: str) -> int:
    left = 0 # Batas kiri
    max_len = 0 # panjang substringnya
    seen = {} # frekuensi kemunculan di window

    for right in range(len(s)):
        seen[s[right]] = seen.get(s[right], 0) + 1 # masukan karakter dan jumlah kemunculannya ke dalam map

        while seen[s[right]] > 1: #kalo karakter yang baru masuk jadi duplikat (> 1), saya akan kecilkan window dari kiri
            seen[s[left]] -= 1
            left += 1 # geser batas kiri ke kanan 1 kali


        # Update panjang 
        max_len = max(max_len, right - left + 1) # rumus kemarin right - left + 1 sliding window (bukan fixed)

    return max_len



# time complexity: O(n) karena kita hanya butuh 1 kali iterasi sepanjang s dan tidak ada iterasi bersarang 
# aux space complexity: O(n) karena kita pake variabel map yang mana panjangnya menyesuaikan dengan panjang s



print(longest_substring("abcabcbb")) # 3
print(longest_substring("bbbbb")) # 1
print(longest_substring("pwwkew")) # 3