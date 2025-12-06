import zmq
import json
import os

context = zmq.Context()
soket = context.socket(zmq.REP)
soket.bind("tcp://*:7777")

print("Sunucu Hazir")

def dosya_oku(dosyaAdi):
    if not os.path.exists(dosyaAdi + ".json"):
        print("Dosya bulunamadi")
    with open(dosyaAdi + ".json", "r", encoding="utf-8") as f:
        return json.load(f)

def dosya_yaz(dosyaAdi, veri):
    with open(dosyaAdi + ".json", "w", encoding="utf-8") as f:
        json.dump(veri, f)

def arama(dosyaAdi, kitapAdi):
    veriler = dosya_oku(dosyaAdi)
    if kitapAdi in veriler:
        return f"Kitap bulundu. Durumu: {veriler[kitapAdi]}"
    else:
        return "Kitap bulunamadı."

def kitapKaldir(dosyaAdi, kitapAdi):
    veriler = dosya_oku(dosyaAdi)
    if kitapAdi in veriler:
        del veriler[kitapAdi]
        dosya_yaz(dosyaAdi, veriler)
        return "Kitap silindi."
    else:
        return "Silinecek kitap bulunamadı."

def kitapEkle(dosyaAdi, kitapAdi):
    veriler = dosya_oku(dosyaAdi)
    if kitapAdi in veriler:
        return "Bu kitap zaten ekli."
    else:
        veriler[kitapAdi] = "Rafta"
        dosya_yaz(dosyaAdi, veriler)
        return "Kitap eklendi."

def oduncAl(dosyaAdi, kitapAdi):
    veriler = dosya_oku(dosyaAdi)
    if kitapAdi in veriler:
        veriler[kitapAdi] = "Odunc Verildi"
        dosya_yaz(dosyaAdi, veriler)
        return "Kitap ödünç verildi."
    else:
        return "Kitap listede yok."


print("İstemci bekleniyor...")
bos_mesaj = soket.recv()
print("İstemci bağlandı!")
    
soket.send(b"Hazir")

while True:
    gelenVeri = soket.recv_json()

    islem = gelenVeri.get("islem")
    kitap = gelenVeri.get("Kitap adi")
    dosya = gelenVeri.get("dosya Adi")

    cevap = ""

    if islem == "1":
        cevap = arama(dosya, kitap)
    elif islem == "2":
        cevap = kitapKaldir(dosya, kitap)
    elif islem == "3":
        cevap = kitapEkle(dosya, kitap)
    elif islem == "4":
        cevap = oduncAl(dosya, kitap)
    elif islem == "q":
        cevap = "q"
        soket.send(cevap.encode('utf-8'))
        break
    else:
        cevap = "Yanlis islem"

    soket.send(cevap.encode('utf-8'))