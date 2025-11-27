def saisir_notes(max_notes=10):
    notes = []
    iterations = 0

    while iterations < max_notes:
        entree = input(f"Entrer la note n°{iterations+1} (0-20) ou 'stop' pour terminer : ")
        if entree.lower() == "stop":
            print("Saisie interrompue par l'utilisateur.")
            break

        try:
            note = float(entree)
        except ValueError:
            print("Entrée invalide ! Veuillez entrer un nombre. (continue)")
            continue  
    if not 0 <= note <= 20:
        print("Note hors limites (0-20). continue.")
        continue
    notes.append(note)
    iterations += 1

    else:
            print("Maximum de notes atteint.")
    if len(notes) == 0:
        print("Aucune note valide saisie.")
        return 0

    moyenne = sum(notes) / len(notes)
    if moyenne < 10:
        mention = "ratrapage"
    elif moyenne < 12:
        mention = "Passable"
    elif moyenne < 14:
        mention = "Assez Bien"
    elif moyenne < 16:
        mention = "Bien"
    else:
        mention = "Très Bien"

    print(f"Moyenne : {moyenne:.2f} / 20")
    print(f"Mention : {mention}")

    return moyenne, mention
