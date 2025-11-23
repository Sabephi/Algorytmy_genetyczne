import random

def mutacja(chromosom: str):
    prawdopodobienstwo_mutacji = 0.1  # 10% szans na mutację każdego bitu
    zmutowany_chromosom = []
    for bit in chromosom:
        if random.random() < prawdopodobienstwo_mutacji:
            if bit == '0':
                zmutowany_chromosom.append('1')
            else: 
                zmutowany_chromosom.append('0')
        else:
            zmutowany_chromosom.append(bit)
    return "".join(zmutowany_chromosom)
#Funkcja przechodzi przez każdy bit chromosomu i z określonym prawdopodobieństwem zmienia go na przeciwny.
