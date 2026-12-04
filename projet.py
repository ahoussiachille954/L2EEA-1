import math
def sasir_rayon():
    r=float(input("entrer le rayon"))
    while r<0:
        print("veillez entrer un reel positif")
        r=float (input("entrer le rayon: "))
    return r
              
#FONCTION PERIMETRE

def perimetre(r):
     return 2* math.pi*r

#FONCTION AFFICHER

def afficher(r,p,s):
    print("le rayon est:",r)
    print("le perimetre est:",s)
    print("la surface est:",p)


#FONCTION PRINCIPALE

    def main():
    r=sasir_rayon()
    p=perimetre(rayon)
    s=surface(rayon)
    afficher(rayon,p,s)             
