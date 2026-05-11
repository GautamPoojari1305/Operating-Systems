import os
import time
import psutil

def main():
    data = [1] * 10_000_000

    start = time.time()

    pid = os.fork()

    if pid == 0:
        # Child process
        data[0] = 99  # triggers Copy-on-Write
        os._exit(0)
    else:
        os.wait()

        end = time.time()

        process = psutil.Process(os.getpid())
        memory = process.memory_info().rss / (1024 * 1024)

        print("COW -> Memory:", round(memory, 2), "MB")
        print("COW -> Time:", round(end - start, 4), "seconds")

if __name__ == "__main__":
    main()