input = """9226466333-9226692707,55432-96230,4151-6365,686836-836582,519296-634281,355894-471980,971626-1037744,25107-44804,15139904-15163735,155452-255998,2093-4136,829776608-829880425,4444385616-4444502989,2208288-2231858,261-399,66-119,91876508-91956018,2828255673-2828317078,312330-341840,6464-10967,5489467-5621638,1-18,426-834,3434321102-3434378477,4865070-4972019,54475091-54592515,147-257,48664376-48836792,45-61,1183-1877,24-43"""
# input = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"""
def sol1():
    solution = 0
    for fourchette in input.split(","):
        a = int(fourchette.split("-")[0])
        b = int(fourchette.split("-")[1])
        for i in range(a, b+1):
            if repet_simple(i):
               solution+=i 
    print("solution 1 : ", solution) 



def repet_simple(nombre):
    tableau = str(nombre)
    n = len(tableau)
    if n%2==0:
        if tableau[:n//2]==tableau[n//2:]:
            return True
    else:
        return False


def sol2():
    solution = 0
    for fourchette in input.split(","):
        a = int(fourchette.split("-")[0])
        b = int(fourchette.split("-")[1])
        for i in range(a, b+1):
            if repet_multiple(i):
                # print(i)
                solution+=i 
    print("solution 2 : ", solution) 



def repet_multiple(entrée):
    nombre = str(entrée)
    motif = nombre[0]
    position = 0
    n=0
    while n<len(nombre):
        # print("chiffre : ",nombre[n], "n : ", n)
        # print("motif : ",motif)
        if nombre[n]==motif[position]:
            position+=1
            position%=len(motif)

        else:
            motif = nombre[:n-position+1]
            n-=position
            position=0

        n+=1
    if position==0 and motif[-1]==nombre[-1] and len(motif)<=len(nombre)//2:
        print(entrée)
        return True
    else:
        return False
if __name__ == "__main__":
    #j'ai eu du mal à le trouver ce test 
    # print(repet_multiple(131131))
    sol1()
    sol2()
