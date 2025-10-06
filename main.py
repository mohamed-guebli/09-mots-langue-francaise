#### Imports et définition des variables globales

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires

def read_data(filename):
    f = open(filename, mode='r',encoding='utf8')
    lignes= f.readlines()
    mots = [ligne.strip() for ligne in lignes]
    return mots

"""    s = [24499,28281, 57305, 118091, 199316, 223435, 336455]
    for i in s:
        print(mots[i])
"""

def ensemble_mots(filename):
    """retourne les mots contenus dans filename

    Args:
        filename (str): nom du fichier

    Returns:
        list: la liste des mots
    """
    s = set(read_data(filename))
    return s

def mots_de_n_lettres(mots, n):
    """retourne le sous ensemble des mots de n lettres

    Args:
        mots (set): ensemble de mots
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres
    """
    return {mot for mot in mots if len(mot)==n}


def mots_avec(mots, s):
    """retourne le sous ensemble des mots incluant la lettre l

    Args:
        mots (set): ensemble de mots
        s (str): chaine de caractères à inclure

    Returns:
        set: sous ensemble des mots incluant la chaine de caractères s
    """
    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    """retourne le sous ensemble des mots de n lettres commençant par start et finissant par stop

    Args:
        mots (set): ensemble de mots
        start (str): première lettre
        stop (str): dernière lettre
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres commençant par start et finissant par stop
    """
    return {mot for mot in mots
            if len(mot)==n and mot.startswith(start) and mot.endswith(stop)
            }


def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """effectue une recherche complexe dans un ensemble de mots

    Args:
        mots (set): ensemble de mots
        lstart (list): liste des préfixes
        lmid (list): liste des chaines de caractères intermédiaires
        lstop (list): liste des suffixes
        nmin (int): nombre de lettres minimum
        nmax (int): nombre de lettres maximum

    Returns:
        set: retourne le sous ensemble des mots commençant par une 
        chaine présente dans lstart, contenant une chaine présente dans lmid et finissant
        par une chaine présente dans lstop, avec un nombre de lettres entre nmin et nmax
    """
    result = set()
    for mot in mots:
        # Vérifie la longueur du mot
        if not nmin <= len(mot) <= nmax:
            continue

        # Vérifie que le mot commence par une chaîne de lstart
        if not any(mot.startswith(s) for s in lstart):
            continue

        # Vérifie que le mot se termine par une chaîne de lstop
        if not any(mot.endswith(s) for s in lstop):
            continue

        # Vérifie que le mot contient une chaîne de lmid (ni au début ni à la fin)
        mid_ok = False
        for m in lmid:
            if m in mot and mot.index(m) != 0 and mot.index(m) + len(m) != len(mot):
                mid_ok = True
                break
        if not mid_ok:
            continue

        # Si toutes les conditions sont remplies, ajoute le mot au résultat
        result.add(mot)

    return result


def main():
    pass
    mots = read_data(FILENAME)
    ens = ensemble_mots(FILENAME)

"""
    s ='oo'
    mots = ensemble_mots(FILENAME)
    n = mots_avec(mots,s)
    print(len(n))


    n = 7
    mots = mots_de_n_lettres(ensemble_mots(FILENAME),7)
    print(f"Nombre de mots de {n} lettres : {len(mots)}")

    
   mots = ensemble_mots(FILENAME)
    verif = ["chronophage", "procrastinateur", "dangerosité", "gratifiant"]
    for mot in verif:
        if mot in mots:
            print(f"Le mot '{mot}' est dans le fichier")
        else:
            print(f"Non, '{mot}' n'est pas dans le fichier")
"""



if __name__ == "__main__":
    main()
