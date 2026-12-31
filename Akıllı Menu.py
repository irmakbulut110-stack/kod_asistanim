print("=== KOD ASİSTAN SİSTEMİNE HOŞGELDİNİZ")
kullaniciAdi=input("Kullanıcı Adınızı girin :")
print(f"Merhaba {kullaniciAdi}.Giriş Başarılı. Lütfen yapmak istediğiniz işi seçin")

print("1---Siber Gvenlik ve Doğrulama Testi")
print("2---Kararlı Vücut Kitle İndeksi Hesaplama")
print("3---Sistem Sürüm Bilgisi ve Çıkış")
secim=int(input("Seçiminiz :"))
if secim==1:
    print("SİBER GÜVENLİK MODÜLÜ, AKTİF")
    kullanici_turu = input("Kullanıcı türünüzü giriniz (Yönetici/Misafir): ")
    if kullanici_turu == "Yönetici":
        print("Tam yetki sağlandı. Tüm kaynak kodlar erişime açık.")
    elif kullanici_turu == "Misafir":
        print("Kısıtlı yetki sağlandı. Sadece okuma modundasınız.")
    else:
        print("Tanımsız Rol! Güvenlik protokolü devreye girdi.")

elif secim==2:
    print("\n[VÜCUT KİTLE İNDEKSİ HESAPLAYICI AKTİF]")
    kilo = float(input("Kilonuzu giriniz (kg): "))
    boy = float(input("Boyunuzu giriniz (Örn: 1.75): "))
    vki = kilo / (boy ** 2)
    print(f"\nHesaplanan İndeks Değeriniz: {vki:.2f}")
    # VKİ Sonucunu Çok Kriterli Değerlendirme
    if vki < 18.5:
        print("Çok Zayıf")
    elif 18.5 <= vki < 25:
        print("Normal")
    else:
        print("Fazla Kilolu")

elif secim ==3:
    print(f"\nSistemden çıkılıyor... Güvenli günler dileriz {kullaniciAdi}.")
    print("Mevcut Proje Deposu: GitHub v0.3 - Kararlı Sürüm.")
else:
    print("\nHatalı Seçim! Lütfen menüde belirtilen rakamlardan (1, 2 veya 3) birini giriniz.")
