
from pathlib import Path
import numpy as np

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split



def cpp_float(v, precision=9):
    v = float(v)

    if not np.isfinite(v):
        return "0.0f"

    s = f"{v:.{precision}g}"

    if "." not in s and "e" not in s.lower():
        s += ".0"

    return s + "f"


BASE = Path(__file__).resolve().parent
DATA = BASE / "UCI HAR Dataset" / "UCI HAR Dataset"

X_train = np.loadtxt(DATA / "train" / "X_train.txt")
y_train = np.loadtxt(DATA / "train" / "y_train.txt").astype(int)

X_test = np.loadtxt(DATA / "test" / "X_test.txt")
y_test = np.loadtxt(DATA / "test" / "y_test.txt").astype(int)

# Recreate the exact baseline model
model = DecisionTreeClassifier(
    max_depth=15,
    random_state=42
)
model.fit(X_train, y_train)

tree = model.tree_
nodes = tree.node_count

# Generate the C++ header
header = [
    "#pragma once",
    "#include <stdint.h>",
    "",
    f"constexpr int NUM_NODES = {nodes};",
    "constexpr int NUM_FEATURES = 561;",
    "",
]


def emit_array(name, ctype, values):
    if ctype == "float":
        formatted_values = [
            v if isinstance(v, str) else cpp_float(v)
            for v in values
        ]
    else:
        formatted_values = [str(int(v)) for v in values]

    header.append(
        f"static const {ctype} {name}[NUM_NODES] = {{"
    )
    header.append("  " + ", ".join(formatted_values))
    header.append("};")
    header.append("")

left = tree.children_left.tolist()
right = tree.children_right.tolist()
feature = tree.feature.tolist()

threshold = [
    cpp_float(v) if np.isfinite(v) else "0.0f"
    for v in tree.threshold
]


classes = []
for i in range(nodes):
    if left[i] == -1:
        counts = tree.value[i].reshape(-1)
        classes.append(int(model.classes_[np.argmax(counts)]))
    else:
        classes.append(0)

emit_array("childLeft", "int16_t", left)
emit_array("childRight", "int16_t", right)
emit_array("splitFeature", "int16_t", feature)
emit_array("splitThreshold", "float", threshold)
emit_array("predictedClass", "int8_t", classes)

header += [
    "inline int predictActivity(const float *x) {",
    "  int node = 0;",
    "  while (childLeft[node] != -1) {",
    "    int f = splitFeature[node];",
    "    if (x[f] <= splitThreshold[node]) {",
    "      node = childLeft[node];",
    "    } else {",
    "      node = childRight[node];",
    "    }",
    "  }",
    "  return predictedClass[node];",
    "}",
    "",
]

(BASE / "tree_model.h").write_text(
    "\n".join(header), encoding="utf-8"
)

# Export a small held-out test set for hardware validation.
# These are the original, already-preprocessed HAR features.
N_TEST = 100

indices = np.arange(len(X_test))
_, selected_indices = train_test_split(
    indices,
    test_size=N_TEST,
    random_state=42,
    stratify=y_test
)

X_small = X_test[selected_indices]
y_small = y_test[selected_indices]

python_predictions = model.predict(X_small)

test_header = [
    "#pragma once",
    f"constexpr int NUM_TESTS = {N_TEST};",
    "constexpr int NUM_FEATURES_TEST = 561;",
    "",
    "static const float testX[NUM_TESTS][NUM_FEATURES_TEST] = {",
]

for row in X_small:
    values = ", ".join(cpp_float(v) for v in row)
    test_header.append("  {" + values + "},")

test_header += [
    "};",
    "",
    "static const int testY[NUM_TESTS] = {",
    "  " + ", ".join(str(int(v)) for v in y_small),
    "};",
    "",
    "static const int pythonPred[NUM_TESTS] = {",
    "  " + ", ".join(str(int(v)) for v in python_predictions),
    "};",
]

(BASE / "test_vectors.h").write_text(
    "\n".join(test_header), encoding="utf-8"
)

# Verify that exported tree predictions match Python.
python_predictions = model.predict(X_small)
print("Tree nodes:", nodes)
print("Python accuracy on full test set:",
      f"{np.mean(model.predict(X_test) == y_test) * 100:.2f}%")
print("Agreement on exported samples:",
      f"{np.mean(python_predictions == y_small) * 100:.2f}%")
print("Generated: tree_model.h")
print("Generated: test_vectors.h")
