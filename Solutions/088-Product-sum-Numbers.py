# https://projecteuler.net/problem=88
# solved 31 May 25
"""

max number of non-1 terms:

n + (2^n - 2n) = max
2^n - n = max


Used dynamic index incrementing (like in A Long Row of Dice) for this problem.

Basically a way to have an arbitrary level of nesting (keeping track of which level you are incrementing)
"""

maxK = 12000

maxTerms = 0
while True:
  maxTerms += 1
  if 2 ** maxTerms - maxTerms > maxK:
    maxTerms -= 1
    break

print(maxK, maxTerms)


ps = [0] * (maxK + 1)

pow2 = []
_ = 1
for i in range(maxTerms + 1):
  pow2.append(_)
  _ *= 2
print(pow2)
# c is the number of terms greater than 1
for c in range(2, maxTerms + 1):
  # non-decreasing array of the non-1 a-terms
  nSet = [2] * c

  # cumulative sum and prod arrays
  nSum = [nSet[0]]
  for i in range(1, len(nSet)):
    nSum.append(nSum[-1] + nSet[i])
  nProd = pow2[1 : c + 1]
  
  # increase a certain number in series each time.
  # if the resulting series would be too long, increasing the term again
  # will result in an even longer series (since N will be so much larger than the sum of the terms)

  index = 0
  while True:
    # test if the resulting k will be too large
    k = nProd[-1] - nSum[-1] + c
    #print(nSet, nSum, nProd, k)
    if k > maxK:
      # if we just increased the very first a-term and the threshold was exceeded, we are done
      if index == 0:
        break

      # Increment the next value up (carry) and update arrays accordingly
      index -= 1
      nSet[index] += 1
      nSum[index] += 1

      if index == 0:
        nProd[0] = nSet[0]
      else:
        nProd[index] += nProd[index - 1]


      rptVal = nSet[index]
      for i in range(index + 1, c):
        nSet[i] = rptVal
        nSum[i] = nSum[i - 1] + rptVal
        nProd[i] = nProd[i - 1] * rptVal
      #print(index, nSet, nSum, nProd)
    else:
      if ps[k] == 0 or nProd[-1] < ps[k]:
        ps[k] = nProd[-1]
        #print(c, k, nSet, nSum, nProd)
      
      # increment the least-sig value
      index = c - 1
      nSet[-1] += 1
      nSum[-1] = nSum[-2] + nSet[-1]
      nProd[-1] = nProd[-2] * nSet[-1]


  print(c, sum(list(dict.fromkeys(ps))))
  pow2 *= 2

#print(ps, list(dict.fromkeys(ps)))

print(sum(list(dict.fromkeys(ps))))

# 4870225 wrong
# 4196147 with 18 max terms?
# 7587457
