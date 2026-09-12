# https://projecteuler.net/problem=56
# solved 22 Nov 19
print(max(sum(int(i) for i in str(a ** b)) for a in range(100) for b in range(100)))
