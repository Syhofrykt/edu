phonebook = {"мама": 111, "папа": 222, "брат": 333}
name = input("выбирете имя из списка контактов: ")
if name in phonebook:
    print(phonebook[name])
else:
    print("Контакт не найден")