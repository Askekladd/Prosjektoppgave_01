# -*- coding: utf-8 -*-
"""
Prosjektoppgave 3
JLN
"""

import pandas as pd
import matplotlib.pyplot as plt

#Oppg a. Leser og lagrer data i tre arrayer
fil1 = "support_uke_24.xlsx"

data = pd.read_excel(fil1)

u_dag = data["Ukedag"].tolist()

kl_slett = pd.to_datetime(data["Klokkeslett"])

varighet = pd.to_datetime(data["Varighet"], format="%H:%M%S", errors="coerce")

score = data["Tilfredshet"]

#Oppg b. Finner antatall henvendelser for hver av de 5 ukedagene
day_count = data["Ukedag"].value_counts()

#Oppg b.Viser antatall henvendelser for hver av de 5 ukedagene
plt.figure()
day_count.plot(kind="bar")
plt.xlabel("Ukedag")
plt.ylabel("Antall")
plt.title("Henvendelser om dagen")
plt.show()

#Oppg c. Finner minste og lengste samtaletid
minste = data["Varighet"].min()
lengste = data["Varighet"].max()

#Printer minste og lengste samtaletid
print(f"Den korteste samtalen i uke 24 var {minste}.")
print(f"Den lengste samtalen i uke 24 var {lengste}.")

#Oppg d. Finner gjennomsnitt
varighet2 = pd.to_timedelta(data["Varighet"])
gjennomsnitt = varighet2.mean()

#Printer gjennomsnitt samtaletid
print(f"Gjennomsnittlig så er samtaler i uke 24 {gjennomsnitt}")

#Oppg e. Finner totalt antall henvendelser mottatt for tidsrommene 08-10, 10-12, 12-14 og 14-16 for uke 24.
time = kl_slett.dt.hour

antall_1 = ((time >= 8) & (time < 10)).sum()
antall_2 = ((time >= 10) & (time < 12)).sum()
antall_3 = ((time >= 12) & (time < 14)).sum()
antall_4 = ((time >= 14) & (time < 16)).sum()

henvendelser = [antall_1, antall_2, antall_3, antall_4]
labels_1 = ["8-10", "10-12", "12-14", "14-16"]

#Totale henvendelser fra perioder visualiserers med pie chart
plt.figure()
plt.pie(henvendelser, labels=labels_1, autopct="%1.1f%%")
plt.title("Totale henvendelser innen hver bolke.")
plt.show()

#Oppg f. Gjør til nummer. Brukes for tilfredshet
score_2 = pd.to_numeric(score, errors="coerce").dropna()

#Teller hvor mange det er innen hver kategori av tilfredshet
detractors = ((score_2 >= 1) & (score_2 < 7)).sum()
passives = ((score_2 >= 7) & (score_2 < 9)).sum()
promoters = ((score_2 >= 9) & (score_2 <= 10)).sum()

tot1 = len(score_2)

detract_1 = (detractors / tot1) * 100
pas_1 = (passives / tot1) * 100
prom_1 = (promoters / tot1) * 100

nps = prom_1 - detract_1

#Oppg f. NPS
print("NPS resultatet er", nps)