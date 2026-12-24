#ALGORITHM for the program
#1. Input the no. to be prime factorized
#2. Find its prime factors
#3. Find its prime factorization as a plain product of all the primes without any exponents
#4. Use exponents to represent prime factorization 
#5. Print the result in exponent form

#1. Input the no. to be prime factorized
n = int(input('Enter a number to be prime factorized: '))

#2. Find its prime factors
# --- Greatest Integer Function of Square Root of n
g_int = 1
while g_int <= (n**(0.5)):
    if (g_int +1) <= (n**(0.5)):
        g_int += 1
    else:
        break

factor_list = []
for i in range (2,g_int+1):
    if n % i == 0:
        if i == (n/i):
            factor_list.append(i)
        else:
            factor_list.append(i)
            factor_list.append(n/i)
    else:
        continue

no_of_elements = len(factor_list)

def test_prime(a,c=[]):
    for b in range(2,((int(a))//2)+1):
        if a % b == 0:
            break
    else:
        c.append(a)

p_fact_list = []
for j in range(0,no_of_elements):
    test_prime(factor_list[j],p_fact_list)

#3. Find its prime factorization as a plain product of all the primes without any exponents
r = len(p_fact_list)

dividend = n
p_fact_exp = ''
for q in range(0,r):
    count = 0
    while dividend % p_fact_list[q] == 0:
        count += 1
        dividend /= p_fact_list[q]
    p_fact_exp = p_fact_exp + str(p_fact_list[q]) + '^' + str(count) + ' . '

print(f"The prime factorization of {n} is {p_fact_exp}")