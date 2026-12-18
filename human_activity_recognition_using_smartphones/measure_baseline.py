
from pathlib import Path
from time import perf_counter_ns

import numpy as np
import joblib

from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier

DATA = Path("UCI HAR Dataset") / "UCI HAR Dataset"

X_train = np.loadtxt(DATA / "train" / "X_train.txt")
y_train = np.loadtxt(DATA / "train" / "y_train.txt").astype(int)

X_test = np.loadtxt(DATA / "test" / "X_test.txt")
y_test = np.loadtxt(DATA / "test" / "y_test.txt").astype(int)

# Train the same baseline model
model = DecisionTreeClassifier(
    max_depth=8,
    random_state=42
)
model.fit(X_train, y_train)

# Save the trained model
model_path = Path("decision_tree.joblib")
joblib.dump(model, model_path)

# Test accuracy
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

# Warm up the model
for _ in range(100):
    model.predict(X_test[:1])

# Measure single-sample inference latency
latencies_ms = []

for sample in X_test:
    start = perf_counter_ns()
    model.predict(sample.reshape(1, -1))
    end = perf_counter_ns()

    latencies_ms.append((end - start) / 1_000_000)

latencies_ms = np.array(latencies_ms)

print("\n--- Baseline Complexity Results ---")
print(f"Test accuracy: {accuracy * 100:.2f}%")
print(f"Saved model size: {model_path.stat().st_size} bytes")
print(f"Median latency: {np.median(latencies_ms):.6f} ms")
print(f"95th percentile latency: {np.percentile(latencies_ms, 95):.6f} ms")
print(f"Mean latency: {np.mean(latencies_ms):.6f} ms")
print("Model saved to:", model_path.resolve())
