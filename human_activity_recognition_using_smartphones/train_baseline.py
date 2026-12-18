
from pathlib import Path

import numpy as np
from sklearn.metrics import accuracy_score, classification_report
from sklearn.tree import DecisionTreeClassifier

# Dataset location
DATA = Path("UCI HAR Dataset") / "UCI HAR Dataset"

# Load training data
X_train = np.loadtxt(DATA / "train" / "X_train.txt")
y_train = np.loadtxt(DATA / "train" / "y_train.txt").astype(int)

# Load testing data
X_test = np.loadtxt(DATA / "test" / "X_test.txt")
y_test = np.loadtxt(DATA / "test" / "y_test.txt").astype(int)

print("Training features:", X_train.shape)
print("Training labels:", y_train.shape)
print("Testing features:", X_test.shape)
print("Testing labels:", y_test.shape)

# Create and train model
model = DecisionTreeClassifier(
    max_depth=8,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate on unseen test data
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("\nModel: Decision Tree")
print(f"Test accuracy: {accuracy * 100:.2f}%")
print("\nClassification report:")
print(classification_report(y_test, predictions))
