FICHIER = "notes.txt"


def charger_notes():
    notes = []
    try:
        fichier = open(FICHIER, "r", encoding="utf-8")
    except FileNotFoundError:
        return notes
    for ligne in fichier:
        morceaux = ligne.strip().split(";")
        if len(morceaux) == 2:
            notes.append([morceaux[0], float(morceaux[1])])
    fichier.close()
    return notes


def sauvegarder_notes(notes):
    fichier = open(FICHIER, "w", encoding="utf-8")
    for note in notes:
        fichier.write(note[0] + ";" + str(note[1]) + "\n")
    fichier.close()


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


def afficher_moyenne(notes):
    if len(notes) == 0:
        print("Aucune note.")
        return
    total = 0
    for note in notes:
        total = total + note[1]
    print("Moyenne :", round(total / len(notes), 2))


def main():
    notes = charger_notes()
    choix = ""
    while choix != "0":
        print()
        print("1. Ajouter une note")
        print("2. Afficher les notes")
        print("3. Supprimer une note")
        print("4. Afficher la moyenne")
        print("0. Quitter")
        choix = input("Votre choix : ")
        if choix == "1":
            ajouter_note(notes)
            sauvegarder_notes(notes)
        elif choix == "2":
            afficher_notes(notes)
        elif choix == "3":
            supprimer_note(notes)
            sauvegarder_notes(notes)
        elif choix == "4":
            afficher_moyenne(notes)
        elif choix != "0":
            print("Choix inconnu.")


main()
