from threading import Semaphore, Thread
import time

sem: Semaphore = Semaphore()
stop_event: bool = False


def fun1():
    while not stop_event:
        while True:
            sem.acquire()
            print(1)
            sem.release()
            time.sleep(0.25)


def fun2():
    while not stop_event:
        sem.acquire()
        print(2)
        sem.release()
        time.sleep(0.25)


if __name__ == '__main__':
    t1: Thread = Thread(target=fun1)
    t2: Thread = Thread(target=fun2)

    try:
        t1.start()
        t2.start()
        while True:
            time.sleep(0.1)

    except KeyboardInterrupt:
        print('\nReceived keyboard interrupt, quitting threads.')
        stop_event = True
        t1.join()
        t2.join()
        print('\nThe program terminated its work when Ctrl+C was pressed.')
