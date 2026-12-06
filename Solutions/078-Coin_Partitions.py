"""
Use pentagonal recurrence relation.
https://en.wikipedia.org/wiki/Integer_partition
https://en.wikipedia.org/wiki/Pentagonal_number_theorem
"""
pent = [1]
k = -1
p = [1]
n = 1
div = 10 ** 6
done = False
while not done:
  pent.append(k * (3 * k - 1) // 2)
  k = -k
  if k > 0: k += 1
  while len(p) < pent[-1]:
    mul = 1
    new_p = 0
    for i, pe in enumerate(pent[:-1]):
      new_p += mul * p[n - pe]
      if i % 2 == 1:
        mul = -mul
    p.append(new_p % div)
    if (p[-1] == 0):
      print(n)
      done = True
      break
    n += 1
