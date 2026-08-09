#A stadium sells an average of 50 tickets per hour online.

#Calculate the probability of selling more than 55 tickets.

#Calculate the probability of selling 45 to 52 tickets.
import scipy.stats as stats

prob1 = 1 - stats.poisson.cdf(55, 50)

# print prob_more_than_55
print(prob1)
# calculate prob_45_to_52

prob2 = stats.poisson.cdf(52, 50) - stats.poisson.cdf(44, 50)

# print prob_45_to_52

print(prob2)