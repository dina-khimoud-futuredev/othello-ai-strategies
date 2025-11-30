import interfacelib
import numpy as np
import time


class Joueur:
	def __init__(self, partie, couleur, opts={}):
		self.couleur = couleur
		self.couleurval = interfacelib.couleur_to_couleurval(couleur)
		self.jeu = partie
		self.opts = opts

	def demande_coup(self):
		pass


class Humain(Joueur):   

	def demande_coup(self):       
		pass




class IA(Joueur):
    
	def __init__(self, partie, couleur, opts={}):
		super().__init__(partie,couleur,opts)
		self.temps_exe = 0
		self.nb_appels_jouer = 0
		


class Random(IA):
	def demande_coup(self):
		coups_valides = self.jeu.plateau.liste_coups_valides(self.couleurval)
		index_aleatoire = np.random.randint(0, len(coups_valides))
		return coups_valides[index_aleatoire]
	


class Minmax(IA):

    
	def evaluation(self, plateau):
		score = 0
		for i in range(plateau.taille):
			for j in range(plateau.taille):
				if plateau.tableau_cases[i][j] == self.couleurval:
					score += 1
				elif plateau.tableau_cases[i][j] == -self.couleurval:
					score -= 1
		return score

	






	



	def demande_coup(self):
		#print(f"Temps avant : {self.temps_exe:.6f}")
		start_time = time.perf_counter() 
		meilleur_coup = None
		meilleur_score = float('-inf')
		profondeur_max = self.opts.get("profondeur", 3)  

        
		for coup in self.jeu.plateau.liste_coups_valides(self.couleurval):
			copie_plateau = self.jeu.plateau.copie()
			copie_plateau.jouer(coup, self.couleurval)
			self.nb_appels_jouer += 1  

            
			score = self.minimax(copie_plateau, profondeur=self.opts.get("profondeur", 3), maximisant=False)

        
			if score > meilleur_score:
				meilleur_score = score
				meilleur_coup = coup

		end_time = time.perf_counter()
		temps_pris = end_time - start_time
		self.temps_exe += temps_pris  
		#print(f"Temps après : {self.temps_exe:.6f}, Temps pris pour ce coup : {temps_pris:.6f}")


		#print(f"Meilleur coup trouvé : {meilleur_coup} avec un score de {meilleur_score}")
		return meilleur_coup
		
		







	def minimax(self, plateau, profondeur, maximisant):
		#print(f"Appel à minimax avec profondeur {profondeur}")
		if profondeur == 0 or not plateau.existe_coup_valide(self.couleurval) and not plateau.existe_coup_valide(-self.couleurval):
			return self.evaluation(plateau)

		if maximisant:
            #maximisation 
			max_eval = float('-inf')
			for coup in plateau.liste_coups_valides(self.couleurval):
				copie_plateau = plateau.copie()
				copie_plateau.jouer(coup, self.couleurval)
				self.nb_appels_jouer += 1  
				eval = self.minimax(copie_plateau, profondeur - 1, False)
				max_eval = max(max_eval, eval)
			return max_eval
		else:
            # minimisation
			min_eval = float('inf')
			for coup in plateau.liste_coups_valides(-self.couleurval):
				copie_plateau = plateau.copie()
				copie_plateau.jouer(coup, -self.couleurval)
				eval = self.minimax(copie_plateau, profondeur - 1, True)
				min_eval = min(min_eval, eval)
			return min_eval
	



import time

class AlphaBeta(IA):




	def evaluer_coup(self, plateau, coup, joueur):
		copie_plateau = plateau.copie()
		copie_plateau.jouer(coup, joueur)
		return self.evaluation(copie_plateau)




	def evaluation(self, plateau):
    
		score = 0
		taille = plateau.taille
		coins = [(0, 0), (0, taille - 1), (taille - 1, 0), (taille - 1, taille - 1)]
		bord_value = 5
		coin_value = 20

    
		coups_joueur = len(plateau.liste_coups_valides(self.couleurval))
		coups_adversaire = len(plateau.liste_coups_valides(-self.couleurval))
		mobilité_score = 10 * (coups_joueur - coups_adversaire)

		for i in range(taille):
			for j in range(taille):
				case = plateau.tableau_cases[i][j]
				if case == self.couleurval:
					score += 1  
					if (i, j) in coins:
						score += coin_value  
					elif i == 0 or i == taille - 1 or j == 0 or j == taille - 1:
						score += bord_value  
				elif case == -self.couleurval:
					score -= 1
					if (i, j) in coins:
						score -= coin_value
					elif i == 0 or i == taille - 1 or j == 0 or j == taille - 1:
						score -= bord_value

		return score + mobilité_score






	def demande_coup(self):
		start_time = time.perf_counter()
		profondeur_max = self.opts.get("profondeur", 3)
		alpha = float('-inf')
		beta = float('inf')

        
		coups_possibles = self.jeu.plateau.liste_coups_valides(self.couleurval)
		if not coups_possibles:
			return None  

        
		_, meilleur_coup = self.alphabeta(self.jeu.plateau, profondeur_max, self.couleurval, alpha, beta)

		end_time = time.perf_counter()
		self.temps_exe += (end_time - start_time)

		return meilleur_coup

	def alphabeta(self, N, profondeur, joueur, alpha, beta):
        
		coups_possibles = N.liste_coups_valides(joueur)
		if profondeur == 0 or not coups_possibles:
			return self.evaluation(N), None
		
		# Trier les coups en fonction de la fonction d'évaluation
		coups_possibles.sort(key=lambda coup: self.evaluer_coup(N, coup, joueur), reverse=(joueur == self.couleurval))


		if joueur == self.couleurval:
            # Maximisation
			meilleur_score = float('-inf')
			meilleur_coup = None
			for coup in coups_possibles:
				E = N.copie()
				E.jouer(coup, joueur)
				self.nb_appels_jouer += 1
				score, _ = self.alphabeta(E, profondeur - 1, -joueur, alpha, beta)

				if score > meilleur_score:
					meilleur_score = score
					meilleur_coup = coup

				alpha = max(alpha, meilleur_score)

                # Coupure Beta 
				if alpha >= beta:
					break

			return meilleur_score, meilleur_coup

		else:
            # Minimisation
			pire_score = float('inf')
			pire_coup = None
			for coup in coups_possibles:
				E = N.copie()
				E.jouer(coup, joueur)
				score, _ = self.alphabeta(E, profondeur - 1, -joueur, alpha, beta)

				if score < pire_score:
					pire_score = score
					pire_coup = coup
				beta = min(beta, pire_score)

                # Coupure Alpha 
				if alpha >= beta:
					break

			return pire_score, pire_coup
		
	

	