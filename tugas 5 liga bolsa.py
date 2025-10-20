#nilai kecil besar
a, b, c, d = map(int, input("Masukkan 4 jumlah gol (pakai sepasi): ").split())


gol_terbanyak = max(a, b, c, d)
gol_tersedikit = min(a, b, c, d)

print(gol_terbanyak, gol_tersedikit)
       