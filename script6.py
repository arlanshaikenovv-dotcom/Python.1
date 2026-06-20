# целочисленная арифметика номер 5

N = int(input())
print(N + 2 - N % 2)





n = int(input())
if n // 4 or n // 400 == int:
    print('Yes')
elif n // 100 == int:
    print('No')

# условная конструкция номер 1
n1 = int(input())
n2 = int(input())
if n1 > n2:
    print(1)
elif n1 < n2:
    print(2)
elif n1 == n2:
    print(0)

# списки номер 1
List = []
while True:
    x = input()
    if x == 'stop':
        break
    List.append(x)


print(List[0::2])


# циклы номер 1
NN = int(input())
for i in range(NN):
    if i * i < NN and i * i > 0:
        print(i * i)

# вещественные числа номер 9
nn = float(input())
n11 = int(nn)
n22 = nn - int(nn)
print(n11, n22)


# строки номер 1
string = 'Max Verstappen 4-th times world champion'
print(string[2])
print(string[-2])
print(string[:5])
print(string[0:-2])
print(string[0:-1:2])
print(string[1::2])
print(len(string))
print(string[::-1])
newString = string[::-1]
print(newString[::2])

# словари и множества номер 1
numbers1 = {1, 2, 3, 5}
numbers2 ={10, 1, 5, 999}
numbers3 = numbers1.intersection(numbers2)
numbers4 = len(numbers3)
print(numbers4)
#но у меня есть вопрос словари и мноества это то что уже дано в коде или я должен был сделать чтоб пользователь вводил
# работа с файлами номер 3
with open ('myFile.txt', 'w') as f:
    text = f.write('Beatiful is better than ugly \n Explicit is better than implicit \n ')
with open ('myFile.txt', 'r') as f:
    new_text = f.readlines ()
    new_text = new_text[-2::-1]
    print(''.join(new_text))