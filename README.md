# BLM101 Proje 4 - Mini CPU Akümülatör Simülatörü

## Öğrenci Bilgileri

Ad Soyad: Mehmet Anıl Ülkü

Öğrenci No: 26360859303

## Proje Konusu

Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü

## Kurulum ve Çalıştırma

Python 3.14.7 ile yazdım. Ekstra kütüphane kullanmadım, kurulum gerekmiyor.

Çalıştırmak için src klasörüne girip main.py dosyasını çalıştırmak yeterli:

```
cd src
python3 main.py
```

Örnek çalıştırma:

```
Enter your command: load 10
Enter your command: add 5
Enter your command: mul 3
Enter your command: jump 4
Invalid opcode: JUMP
Please try again!!!
Enter your command: sub abc
Invalid instruction: SUB ABC
Please try again!!!
Enter your command: sub 7
Enter your command: halt
PC: 1 | ACC: 10
PC: 2 | ACC: 15
PC: 3 | ACC: 45
PC: 4 | ACC: 38
Program is stopped
```

## Proje ve Algoritma Açıklaması

Program kullanıcıdan komutları alıyor, sonra CPU ile tüm işlemleri yapıyor ve sonucu veriyor. Desteklenen komutlar: LOAD, ADD, SUB, MUL, HALT.

### Dosyalar

main.py: Kullanıcı ile iletişime geçtiğimiz kısım. Komutları kullanıcıdan burada alıyoruz. read_program fonksiyonunu main'de yazmamızın nedeni kullanıcıdan değer alıyoruz ve bu işi CPU yapamaz.

cpu.py: Asıl işlemler (fetch, decode, execute) burada yapılıyor. Kullanıcı bu işlemlerin nasıl yapıldığını görmüyor, sadece her adımdan sonra ekrana yazılan PC ve ACC değerlerini görüyor.

### Fonksiyonlar

read_program: Kullanıcıdan HALT girilene kadar komut istiyor, geçerli komutları belleğe (memory listesine) ekliyor.

is_Valid: Girilen komut geçerli mi değil mi kontrol ediyor. Komut boş olmamalı, opcode listede olmalı, HALT operand almamalı, diğer komutlar tek bir sayı operand almalı.

decode: Komutu opcode ve operand diye ayırıyor ve bunları döndürüyor.

execute: ALU işlemleri burada yapılıyor, asıl işlem burada gerçekleşiyor. LOAD herhangi bir işlem yapmaz, ACC'nin önceki değerini silip yerine yenisini koyar.

run: Fetch, decode ve execute adımlarını HALT gelene kadar sırayla tekrarlıyor.

### Makine Döngüsü

run fonksiyonunda pc ve acc değeri 0 olarak atanıyor. Sonra her turda:

- Fetch: IR değerinin atanması ve pc değerinin arttırılması.
- Decode: IR'deki komutu opcode ve operand olarak ayırıp başka değişkenlere atıyoruz.
- Execute: ALU çağrılır ve işlemin sonucu ACC'ye yazılır.
- "HALT" komutu ile sonsuz döngüden çıkılıyor.
- En son durum raporu olarak ekrana PC ve ACC değerleri yazılıyor.

### PC Değeri Hakkında

PC değeri verilen dökümanda farklı gözükse de bu projede ders slaytlarındaki mantığı kullandım. Dökümandaki PC değeri az önce çalışan komutun adresini gösteriyor. Benim kodumda ise sıradaki komutun adresini gösteriyor.

### Hata Kontrolü

is_Valid fonksiyonu sayesinde hatalı komutlar hiç belleğe girmez, kullanıcıya hatası hemen bildirilir. Hatalı bir komut girilince program tekrar komut istiyor.
