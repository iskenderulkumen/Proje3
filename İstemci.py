import zmq
import json

context = zmq.Context()

print("Servera bağlanılıyor...")
soket = context.socket(zmq.REQ)
soket.connect("tcp://localhost:7777")

soket.send(b"girisyapildi")
mesaj = soket.recv() 
print(f"Sunucu durumu: {mesaj.decode()}")


while True:
    soru = input("Hangi işlemi yapmak istiyorsunuz?\n(1=arama, 2=kitap silme, 3=kitap ekleme, 4=odunc almak): ")
    kitap = input("Kitap ismi ne?: ")
    dosya = input("Dosya adini girin: ")

    tumVeri = {
        "islem" : soru,
        "Kitap adi" : kitap,
        "dosya Adi" : dosya 
    }

    soket.send_json(tumVeri)

    gelen_cevap = soket.recv()
    gelencevapString = gelen_cevap.decode('utf-8')

    if gelencevapString == "q":
        break
    print(f"Gelen cevap: {gelen_cevap.decode('utf-8')}")