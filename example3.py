import threading
import time

# MULTİPROGRAMİNG
# Programlar başlamak için diğerinin işini bitirmesini bekliyor

def word_programi():
    print("Program1 = Word: Yazı yazılıyor...")
    time.sleep(3)
    print("Program1 = Word: Kayıt yapılıyor (Diske yazma)...")
    time.sleep(3)
    print("Program1 = Word: İşlem bitti.")


def virus_tarama():
    print("️Program2 = Antivirüs: Arka planda tarama başladı.")
    time.sleep(2)
    print("Program2 = Antivirüs: Dosya 1 temiz.")
    time.sleep(2)
    print("Program2 = Antivirüs: Dosya 2 temiz.")
    print("Program2 = Antivirüs: Tarama bitti.")


if __name__ == "__main__":
    print("--- Multiprogramming Başlıyor ---\n")

    t1 = threading.Thread(target=word_programi)
    t2 = threading.Thread(target=virus_tarama)

    t1.start()
    t2.start()

    t1.join()
    t2.join()
