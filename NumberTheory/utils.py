import math

fib = []
fib.append(0)
fib.append(1)

for i in range(2, 20):
    prev1 = fib[i - 1]
    prev2 = fib[i - 2]
    cur = prev1 + prev2
    fib.append(cur)


def is_perfect_square(n: int) -> bool:
    if n < 0:
        return False
    if n < 2:
        return True

    left, right = 2, n // 2
    while left <= right:
        mid = (left + right) // 2
        square = mid * mid
        if square == n:
            return True
        elif square < n:
            left = mid + 1
        else:
            right = mid - 1

    return False


# The number of prime factors of prime number p in n!

def count_of_p(n, p):
    count = 0
    power = p
    while power <= n:
        count += math.floor(n/power)
        power = power*p
    return count

# print(count_of_p(10, 2))


'''
The old way we use the prime_factorization(n) we use p1^a2 * p2^a2 .... * pn^an, then the number of factors is (a1 + 1) * (a2 + 1) * (a3 + 1) ... (an + 1), so we are going to do this for all the numbers from 1 to n. So the time complexity will be O(n) = nlogn, and it will be too much for 10**7. 

We need a new way to do it. We can use the modified version of sieve.
Take an array full of 1's. Now go from 2, loop through all of 2's multiples and add 1, because 2 is a factor for all of them. Do this to all numbers from 2 to n. Then we can have the count of factors for each number in log(log(n)) time.
'''


def factors_count_upto_n(n):
    arr = [1 for _ in range(n + 1)]
    for j in range(2, n + 1):
        for k in range(j, n + 1, j):
            print(j, k)
            arr[k] += 1
    return arr


'''
Now gcd of 2 numbers, and then eea. Two very important things in number theory.
'''


def gcd(a, b):
    if a < b:
        a, b = b, a
    if b == 0:
        return a
    return gcd(b, a % b)


# for eea we return a [g, x, y] for the equation ax + by = g
def eea(a, b):
    if b == 0:
        return [a, 1, 0]
    g, x1, y1 = eea(b, a % b)
    x = y1
    y = x1 - (a//b)*y1
    return [g, x, y]


def eea2(a, b):
    if b == 0:
        return [a, 1, 0]
    g, x1, y1 = eea2(b, a % b)
    x = y1
    y = x1 - (a//b)*y1
    return [g, x, y]


'''
The divisor position, now you are given, x & n, x <= n and x is a factor of n. Now we waht the position of x among all the positive divisors of n when they are arranged in sorted order.
Now all the factors that are less than x increase the pos of x by 1. Lets k be the count of factors that are less than x, then x's position is k + 1.

Now we know how to make factors in root(n) time, if i is a factor, then n//i is also a factor.
'''


def divisor_pos(n, x):
    cnt = 0
    i = 1
    while i*i <= n:
        if n % i == 0:
            d1 = i
            d2 = n//i
            if d1 < x:
                cnt += 1
            if d1 != d2 and d2 < x:
                cnt += 1
        i += 1
    return cnt + 1


# print(divisor_pos(36, 6))


'''
There is pattern that we are going to study. Lets say we have 2 numbers a, b. Fix b and then go through all the multiples of a, and see if we can find any pattern between the remainders between multible_of_a % b.
so we are going to do (a * x) % b and x = 1 to infinity.

let g = gcd(a, b)
As it turns out there is a real pattern, the remainders will be 0, g, 2g, .... (b/g - 1) * g
The total numbers in the cycle will be floor(b/g)

'''


def get_all_remainders(a, b):
    g = gcd(a, b)
    total = math.floor(b/g)
    ans = []
    for i in range(total):
        ans.append(g * i)
    return ans


def mod_inverse_eea(a, m):
    def get_eea(a, b):
        if b == 0:
            return [a, 1, 0]
        g, x1, y1 = get_eea(b, a % b)
        x = y1
        y = x1 - (a//b)*y1
        return [g, x, y]

    g, x, _ = get_eea(a, m)
    if g != 1:
        return -1
    return x % m


def mod_inverse_eea2(a, m):
    g, x, _ = eea2(a, m)
    if g != 1:
        return -1
    return x % m


# print(mod_inverse_eea(3, 7))
print(mod_inverse_eea2(3, 7))


def mod_pow(a, b, m):
    res = 1
    a = a % m
    while b > 0:
        if b % 2 == 1:
            res = (res * a) % m
        a = (a * a) % m
        b = b//2
    return res

# print(mod_pow2(2, 5, 1000))
