# https://projecteuler.net/problem=29
# solved 12 Nov 19
results = []
for a in range(2, 101):
	for b in range(2, 101):
		results.append(a ** b)
print(len(list(dict.fromkeys(results))))
