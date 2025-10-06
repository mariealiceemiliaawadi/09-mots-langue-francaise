#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires

def read_data(filename):
    with open(filename,  mode="r" ,encoding="utf-8") as f:
        return [line.strip() for line in f]


def ensemble_mots(filename):
    return set(read_data(filename))


def mots_de_n_lettres(mots, n):
    return {mot for mot in mots if len(mot) == n}


def mots_avec(mots, s):
    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    return {mot for mot in mots if len(mot) == n and mot.startswith(start) and mot.endswith(stop)}


def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    res = set()
    for mot in mots:
        if nmin <= len(mot) <= nmax:
            if any(mot.startswith(s) for s in lstart) and any(mot.endswith(s) for s in lstop):
                for mid in lmid:
                    idx = mot.find(mid)
                    if idx > 0 and idx + len(mid) < len(mot):
                        res.add(mot)
                        break
    return res


def main():
    mots = read_data(FILENAME)
    ens = set(mots)
    print("Mot 24499 :", mots[24498])
    print("Mot 28281 :", mots[28280])
    print("Mot 57305 :", mots[57304])
    print("Mot 118091 :", mots[118090])
    print("Mot 199316 :", mots[199315])
    print("Mot 223435 :", mots[223434])
    print("Mot 336455 :", mots[336454])
    print("\nPrésence dans le corpus :")
    for mot in ["chronophage", "procrastinateur", "dangerosité", "gratifiant"]:
        print(f"{mot} :", mot in ens)
    mots7 = mots_de_n_lettres(ens, 7)
    print(f"\nNombre de mots de 7 lettres : {len(mots7)}")
    print("Exemples :", random.sample(list(mots7), 5))
    mots_k = mots_avec(ens, 'k')
    print(f"\nNombre de mots avec 'k' : {len(mots_k)}")
    print("Exemples :", random.sample(list(mots_k), 5))
    mots_oo = mots_avec(ens, 'oo')
    print(f"\nNombre de mots avec 'oo' : {len(mots_oo)}")
    print("Exemples :", random.sample(list(mots_oo), 5))
    mots_z_14 = cherche1(ens, 'z', '', 14)
    print(f"\nMots de 14 lettres commençant par 'z' : {len(mots_z_14)}")
    mots_18_z = cherche1(ens, '', 'z', 18)
    print(f"Mots de 18 lettres finissant par 'z' : {len(mots_18_z)}")
    mots_sur_x_ons = {mot for mot in cherche1(ens, 'sur', 'ons', 17) if 'x' in mot}
    print(f"Mots de 17 lettres commençant par 'sur', finissant par 'ons' et contenant 'x' : {len(mots_sur_x_ons)}")
    consonnes = [c for c in 'bcdfghjklmnpqrstvwxz']
    voyelles = [c for c in 'aeiouy']
    mots_8_12 = cherche2(
        ens,
        lstart=consonnes,
        lmid=['ç'],
        lstop=voyelles,
        nmin=8,
        nmax=12
    )
    print(f"\nMots de 8 à 12 lettres commençant par une consonne, finissant par une voyelle et comportant un ç : {len(mots_8_12)}")
    if mots_8_12:
        print("Exemples :", random.sample(list(mots_8_12), min(5, len(mots_8_12))))



if __name__ == "__main__":
    main()




