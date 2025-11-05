from classe_mazzo import Mazzo
from classe_mano import Mano

# --- SCRIPT PRINCIPALE ---

semi = ['♠', '♥', '♦', '♣']
valori = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
carte = [f"{valore}{seme}" for seme in semi for valore in valori]

mazzo = Mazzo(carte)
mazzo.mescola()

for i in range(5):
    carte_in_mano = mazzo.pesca()
    
mano = Mano(carte_in_mano)

print("Le tue 5 carte sono:")