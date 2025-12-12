import threading
import time

# EŞZAMANLILIK ve MULTİTASKİNG
# İşletim sisteminin aynı anda hem dosya indirdiği hemde müzik çaldığı örnek program

def dosya_indir():
    dosya_boyutu = 10
    for i in range(1, dosya_boyutu + 1):
        print(f"Dosya indiriliyorr... \n {i * 10 }tamamlandı ")
        time.sleep(2)  # daha iyi anlaşılması için 2 saniye bekleme süresi

def muzik_cal():
    muzik_sursi= 10
    for i in range(1, muzik_sursi + 1):
        print(f"Müzik çalıyor... \n { 10 - i } saniye kaldı ")
        time.sleep(2)

if __name__ == '__main__':
    print("Multitasking başlıyor")

    thread1 = threading.Thread(target=dosya_indir)
    thread2 = threading.Thread(target=muzik_cal)
    thread1.start()
    thread2.start()
    thread1.join()
    thread2.join()