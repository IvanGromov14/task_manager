
import datetime
print("Записи")
data = datetime.datetime.now()
note = input(f"{data}:Запись:\n")
with open("notes.txt","r+",encoding="utf-8") as file:
    file.write(note + "\n")

print("Запись сохранена")
