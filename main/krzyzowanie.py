import random
def krzyzowanie_jednopunktowe(rodzic1: str, rodzic2: str):
    N = max(len(rodzic1), len(rodzic2)) #N - długość dłuższego chromosomu
    rodzic1 = rodzic1.zfill(N) 
    rodzic2 = rodzic2.zfill(N) #Wyrównanie chromosomów do równej długości N 
    if N <= 1:
        return rodzic1, rodzic2 
    punkt_przeciecia = random.randint(1, N - 1)  #Losowanie punktu przecięcia
    potomek1 = rodzic1[:punkt_przeciecia] + rodzic2[punkt_przeciecia:]
    potomek2 = rodzic2[:punkt_przeciecia] + rodzic1[punkt_przeciecia:] #Tworzenie potomków przez wymianę segmentów chromosomów
    return potomek1, potomek2 


def krzyzowanie_dwupunktowe(rodzic1: str, rodzic2: str):
    N = max(len(rodzic1), len(rodzic2))
    rodzic1 = rodzic1.zfill(N)
    rodzic2 = rodzic2.zfill(N)  
    if N <= 1:
        return rodzic1, rodzic2
    punkt_przeciecia1 = random.randint(1, N - 1)
    punkt_przeciecia2 = random.randint(punkt_przeciecia1 + 1, N) 
    potomek1 = rodzic1[:punkt_przeciecia1] + rodzic2[punkt_przeciecia1:punkt_przeciecia2] + rodzic1[punkt_przeciecia2:]
    potomek2 = rodzic2[:punkt_przeciecia1] + rodzic1[punkt_przeciecia1:punkt_przeciecia2] + rodzic2[punkt_przeciecia2:]
    return potomek1, potomek2
