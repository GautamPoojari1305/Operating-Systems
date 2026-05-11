import time
import psutil
import os

def main():
    process = psutil.Process(os.getpid())

    start = time.time()

    data = [1] * 10_000_000   # large data
    copy_data = data.copy()   # full copy

    copy_data[0] = 99

    end = time.time()

    memory = process.memory_info().rss / (1024 * 1024)

    print("No COW -> Memory:", round(memory, 2), "MB")
    print("No COW -> Time:", round(end - start, 4), "seconds")

if __name__ == "__main__":
    main()