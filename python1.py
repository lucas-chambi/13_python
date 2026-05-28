import multiprocessing
import time
import random

semaforo = None

def init(s):
    global semaforo
    semaforo = s

def processo(aviao):
    global semaforo

    with semaforo:
        print(f"O avião {aviao} entrou em uma das pistas")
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
    sem = None
    i: int = 0
    
    for i in range(12):
        arg[i] = i + 1
        
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(2)
        with multiprocessing.Pool(processes=12, initializer=init, initargs=(sem,)) as pool:
            pool.map(processo, arg)

    #print(arg)

if __name__ == '__main__':
    main()