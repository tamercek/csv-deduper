# csv-deduper
CSV dosyalarındaki tekrar eden satırları temizler

## Nasıl Kullanılır?

1. Terminali aç.
2. Komutu çalıştır:
   ```bash
   python app.py input.csv output.csv

   input.csv dosyasındaki tekrar eden satırları siler ve sonucu output.csv olarak kaydeder.

   Örnek Girdi
   ad,yas
Ali,20
Ayşe,25
Ali,20

Örnek Çıktı
ad,yas
Ali,20
Ayşe,25


