# count=0
# def fib(n,memo):
#     # global count#It makes the global variable accesible inside a class for updating the count value
#     # count+=1
#     # if n<=1:
#     #     return 1
#     # return fibonacci(n-1)+fibonacci(n-2)
#     if memo[n]!=-1:
#         return memo[n]
#     memo[n]=fib(n-1,memo)+fib(n-2,memo)
#     return memo[n]
# n=40
# memo=[-1]*(n+1)
# memo[0]=0
# memo[1]=1
#=================Dynamic Programming ===================
#memo is nothing but one list, n no of recursions, area where i am gone memorize the function
# # memo[]	Caches already computed values.
# # count	Counts how many times the function is actually called.
# # fib(n)	Recursive call that checks if result already in memo[], if not computes and stores.
# # [-1] * (n + 1)	Initializes all memo values as "not computed".
#Uses less space 
def fib(n):
    memo=[-1]*(n+1)
    memo[0]=0
    memo[1]=1
    for i in range(2,n+1):
        memo[i]=memo[i-1]+memo[i-2]
    return memo
n=5
print( fib(n))