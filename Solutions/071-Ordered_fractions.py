# https://projecteuler.net/problem=71
# solved 21 Jan 20
currNum = 5
currL = 13
while currL <= 1000000:
	currNum += 3
	currL += 7
print(currNum - 3)
