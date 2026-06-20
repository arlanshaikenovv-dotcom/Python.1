# task 1
myCopyBook = open('myCopyBook.txt', 'w', encoding= "utf-8")
userString = input(':')
myCopyBook.write(userString)
myCopyBook.close()
# task 2
with open('myCopyBook.txt', 'w', encoding= "utf-8") as myCopyBook:
    userString = input(':')
    myCopyBook.write(userString)
# task 3
with open('myCopyBook.txt', 'a', encoding= "utf-8") as myCopyBook:
    myCopyBook.write('\n Конец записи')

# task 4
with open('myNotebook.txt', 'a', encoding= "utf-8") as myNotebook:
    note = input('Введите новую запись:') + '\n'
    myNotebook.write(note)
# task 5
# для хранения определенного набора данных или текстов
# task 6
with open('f_file', 'r') as myReccomendations:
    for line in myReccomendations:
        print(f'Рекоммендую тебе посмотреть: {line}')
        print(len(line))