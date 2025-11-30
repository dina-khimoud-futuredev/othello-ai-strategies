import matplotlib.pyplot as plt
import numpy as np
from joueurlib import Minmax , AlphaBeta
from jeulib import Jeu

import time






jeu = Jeu()
jeu.demarrer()



# Paramètres pour la simulation
depths = [1, 2, 3, 4]  
nb_appels_minmax = []
temps_execution_minmax = []
nb_appels_alpha_beta = []
temps_execution_alpha_beta = []





# Simulation pour chaque profondeur
for depth in depths:
    # Initialisation du jeu et de l'IA avec profondeur personnalisée
    opts = {"profondeur": depth}
    jeu = Jeu(opts={"interface": False})





#minmax


    ia_noir_minmax = Minmax(jeu, "noir", opts)
    jeu.noir = ia_noir_minmax
    jeu.blanc = Minmax(jeu, "blanc", opts)  
    ia_noir_minmax.demande_coup()
   


#alphabeta


    
    ia_noir_alpha_beta = AlphaBeta(jeu, "noir", opts)
    jeu.noir = ia_noir_alpha_beta
    jeu.blanc = AlphaBeta(jeu, "blanc", opts)
    ia_noir_alpha_beta.demande_coup()








    # Collecte des résultats
    nb_appels_minmax.append(ia_noir_minmax.nb_appels_jouer)
    temps_execution_minmax.append(float(ia_noir_minmax.temps_exe))
    nb_appels_alpha_beta.append(ia_noir_alpha_beta.nb_appels_jouer)
    temps_execution_alpha_beta.append(float(ia_noir_alpha_beta.temps_exe))


# Conversion en millisecondes pour le graphique
temps_execution_minmax_ms = [t * 1000 for t in temps_execution_minmax]
temps_execution_alpha_beta_ms = [t * 1000 for t in temps_execution_alpha_beta]

# Tracer les résultats
plt.figure(figsize=(10, 6))



# Courbes pour le nombre d'appels et le temps d'exécution
plt.plot(depths, nb_appels_minmax, marker='o', markersize=8, label="Minmax - Nombre d'appels", color="blue")
plt.plot(depths, nb_appels_alpha_beta, marker='s', markersize=8, label="AlphaBeta - Nombre d'appels", color="green")
plt.plot(depths, temps_execution_minmax_ms, marker='o', markersize=8, label="Minmax - Temps d'exécution (ms)", color="red")
plt.plot(depths, temps_execution_alpha_beta_ms, marker='s', markersize=8, label="AlphaBeta - Temps d'exécution (ms)", color="purple")

# Ajustements du graphique
plt.title("Comparaison des performances Minmax et AlphaBeta")
plt.xlabel("Profondeur maximale")
plt.ylabel("Valeurs des compteurs")
plt.legend()
plt.grid(True)

# Ajuster l'échelle pour s'assurer que les valeurs sont bien visibles
plt.ylim(0, max(max(temps_execution_minmax_ms), max(temps_execution_alpha_beta_ms)) + 50)

# Afficher le graphique
plt.show()




###########################################################################################################




def simuler_n_parties(n, profondeur_ia1, profondeur_ia2):
    victoires_ia1 = 0
    victoires_ia2 = 0
    score_ia1_total = 0
    score_ia2_total = 0
    temps_total_ia1 = 0
    temps_total_ia2 = 0

    
    for i in range(n):
        
        opts_ia1 = {"profondeur": profondeur_ia1}
        opts_ia2 = {"profondeur": profondeur_ia2}
        jeu = Jeu(opts={"interface": False}) 

        ia1 = Minmax(jeu, "noir", opts_ia1)
        ia2 = Minmax(jeu, "blanc", opts_ia2)

        jeu.noir = ia1
        jeu.blanc = ia2

        
        start_time_ia1 = time.perf_counter()
        ia1.demande_coup()  
        end_time_ia1 = time.perf_counter()
        temps_ia1 = end_time_ia1 - start_time_ia1
        temps_total_ia1 += temps_ia1

        start_time_ia2 = time.perf_counter()
        ia2.demande_coup()  
        end_time_ia2 = time.perf_counter()
        temps_ia2 = end_time_ia2 - start_time_ia2
        temps_total_ia2 += temps_ia2


        score_ia1 = ia1.temps_exe  
        score_ia2 = ia2.temps_exe

        score_ia1_total += score_ia1
        score_ia2_total += score_ia2

        
        if score_ia1 > score_ia2:
            victoires_ia1 += 1
        elif score_ia2 > score_ia1:
            victoires_ia2 += 1

    
    score_moyen_ia1 = score_ia1_total / n
    score_moyen_ia2 = score_ia2_total / n
    temps_moyen_ia1 = temps_total_ia1 / n
    temps_moyen_ia2 = temps_total_ia2 / n


    print(f"Résultats après {n} parties:")
    print(f"Victoires IA 1 : {victoires_ia1} ({(victoires_ia1 / n) * 100:.2f}%)")
    print(f"Victoires IA 2 : {victoires_ia2} ({(victoires_ia2 / n) * 100:.2f}%)")
    print(f"Score moyen IA 1 : {score_moyen_ia1:.2f}")
    print(f"Score moyen IA 2 : {score_moyen_ia2:.2f}")
    print(f"Temps moyen IA 1 : {temps_moyen_ia1:.4f} secondes")
    print(f"Temps moyen IA 2 : {temps_moyen_ia2:.4f} secondes")




simuler_n_parties(10, profondeur_ia1=3, profondeur_ia2=4)











