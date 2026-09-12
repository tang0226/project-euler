# https://projecteuler.net/problem=7
# originally solved: 05 Oct 19
# this solution created: ???
from Solutions.functions import nextPrime
currPrime = 2
index = 1
while index < 10001:
	currPrime = nextPrime(currPrime)
	index += 1
	print(currPrime, index)
print(currPrime)
