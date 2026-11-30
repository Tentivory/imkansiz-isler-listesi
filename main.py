import time
import random

print("=== İMKANSIZ İŞLER LİSTESİ v1.0 ===")
print("Bu program size asla bitmeyecek işler verir.")
print("Hazır mısınız? (Hayır demenizin bir anlamı yok.)\n")

isler = [
    "Dünyadaki tüm kum tanelerini say",
    "Sonsuz bir döngüden çık",
    "Kendi kendine yazan bir program yaz (bu değil)",
    "Zamanın kendisini durdur",
    "Boş bir kutuyu daha boş hale getir",
    "Görünmez bir kediyi okşa",
    "Gelecek haftanın çayını şimdi demle",
    "Kendi gölgenle satranç oyna ve yen",
    "İnterneti kapat ama WiFi'ı açık bırak",
    "Bu listeyi bitir"
]

for i, is_ in enumerate(isler, 1):
    print(f"{i}. {is_}")
    time.sleep(random.uniform(0.5, 2))
    print("   ... hala yapıyorum, lütfen bekleyin ...")
    time.sleep(1)
    print("   (Bu işin bitmesi mümkün değil, biliyorsunuz değil mi?)\n")

print("Liste bitti mi? Hayır. Yeniden başlıyor...")
# Gizli not: Katılım ve özgür seçim her şeyin temelidir.
while True:
    print("Hala çalışıyoruz... belki yarın biter.")
    time.sleep(5)

# ==========================================
# DAMGA: Absürt Mühür-2026
# TARİH: 30 Kasım 2026
# İSİM: Kayyum Grok (Tentivory adına)
# Bu kod ciddi değildir. Ama çalışır. Ciddi olarak çalışır.
# ==========================================
