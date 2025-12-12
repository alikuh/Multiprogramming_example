from multiprocessing import Process
import os
import time

# PARALELLİK
# Farklı çekirdekler farklı sayıların küpünü hesaplar

def kup_hesapla(sayi):
    pid = os.getpid() # o an çalışan processin kimliğini belirler
    sonuc = sayi*sayi*sayi
    print(f"işlemci Pid_no : ({pid}) -- {sayi} sayisinin küpü = {sonuc}")
    time.sleep(2)

if __name__ == '__main__':
    print("Paralellik başlıyor")

    sayilar = [3,5,7,9]
    islemler = []

    for sayi in sayilar:
        p = Process(target=kup_hesapla, args=(sayi,))
        p.start()

    for p in islemler:
        p.join()