import multiprocessing
import time
import random

semaforo_n = None
semaforo_s = None

def init(sn, ss):
    global semaforo_n
    global semaforo_s
    semaforo_n = sn
    semaforo_s = ss

def processo(aviao):
    global semaforo_n
    global semaforo_s

    with semaforo_n:
        print(f"O avião {aviao} entrou na pista norte")
        print(f"Fase do avião {aviao}: manobrar")
        time.sleep((random.randint(3, 7)) / 10)
        print(f"Fase do avião {aviao}: taxiar")
        time.sleep((random.randint(5, 10)) / 10)
        print(f"Fase do avião {aviao}: decolagem")
        time.sleep((random.randint(6, 8)) / 10)
        print(f"Fase do avião {aviao}: afastamento da área")
        time.sleep((random.randint(3, 8)) / 10)
    
    print(f"O avião {aviao} decolou")

def main():
    arg: str = ['']*12
    sem_n = None
    sem_s = None
    i: int = 0
    
    for i in range(12):
        arg[i] = i + 1
        
    with multiprocessing.Manager() as manager:
        sem_n = manager.Semaphore(1)
        sem_s = manager.Semaphore(1)
        with multiprocessing.Pool(processes=12, initializer=init, initargs=(sem_n, sem_s)) as pool:
            pool.map(processo, arg)

if __name__ == '__main__':
    main()