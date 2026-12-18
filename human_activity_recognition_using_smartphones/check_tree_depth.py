
from pathlib import Path
import numpy as np

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

BASE = Path(__file__).resolve().parent
DATA = BASE / "UCI HAR Dataset" / "UCI HAR Dataset"

# Load the original UCI HAR dataset
X_train = np.loadtxt(DATA / "train" / "X_train.txt")
y_train = np.loadtxt(
    DATA / "train" / "y_train.txt"
).astype(int)

X_test = np.loadtxt(DATA / "test" / "X_test.txt")
y_test = np.loadtxt(
    DATA / "test" / "y_test.txt"
).astype(int)

depths = [4, 6, 8, 10, 12]

print("\nDecision Tree Depth Experiment")
print("-" * 88)
print(
    f"{'Depth':>7} | {'Nodes':>7} | "
    f"{'Leaves':>7} | {'Train Acc':>11} | "
    f"{'Test Acc':>10} | {'Header Size':>12}"
)
print("-" * 88)

for depth in depths:
    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )
    model.fit(X_train, y_train)

    train_acc = accuracy_score(
        y_train, model.predict(X_train)
    )
    test_acc = accuracy_score(
        y_test, model.predict(X_test)
    )

    nodes = model.tree_.node_count
    leaves = model.tree_.n_leaves

    # Estimate storage for a C++ header generated
    # using the same arrays as export_tree.py.
    header = [
        "#pragma once",
        "#include <stdint.h>",
        "",
        f"constexpr int NUM_NODES = {nodes};",
        "constexpr int NUM_FEATURES = 561;",
        "",
    ]

    tree = model.tree_
    arrays = [
        ("int16_t", tree.children_left),
        ("int16_t", tree.children_right),
        ("int16_t", tree.feature),
        ("float", tree.threshold),
    ]

    classes = []
    for i in range(nodes):
        if tree.children_left[i] == -1:
            counts = tree.value[i].reshape(-1)
            classes.append(
                int(model.classes_[np.argmax(counts)])
            )
        else:
            classes.append(0)

    arrays.append(("int8_t", classes))

    for ctype, values in arrays:
        if ctype == "float":
            formatted = []
            for v in values:
                v = float(v)
                if not np.isfinite(v):
                    formatted.append("0.0f")
                    continue
                s = f"{v:.9g}"
                if "." not in s and "e" not in s.lower():
                    s += ".0"
                formatted.append(s + "f")
        else:
            formatted = [str(int(v)) for v in values]

        header.append(
            f"static const {ctype} array[NUM_NODES] = {{"
        )
        header.append("  " + ", ".join(formatted))
        header.append("};")

    header_size = len("\n".join(header).encode("utf-8"))

    print(
        f"{depth:>7} | {nodes:>7} | {leaves:>7} | "
        f"{train_acc * 100:>10.2f}% | "
        f"{test_acc * 100:>9.2f}% | "
        f"{header_size:>9} bytes"
    )

print("-" * 88)
print("Experiment complete.")
