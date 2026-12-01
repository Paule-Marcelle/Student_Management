from student import*

def main():

    while True:
        print("\n=== GESTION ETUDIANTS ===")
        print("1. Ajouter un étudiant")
        print("2. Afficher les étudiants")
        print("3. Rechercher un étudiant")
        print("4. Calculer une moyenne")
        print("5. Supprimer un étudiant")
        print("0. Quitter")

        choix = input(f"Selectionner l'operation a effectuer: ")

        if choix == "1":
            nom = input("Nom de l'étudiant : ")
            notes = input("Entrez les notes séparées par des virgules : ")
            notes = [float(note) for note in notes.split(",")]

            etudiant = ajouter_etudiants(nom, notes)

            print("Étudiant ajouté avec succès !")
            print(etudiant)

        elif choix == "2":
            afficher_etudiants()

        elif choix == "3":
            id_etudiant = int(input("ID de l'étudiant : "))
            resultat = rechercher_etudiants(id_etudiant)

            if resultat:
                print(resultat)
            else:
                print("Étudiant introuvable.")

        elif choix == "4":
            id_etudiant = int(input("ID de l'étudiant : "))
            moyenne = calculer_moyenne(id_etudiant)

            if moyenne is not None:
                print(f"Moyenne : {moyenne:.2f}")
            else:
                print("Étudiant introuvable.")

        elif choix == "5":
            id_etudiant = int(input("ID de l'étudiant : "))
            resultat = supprimer_etudiant(id_etudiant)

            if resultat:
                print("Étudiant supprimé avec succès.")
            else:
                print("Étudiant introuvable.")

        elif choix == "0":
            print("Merci d'avoir utilisé notre application !")
            break

        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    main()