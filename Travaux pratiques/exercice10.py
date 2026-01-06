import time
def chronometrer_operation():
    debut = time.time()
    total = 0
    for i in range(1, 1_000_001):
        total += i
    fin = time.time()
    print("Temps écoulé :", fin - debut, "secondes")
