import scipy.stats as stats

# Binomial
bin_prob = stats.binom.pmf(3, 100, 0.02)

# Poisson approximation
pois_prob = stats.poisson.pmf(3, 2)  # lambda = n*p = 2

print("Binomial:", bin_prob)
print("Poisson:", pois_prob)