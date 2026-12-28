# Longest Substring Without Repeating Characters
def length_of_longest_substring(s: str) -> int:
    left = 0          # Batas kiri sliding window (awal substring aktif).
    max_len = 0       # Menyimpan panjang substring unik terpanjang yang pernah ditemukan.
    seen = {}         # Map frekuensi: karakter -> jumlah kemunculannya di dalam window [left..right].

    for right in range(len(s)):  # Geser batas kanan window satu per satu dari kiri ke kanan.
        # Masukkan karakter baru di posisi `right` ke window dan tambah hitungannya.
        seen[s[right]] = seen.get(s[right], 0) + 1

        # Jika karakter yang baru masuk jadi duplikat (> 1), kecilkan window dari kiri
        # sampai frekuensi karakter tersebut kembali normal (<= 1).
        while seen[s[right]] > 1:
            seen[s[left]] -= 1   # Kurangi hitungan karakter yang keluar dari sisi kiri.
            left += 1            # Geser batas kiri ke kanan.

        # Sekarang [left..right] dijamin unik; hitung panjangnya (inklusif) dan update maksimum.
        max_len = max(max_len, right - left + 1)

    return max_len    # Kembalikan panjang substring tanpa duplikat terpanjang.



print(length_of_longest_substring("abcabcbb"))
print(length_of_longest_substring("bbbbb"))
print(length_of_longest_substring("pwwkew"))
