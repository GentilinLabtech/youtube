import random # Importa la libreria per generare numeri casuali
import string # Importa la libreria con set di caratteri (lettere, numeri)
lunghezza = 12 # Definisce quanto deve essere lunga la password
caratteri = string.ascii_letters + string.digits + string.punctuation # Unisce lettere, numeri e simboli
password = "".join(random.choice(caratteri) for i in range(lunghezza)) # Sceglie caratteri a caso e li unisce
print(f"La tua password è: {password}") # Stampa il risultato finale
