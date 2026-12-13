Projet Python — CY-Antibio-Tech
Léo et Auxence — PréING2 BTC
Présentation
Ce programme utilise un fichier CSV contenant des données sur les bactéries vivantes. Il permet de comparer les groupes antibiotique et placebo et de générer des graphiques ainsi que des fichiers de données filtrées.
Avant de lancer le programme
Il faut avoir Python 3 et la bibliothèque matplotlib installés. Si nécessaire, matplotlib peut être installé dans un terminal avec la commande suivante :
python -m pip install matplotlib
Dans le fichier Python, modifier la ligne chemin située au début du programme pour indiquer le chemin absolu du fichier CSV sur votre ordinateur. Par exemple, sous Windows :
chemin = r"C:\Users\VotreNom\Documents\data_real.csv"
Remplacer cet exemple par le chemin réel du fichier. Il faut conserver les guillemets ainsi que la lettre r devant le chemin.
Utilisation
Une fois le chemin modifié, enregistrez le fichier et lancez le programme dans un environnement Python. Les graphiques et les fichiers CSV filtrés sont enregistrés dans le dossier de travail courant.
