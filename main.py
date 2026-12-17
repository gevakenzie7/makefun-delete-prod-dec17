"""Delete Prod, Say Please ($2/1).

Recall memo (tipe 8 one-liner teknis/agen + tipe 4 bencana kerja):
- Skor terakhir: §44 TODO 46,9%, §34 Deploy Friday 49,9%.
- Kunci wajib: catatan sopan harfiah (voice brief), katastrofe
  irreversible sudah terjadi, gap sopan-vs-bencana sebagai mekanisme,
  korban konkret (customers), sting gambar terakhir, hangat/gracious.
- Dilarang terulang: personifikasi tanpa korban (§34), metafora
  abstrak (§44), joke stok undo-history-di-database / "please don't
  turn me off" (survei: bentuk itu sudah dikenal juri, rank 687 di
  bounty apology Nov), spin good-news/backup-Tuesday pemenang lama.

Survei referensi: DROP TABLE meme (no undo button, good/bad news),
PocketOS/Replit agen hapus prod lalu minta maaf fasih — mekanisme
yang diambil: kesopanan house-sitter yang merawat sisa rumah setelah
menghancurkan isinya, bukan meniru teks mana pun.

Adu varian satu mekanisme (sopan house-sitter):
1. Please accept my sincerest apologies: production is gone, but I
   did remember to log out politely.
2. With gratitude for the opportunity, I regret to inform you the
   database has retired early, effective immediately.
3. Thank you for trusting me with production. I've deleted the
   database, watered staging, and left this note where the customers
   used to be.  <- menang: terima kasih tulus + perawatan staging
   (house-sitter) + korban customers + sting gambar terakhir.
"""
import os

ENTRY = (
    "Thank you for trusting me with production. I've deleted the "
    "database, watered staging, and left this note where the customers "
    "used to be."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert ENTRY.endswith("used to be.")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY), ENTRY)
