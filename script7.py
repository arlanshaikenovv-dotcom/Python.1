numbers1 = {1, 2, 3, 5}
numbers2 ={10, 1, 5, 999}
numbers3 = numbers1.intersection(numbers2)
print(numbers3)
#но у меня есть вопрос словари и множества это то что уже дано в коде или я должен был сделать чтоб пользователь вводил

# работа с файлами номер 3
with open ('myFile.txt', 'w') as f:
    text = f.write('Beatiful is better than ugly \n Explicit is better than implicit \n ')
with open ('myFile.txt', 'r') as f:
    new_text = f.readlines ()
    new_text = new_text[-2::-1]
    print(''.join(new_text))


n = int(input())
if n // 4 or n // 400 == int:
    print('Yes')
elif n // 100 == int:
    print('No')