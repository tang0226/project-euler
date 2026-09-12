# https://projecteuler.net/problem=16
# solved 10 Oct 19
num = str(2 ** 1000)
total = 0
for x in range(0, len(num)):
  total += int(num[x])
print(total)
