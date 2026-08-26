import time
import random


#RockPaperScirrosGame

print("1 Камень.2 Ножницы.3 Бумага")
chooselist = ["Камень","Ножницы","Бумага"]
choose = str(input(""))
if choose != chooselist[0] or choose != chooselist[1] or choose != chooselist[2]:
    print("Ошибка!Неправильное значение,попробуйте сначала")
    exit()
print("Раз")
time.sleep(0.3)
print("Два")
time.sleep(0.3)
print("Три!")
time.sleep(0.3)

chooselist = ["Камень","Ножницы","Бумага"]
compchoose = random.choice(chooselist)
print(f"{choose}vs{compchoose}")
time.sleep(0.5)
if choose == "Камень" and compchoose == "Ножницы":
    print("Победил игрок!")
elif choose == "Ножницы" and compchoose == "Бумага":
    print("Победил игрок!")
elif choose == "Бумага" and compchoose == "Камень":
    print("Победил игрок!")
elif choose == "Камень" and compchoose == "Камень":
    print("Ничья!")
elif choose == "Ножницы" and compchoose == "Ножницы":
    print("Ничья!")
elif choose == "Бумага" and compchoose == "Бумага":
    print("Ничья!")
else:
    print("Победил компьютер!")
