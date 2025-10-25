#Natale ORICELLI & Eliaz ANDRE LE POGAMP
import math
#Fonctions faites en TP utiles au programme

def algoEuclidEtendu(a, b):     #fonctionnel
    if b == 0:
        return 1, 0, a
    
    u1, v1, d = algoEuclidEtendu(b, a % b)
    u = v1
    v = u1 - (a // b) * v1
    
    return u, v, d

def inverse_modulo(a, n):           #fonctionnel
    u, v, d = algoEuclidEtendu(a, n)
    if d != 1:
        raise ValueError("L'inverse de a modulo n n'existe pas, car a et n ne sont pas premiers entre eux.")
    return u % n


def exponentiation_modulaire_rapide(x,expo,mod):    #fonctionnel
    if expo==0:
        return 1
    elif expo==1:
        return x%mod
    elif expo%2==0:
        return exponentiation_modulaire_rapide((x*x)%mod,expo/2,mod)
    else:
       return (x*exponentiation_modulaire_rapide((x*x)%mod,(expo-1)/2,mod))%mod
    
def exponentiation_rapide(x,expo): #fonctionnel
    if expo==0:
        return 1
    elif expo==1:
        return x
    elif expo%2==0:
        return exponentiation_rapide((x*x),expo/2,)
    else:
       return (x*exponentiation_rapide((x*x),(expo-1)/2))

def factorization(m):           #fonctionnel aussi
    facteurs = []
    # Iteration a travers les nombres de 2 a la racine carree de m
    for i in range(2, int(math.sqrt(m)) + 1):
        # Si i divise m
        while m % i == 0:
            # Ajouter i a la liste des facteurs
            facteurs.append(i)
            # Mettre a jour m en le divisant par i
            m //= i
    # Si m est superieur a 1, il s'agit d'un facteur premier restant
    if m > 1:
        facteurs.append(m)
    return facteurs

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#Projet
#ALGO1
def computation(n,n0):            #code semble bon mais pas fonctionnel car renvoie un nombre a virgule alors que ca devrait etre un unique entier
    M = 2 * math.ceil( n / exponentiation_rapide(math.log(n),3))
    N = math.ceil((n + n0 + 1) * (math.log(10) / math.log(2 * math.e * M)))
    b = 0
    c = 0
    for k in range((M+1)*N):
        x = 4*(exponentiation_modulaire_rapide(10,n,2*k+1))
        b = b+ exponentiation_rapide(-1,k)*math.floor(x/(2*k+1))
    for k in range(N):
        x = sum_of_binomials_mod(N, k, 2 * M * N + 2 * k + 1)
        y = exponentiation_modulaire_rapide(exponentiation_rapide(5,N-2)*exponentiation_rapide(10,n-N+2)*x,1,(2*M*N)+2*k+1)
        c = math.fmod(c+exponentiation_rapide(-1,k)*y/(2*M*N+2*k+1), 1) #on garde que la partie fractionnaire de c
    x = b - c - math.floor(b-c)
    return x

#ALGO2
def sum_of_binomials_mod(N, k, m):
    # STEP 1: Compute primes factors
    factor = factorization(m)
    factors = []
    for i in range(len(factor)):
        if factor[i]<= k :
            factors.append(factor[i])
    
    # Step 2: Initialize A, B, C, and R array
    A = 1
    B = 1
    C = 1
    R = []
    for i in range(len(factors)):
        R.append(1)

    # Step 3: Compute the sum
    for j in range(1, k + 1):
        a = N - j + 1
        b = j
        
        a_star = a
        b_star = b
        alpha = [0] * len(factors)
        beta = [0] * len(factors)
        
        # Decompose a and b
        for i, p in enumerate(factors):
            while a_star % p == 0:
                alpha[i] += 1
                a_star //= p
            while b_star % p == 0:
                beta[i] += 1
                b_star //= p
        
        # Update R, A, B
        for i in range(len(factors)):
            R[i] = R[i] * exponentiation_modulaire_rapide(factors[i],alpha[i]-beta[i],m)
        
        A = (A * a_star) % m
        B = (B * b_star) % m
        prodR = 1

        for i in range(len(R)):
            prodR = (prodR * R[i]) % m
        
        C = (C*b_star + A*prodR) %m
        
    # Step 4: Compute S 
    return (C/B)%m
    #Ici il faudrait utiliser la fonction inverse_modulo qu'on a implementee en TP comme ca : 
    #return inverse_modulo(C/B, m)
    #Mais ca leve SYSTeMATIQUEMENT la ValueError car  C/B et m ne sont pas premiers entre eux. C'est une defaillance qu'on a pas reussi a resoudre
    #Et on prefere rendre un programme qui compile mais est faux plutot qu'un qui leve une exception a chaque execution.

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#Tests des valeurs
print(sum_of_binomials_mod(3,2,15))
print(computation(5,0))
