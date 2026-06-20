N = int(input())
for i in range(N):
    if i * i < N and i * i > 0:
        print(i * i)

nn = float(input())
n11 = int(nn)
n22 = nn - int(nn)
print(n11, n22)