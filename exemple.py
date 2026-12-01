def moyenne(a, b):
    """Calcule et retourne la moyenne de deux entiers."""
    return (a + b) / 2

def permutation(a, b):
    """Échange les valeurs de deux entiers et retourne le nouveau couple."""
    return b, a

def puissance(a, b):
    """Calcule et retourne a élevé à la puissance b."""
    return a ** b

# --- Exemple d'utilisation ---
if __name__ == "__main__":
    # Saisie des deux entiers par l'utilisateur
    x = int(input("Entrez le premier entier : "))
    y = int(input("Entrez le deuxième entier : "))

    print(f"\nValeurs initiales : x = {x}, y = {y}")

    # 1. Appel de la fonction moyenne
    res_moyenne = moyenne(x, y)
    print(f"Moyenne de {x} et {y} : {res_moyenne}")

    # 2. Appel de la fonction permutation
    x_perm, y_perm = permutation(x, y)
    print(f"Après permutation : x = {x_perm}, y = {y_perm}")

    # 3. Appel de la fonction puissance
    res_puissance = puissance(x, y)
    print(f"{x} à la puissance {y} : {res_puissance}")
