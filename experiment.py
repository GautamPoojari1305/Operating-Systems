import os
import time
import psutil
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier

# Different input sizes
sizes = [1_000_000, 5_000_000, 10_000_000, 15_000_000]

# Store results
nocow_memory = []
cow_memory = []
aicow_memory = []

nocow_time = []
cow_time = []
aicow_time = []

process = psutil.Process(os.getpid())

# ----------------------------
# WITHOUT COW
# ----------------------------
for size in sizes:

    start = time.time()

    data = [1] * size
    copy_data = data.copy()

    copy_data[0] = 99

    end = time.time()

    memory = process.memory_info().rss / (1024 * 1024)

    nocow_memory.append(memory)
    nocow_time.append(end - start)

# ----------------------------
# WITH COW
# ----------------------------
for size in sizes:

    data = [1] * size

    start = time.time()

    pid = os.fork()

    if pid == 0:
        data[0] = 99
        os._exit(0)

    else:
        os.wait()

        end = time.time()

        memory = process.memory_info().rss / (1024 * 1024)

        cow_memory.append(memory)
        cow_time.append(end - start)

# ----------------------------
# AI + COW
# ----------------------------

# Train simple AI model
X = [[100], [200], [300], [400]]
y = [0, 1, 0, 1]

model = DecisionTreeClassifier()
model.fit(X, y)

for size in sizes:

    data = [1] * size

    start = time.time()

    prediction = model.predict([[size // 100000]])

    if prediction[0] == 1:
        data = data.copy()
        data[0] = 99

    else:
        pid = os.fork()

        if pid == 0:
            data[0] = 99
            os._exit(0)

        else:
            os.wait()

    end = time.time()

    memory = process.memory_info().rss / (1024 * 1024)

    aicow_memory.append(memory)
    aicow_time.append(end - start)

# ----------------------------
# MEMORY GRAPH
# ----------------------------

plt.figure(figsize=(10, 6))

plt.plot(sizes, nocow_memory, marker='o', label='No COW')
plt.plot(sizes, cow_memory, marker='o', label='COW')
plt.plot(sizes, aicow_memory, marker='o', label='AI + COW')

plt.title("Memory Usage Comparison")
plt.xlabel("Input Size")
plt.ylabel("Memory Usage (MB)")
plt.legend()

plt.savefig("memory_comparison.png")

# ----------------------------
# TIME GRAPH
# ----------------------------

plt.figure(figsize=(10, 6))

plt.plot(sizes, nocow_time, marker='o', label='No COW')
plt.plot(sizes, cow_time, marker='o', label='COW')
plt.plot(sizes, aicow_time, marker='o', label='AI + COW')

plt.title("Execution Time Comparison")
plt.xlabel("Input Size")
plt.ylabel("Time (seconds)")
plt.legend()

plt.savefig("time_comparison.png")

print("Graphs generated successfully!")
