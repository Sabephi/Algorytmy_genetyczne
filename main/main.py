from krzyzowanie import krzyzowanie_jednopunktowe, krzyzowanie_dwupunktowe  
from mutacja import mutacja  
from selekcja import selekcja_ruletkowa  
import random

def data(path: str):
    items = []
    try:
        with open(path, "r") as f:
            first_line = f.readline().split()
            n = int(first_line[0])  # Liczba przedmiotów
            capacity = int(first_line[1])  # Pojemność plecaka
            all_items = [tuple(map(int, f.readline().split())) for _ in range(n)]
            if n > 25:
                print(f"Za dużo przedmiotów (n > 25). Losuję 25 przedmiotów.")
                items = random.sample(all_items, 25)
                n = 25  
            else:
                items = all_items  # Wczytujemy wszystkie przedmioty
    except FileNotFoundError:
        print(f"Błąd: Nie znaleziono pliku pod ścieżką: {path}")
        return 0, 0, []
    return n, capacity, items


def fitness(chromosom, capacity, items):
    total_value = 0
    total_weight = 0 
    for i in range(len(chromosom)):
        if chromosom[i] == '1': 
            total_value += items[i][0]  # Dodajemy wartość przedmiotu
            total_weight += items[i][1]  # Dodajemy wagę przedmiotu
    if total_weight > capacity:
        return 0  
    return total_value  

#Funkcja tworząca populację na podstawie wszystkich możliwych kombinacji przedmiotów
def stworz_populacje(n, capacity, items):
    populacja = []
    for i in range(2**n):  
        chromosom = ""
        total_weight = 0 
        for j in range(n):
            if (i >> j) & 1: 
                chromosom += '1'
                total_weight += items[j][1]  # Dodajemy wagę przedmiotu
            else:
                chromosom += '0'
        if total_weight <= capacity:
            populacja.append(chromosom)
    return populacja

#Funkcja wybiera najlepszy chromosom na podstawie fitness
def selekcja_najlepszego(populacja, fitnessy):
    best_index = fitnessy.index(max(fitnessy))  # Zwraca indeks chromosomu o najwyższym fitness
    best_chromosom = populacja[best_index]
    return best_chromosom, fitnessy[best_index]

# Główna funkcja
def main():
    path_1 = "dane_AG/large_scale/knapPI_1_100_1000_1"  
    path_2 = "dane_AG/low-dimensional/f2_l-d_kp_20_878"  
    n, capacity, items = data(path_1)
    n1, capacity1, items1 = data(path_2)

    if n > 0 and n1 > 0:
        populacja_0 = stworz_populacje(n, capacity, items)
        populacja_1 = stworz_populacje(n1, capacity1, items1)
        
       
        fitnessy_0 = [fitness(chromosom, capacity, items) for chromosom in populacja_0]
        fitnessy_1 = [fitness(chromosom, capacity1, items1) for chromosom in populacja_1]
        best_chromosom_0, best_fitness_0 = selekcja_najlepszego(populacja_0, fitnessy_0)
        best_chromosom_1, best_fitness_1 = selekcja_najlepszego(populacja_1, fitnessy_1)

  
        print("-- NAJLEPSZY CHROMOSOM DLA PLIKU 1 (Selekcja Najlepszego) --")
        print(f"Chromosom: {best_chromosom_0}, Fitness: {best_fitness_0}")
        print("-" * 40)
        print("-- NAJLEPSZY CHROMOSOM DLA PLIKU 2 (Selekcja Najlepszego) --")
        print(f"Chromosom: {best_chromosom_1}, Fitness: {best_fitness_1}")
        print("-" * 40)
        

        potomek1, potomek2 = krzyzowanie_jednopunktowe(best_chromosom_0, best_chromosom_1)
        zmutowany_potomek1 = mutacja(potomek1)
        zmutowany_potomek2 = mutacja(potomek2)
        
        print("-- CHROMOSOMY POTOMKÓW PO KRZYŻOWANIU (Jednopunktowe) --")
        print(f"Potomek 1: {potomek1}")
        print(f"Potomek 2: {potomek2}")
        print("-" * 40)
        print("-- ZMUTOWANE CHROMOSOMY POTOMKÓW (Jednopunktowe) --")
        print(f"Zmutowany Potomek 1: {zmutowany_potomek1}")
        print(f"Zmutowany Potomek 2: {zmutowany_potomek2}")
        print("-" * 40)
        
        potomek1_dwupunktowe, potomek2_dwupunktowe = krzyzowanie_dwupunktowe(best_chromosom_0, best_chromosom_1)
        zmutowany_potomek1_dwupunktowe = mutacja(potomek1_dwupunktowe)
        zmutowany_potomek2_dwupunktowe = mutacja(potomek2_dwupunktowe)
        

        print("-- CHROMOSOMY POTOMKÓW PO KRZYŻOWANIU (Dwupunktowe) --")
        print(f"Potomek 1: {potomek1_dwupunktowe}")
        print(f"Potomek 2: {potomek2_dwupunktowe}")
        print("-" * 40)
        print("-- ZMUTOWANE CHROMOSOMY POTOMKÓW (Dwupunktowe) --")
        print(f"Zmutowany Potomek 1: {zmutowany_potomek1_dwupunktowe}")
        print(f"Zmutowany Potomek 2: {zmutowany_potomek2_dwupunktowe}")
        print("-" * 40)

        rodzice_0 = selekcja_ruletkowa(populacja_0, fitnessy_0, 2)  # Wybieramy 2 rodziców z pierwszej populacji
        rodzice_1 = selekcja_ruletkowa(populacja_1, fitnessy_1, 2)  # Wybieramy 2 rodziców z drugiej populacji

        print("-- CHROMOSOMY WYBRANE PRZEZ SELEKCJĘ RUELTKOWĄ --")
        print(f"Rodzic 1 (populacja 1): {rodzice_0[0]}")
        print(f"Rodzic 2 (populacja 2): {rodzice_1[0]}")
        print("-" * 40)

        potomek1_ruletka, potomek2_ruletka = krzyzowanie_jednopunktowe(rodzice_0[0], rodzice_1[0])
        zmutowany_potomek1_ruletka = mutacja(potomek1_ruletka)
        zmutowany_potomek2_ruletka = mutacja(potomek2_ruletka)

        print("-- CHROMOSOMY POTOMKÓW PO KRZYŻOWANIU (Selekcja Ruletkowa) --")
        print(f"Potomek 1: {potomek1_ruletka}")
        print(f"Potomek 2: {potomek2_ruletka}")
        print("-" * 40)
        print("-- ZMUTOWANE CHROMOSOMY POTOMKÓW (Selekcja Ruletkowa) --")
        print(f"Zmutowany Potomek 1: {zmutowany_potomek1_ruletka}")
        print(f"Zmutowany Potomek 2: {zmutowany_potomek2_ruletka}")

if __name__ == "__main__":
    main()
