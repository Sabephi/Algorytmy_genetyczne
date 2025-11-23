import random

def selekcja_ruletkowa(populacja, fitnessy, ile_osobnikow):
    suma_fitness = sum(fitnessy)
    if suma_fitness == 0:
        return [random.choice(populacja) for _ in range(ile_osobnikow)]
    prawdopodobienstwa = [f / suma_fitness for f in fitnessy]
    kumulacja = []
    kum = 0
    for p in prawdopodobienstwa:
        kum += p
        kumulacja.append(kum)
    wybrani = []
    for _ in range(ile_osobnikow):
        r = random.random()
        for i, prog in enumerate(kumulacja):
            if r <= prog:
                wybrani.append(populacja[i])
                break
    return wybrani 
