# https://projecteuler.net/problem=23
# solved 05 Nov 19 (original solution lost)
# this solution created 9 Sep 26

upper = 28123
sigma = [0] + [1] * upper
for f in range(2, upper // 2 + 1):
  for x in range(f * 2, upper + 1, f):
    sigma[x] += f

abundant = [i for i in range(upper + 1) if sigma[i] > i]

non_abundant_sums = [0] * (upper + 1)
for i, a1 in enumerate(abundant[:-1]):
  for j in range(i, len(abundant)):
    k = a1 + abundant[j]
    if k > upper: break
    non_abundant_sums[k] = 1

print(sum(i for i, val in enumerate(non_abundant_sums) if not val))
