# https://projecteuler.net/problem=75
# solved 04 Jul 26
upper = 1500000
count = [0] * (upper + 1)
res = 0

n = 1
for n in range(1, 10000):
  # get factors of n, including n itself (m is larger)
  n_factors = []
  for f in range(2, int(n / 2) + 1):
    if n % f == 0: n_factors.append(f)
  if n > 1: n_factors.append(n)

  n_odd = n % 2
  m = n + 1

  # use Euclid's formula
  # https://en.wikipedia.org/wiki/Pythagorean_triple#Generating_a_triple
  while True:
    coprime = True
    for f in n_factors:
      if m % f == 0:
        coprime = False
        break
    if coprime:
      if n_odd + (m % 2) == 1:
        l = 2 * m * (m + n)
        if l <= upper:
          for i in range(l, upper + 1, l):
            count[i] += 1
            if count[i] == 1:
              res += 1
            elif count[i] == 2:
              res -= 1
        else:
          break
    m += 1
  print(n, res)
  n += 1

