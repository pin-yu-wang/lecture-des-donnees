#### Imports et définition des variables globales
import csv
FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l =[]
    with open(filename, 'r', encoding='utf-8') as fichier:
        lecteur = csv.reader(fichier, delimiter=';')
        for ligne in lecteur :
            l.append([int(i) for i in ligne])
        return l


#    l = []
#   with open(filename, 'r', encoding ='utf-8') as fichier:
#        ligne = fichier.readline() # lit la premiere ligne
#       while ligne:
#            mot = ligne.strip() # Supprime les espaces et sauts de ligne en début/fin de ligne.
#            if mot:
#                l.append(mot)
#            ligne = fichier.readline()
#    return l

def get_list_k(l, k):
    n = len(l)
    if k < 0 or k >= n:
        return None
    L = l[k]
    return L

def get_first(L):
    if len(L) == 0:
        return None
    return L[0]

def get_last(L):
    if len(L) == 0:
        return None
    return L[-1]

def get_max(L):
    if len(L) == 0:
        return None
    max = L[0]
    for i in range(len(L)):
        if L[i] > max:
            max = L[i]
    return max

def get_min(L):
    if len(L) == 0:
        return None
    min = L[0]
    for i in range(len(L)):
        if L[i] < min:
            min = L[i]
    return min

def get_sum(L):
    s = 0
    if len(L)==0:
        return None
    for i in range(len(L)):
        s = s + int(L[i])
    return s



#### Fonction principale


def main():
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    L = get_list_k(data, k)
    print(f' {L}, {get_first(L)}, {get_last(L)}, {get_max(L)}, {get_min(L)}, {get_sum(L)}')


if __name__ == "__main__":
    main()
