def isPrime(x):
    if x==1 :
        return False
    for i in range(2,x):
        if x%i==0 :
            return False
    return True

def generate_prime_num(limit):
    dic={}
    ctt=1
    for i in range(1,limit+1):
        if isPrime(i):
            dic[ctt]=i
            ctt+=1
    return dic
def showAllPrime(dic,n):
    print(f"All Prime Number from {1} to {n}")
    for key,val in dic.items():
        print(f"{key} : {val}")
def get_Prime(dic,pos):
    return dic.get(pos)
    
n=int(input("Enter upper limit for primes :"))
dic=generate_prime_num(n)
print("complete")
while True :
    print("\tMenu:")
    print(" \t1. View all primes\n \t2. Get prime by position\n \t3. Exit")
    ch=input("Choose:")
    if ch=="1":
        showAllPrime(dic,n)
    elif ch=="2":
        pos=int(input("Enter position:"))
        if pos in dic :
            print(f"Prime at position {pos} is {get_Prime(dic,pos)}")
        else:
            print("Invalid position")
    elif ch=='3':
        print("Thank You!")
        break
    else:
        print("Invalid choice.")