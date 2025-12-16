import pandas as pd
import numpy as np

data = {
    'Data': ['2023-01-01', '2023-01-01', '2023-01-02', '2023-01-02', '2023-01-03', '2023-01-03', '2023-01-04', '2023-01-04', '2023-01-04'],
    'Prodotto': ['Mela', 'Mela', 'Banana', 'Mela', 'Banana', None, 'Mela', 'Banana', 'Mela'], 
    'Vendite': [100, 100, 80, 90, 60, 50, 110, 70, 110], 
    'Prezzo': [1.2, 1.2, 0.5, 1.2, 0.5, 1.2, 1.2, 0.5, 1.2]
}

# Parte 1 - Caricamento e esplorazione dati

# 1. Leggere il dataset con Pandas.
df = pd.DataFrame(data)

# 2. Visualizzare le prime righe, la struttura (.info()), e statistiche descrittive (.describe()).
print("--- 2. PRIME RIGHE ---")
print(df.head())

print("\n--- 2. STRUTTURA DEL DATASET ---")
print(df.info())

print("\n--- 2. STATISTICHE DESCRITTIVE ---")
print(df.describe())

# Parte 2 - Pulizia

# 3. Gestire valori mancanti (es. sostituire con 0 o media).
print(f"Valori mancanti prima della pulizia:\n{df.isnull().sum()}")
df['Prodotto'] = df['Prodotto'].fillna('Sconosciuto')

# 4. Rimuovere duplicati.
df = df.drop_duplicates()

# 5. Verificare che i tipi di dato siano corretti (date come datetime, quantità come numeri, ecc.).
df['Data'] = pd.to_datetime(df['Data'])
df['Vendite'] = pd.to_numeric(df['Vendite'])
print("\n--- Tipi di dato dopo la correzione ---")
print(df.dtypes)

# Parte 3 - Analisi esplorativa

print("\n--- ANALISI ESPLORATIVA ---")

# 6. Calcolare vendite totali per prodotto
vendite_per_prodotto = df.groupby('Prodotto')['Vendite'].sum()
print("\n6. Vendite Totali per Prodotto:")
print(vendite_per_prodotto)

# 7. Individuare il prodotto più venduto e meno venduto
prodotto_top = vendite_per_prodotto.idxmax()
valore_top = vendite_per_prodotto.max()
prodotto_flop = vendite_per_prodotto.idxmin()
valore_flop = vendite_per_prodotto.min()
print(f"\n7. Best Seller: {prodotto_top} ({valore_top} unità)")
print(f"   Worst Seller: {prodotto_flop} ({valore_flop} unità)")

# 8. Calcolare vendite medie giornaliere
vendite_giornaliere = df.groupby('Data')['Vendite'].sum()
media_giornaliera = vendite_giornaliere.mean()
print(f"\n8. Media vendite giornaliere (globale): {media_giornaliera:.2f} unità/giorno")
print("\nAndamento vendite per giorno:")
print(vendite_giornaliere)