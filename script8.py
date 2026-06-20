List = []
while True:
    x = input()
    if x == 'stop':
        break
    List.append(int(x))

for i in List:
    if i % 2 == 0:
        print(i)