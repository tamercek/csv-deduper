import csv
import sys

# Kullanım: python app.py input.csv output.csv
infile = sys.argv[1]
outfile = sys.argv[2]

rows = []
with open(infile, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        if row not in rows:
            rows.append(row)

with open(outfile, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"✔ Tekrar eden satırlar temizlendi, kaydedilen dosya: {outfile}")
