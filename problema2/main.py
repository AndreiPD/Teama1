from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

CALE_CSV = Path(__file__).with_name("data.csv")

date = pd.read_csv(CALE_CSV)

coloane_toate = ["Durata", "Puls", "MaxPuls", "Calorii"]
coloane_primele = ["Durata", "Puls", "Calorii"]
coloane_ultimele = ["Durata", "Puls"]

coloane_lipsa = [coloana for coloana in coloane_toate
                 if coloana not in date.columns]
if coloane_lipsa:
    raise ValueError(f"Lipsesc coloanele din CSV: {coloane_lipsa}")

X = 13
Y = 7

# 1. Grafic pentru toate valorile celor patru coloane
fig1, axe = plt.subplots(2, 2, figsize=(12, 8))
for ax, coloana in zip(axe.flat, coloane_toate):
    ax.plot(date.index + 1, date[coloana], marker="o", linestyle="-")
    ax.set_title(coloana)
    ax.set_xlabel("Numarul inregistrarii")
    ax.set_ylabel(coloana)
    ax.grid(True)

fig1.suptitle("Toate valorile din fisierul data.csv")
fig1.tight_layout()

# 2. Grafic pentru primele X inregistrari din coloanele cerute
primele_X = date[coloane_primele].head(X)

fig2, axe = plt.subplots(3, 1, figsize=(10, 9))
for ax, coloana in zip(axe, coloane_primele):
    ax.plot(primele_X.index + 1, primele_X[coloana], marker="o", linestyle="-")
    ax.set_title(f"Primele {X} valori - {coloana}")
    ax.set_xlabel("Numarul inregistrarii")
    ax.set_ylabel(coloana)
    ax.grid(True)

fig2.tight_layout()

# 3. Grafic pentru ultimele Y valori din Durata si Puls. 13 % 6 = 1: albastru, galben, triunghi in sus
ultimele_Y = date[coloane_ultimele].tail(Y)

fig3, ax = plt.subplots(figsize=(10, 6))
ax.plot(ultimele_Y.index + 1, ultimele_Y["Durata"], color="b", marker="^", linestyle="-", label="Durata")
ax.plot(ultimele_Y.index + 1, ultimele_Y["Puls"], color="y", marker="^", linestyle="-", label="Puls")
ax.set_title(f"Ultimele {Y} valori - Durata si Puls")
ax.set_xlabel("Numarul inregistrarii")
ax.set_ylabel("Valoare")
ax.legend()
ax.grid(True)
fig3.tight_layout()

plt.show()
