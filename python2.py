import multiprocessing
import time
import random

def processo(cav):
    dist: int = 0
    fim: int = 0

    while (dist < fim):
        dist += random.randint(2, 4)
        time.sleep(0.5)

def main():
    arg: int = [0]*4
    i: int = 0

    for i in range(4):
        arg[i] = i + 1

    with multiprocessing.Pool(processes=4) as pool:
        pool.map

    #print(arg)

if __name__ == '__main__':
    main()