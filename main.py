def ajouter_note(notes):
    matiere = input("Matiere : ").replace(";", " ")
    texte = input("Note sur 20 : ").replace(",", ".")
    try:
        valeur = float(texte)
    except ValueError:
        print("Ce n'est pas un nombre.")
        return
    if valeur >= 0 and valeur <= 20:
        notes.append([matiere, valeur])
        print("Note ajoutee.")
    else:
        print("La note doit etre entre 0 et 20.")


def afficher_notes(notes):
    if len(notes) == 0:
        print("Aucune note.")
    for i in range(len(notes)):
        print(i + 1, "-", notes[i][0], ":", notes[i][1])


def supprimer_note(notes):
    afficher_notes(notes)
    if len(notes) == 0:
        return
    texte = input("Numero a supprimer : ")
    try:
        numero = int(texte)
    except ValueError:
        print("Ce n'est pas un numero.")
        return
    if numero >= 1 and numero <= len(notes):
        notes.pop(numero - 1)
        print("Note supprimee.")
    else:
        print("Numero inconnu.")


def main():
    notes = []
    choix = ""
    while choix != "0":
        print()
        print("1. Ajouter une note")
        print("2. Afficher les notes")
        print("3. Supprimer une note")
        print("0. Quitter")
        choix = input("Votre choix : ")
        if choix == "1":
            ajouter_note(notes)
        elif choix == "2":
            afficher_notes(notes)
        elif choix == "3":
            supprimer_note(notes)
        elif choix != "0":
            print("Choix inconnu.")


main()
