from sklearn.tree import DecisionTreeClassifier
import os
import time
import psutil

def main():
    # Train simple AI model
    X = [[100], [200], [300], [400]]
    y = [0, 1, 0, 1]  # 0 = no modify, 1 = modify

    model = DecisionTreeClassifier()
    model.fit(X, y)

    data = [1] * 10_000_000

    start = time.time()

    prediction = model.predict([[250]])

    if prediction[0] == 1:
        # Copy early
        data = data.copy()
        data[0] = 99
        method = "AI decided: Early Copy"
    else:
        # Use COW
        pid = os.fork()
        if pid == 0:
            data[0] = 99
            os._exit(0)
        else:
            os.wait()
        method = "AI decided: Use COW"

    end = time.time()

    process = psutil.Process(os.getpid())
    memory = process.memory_info().rss / (1024 * 1024)

    print("AI + COW ->", method)
    print("AI + COW -> Memory:", round(memory, 2), "MB")
    print("AI + COW -> Time:", round(end - start, 4), "seconds")

if __name__ == "__main__":
    main()