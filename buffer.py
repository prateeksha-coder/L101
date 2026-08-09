import scipy.stats as stats


prob1 = 1 - stats.poisson.cdf(15, 12)
print(prob1)

prob2 = stats.poisson.cdf(14, 12) - stats.poisson.cdf(9, 12)

print(prob2)