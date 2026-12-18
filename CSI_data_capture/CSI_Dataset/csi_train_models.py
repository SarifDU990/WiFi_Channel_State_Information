import json
import os
import time

import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


FOLDER = r"D:\Study Materials DU\Thesis\CSI_data_capture\CSI_Dataset"
DATASET_NPZ = os.path.join(FOLDER, "prepared_dataset.npz")


def build_models():
    """Return baseline ML and neural network models matching the thesis roadmap."""
    return {
        "Random Forest": RandomForestClassifier(
            n_estimators=200, random_state=42, class_weight="balanced"
        ),
        "SVM (RBF)": Pipeline([
            ("scaler", StandardScaler()),
            ("svc", SVC(kernel="rbf", C=3.0, gamma="scale", class_weight="balanced", random_state=42)),
        ]),
        "Gradient Boosting": GradientBoostingClassifier(
            n_estimators=150, max_depth=3, learning_rate=0.08, random_state=42
        ),
        "MLP Neural Net": Pipeline([
            ("scaler", StandardScaler()),
            ("mlp", MLPClassifier(
                hidden_layer_sizes=(64, 32),
                max_iter=800,
                alpha=0.01,
                random_state=42,
            )),
        ]),
    }


def chronological_split_masks(file_ids, win_starts, win_ends, file_lengths, train_ratio=0.70):
    """Split each recording chronologically with zero packet overlap between train and test."""
    train_mask = np.zeros(len(file_ids), dtype=bool)
    test_mask = np.zeros(len(file_ids), dtype=bool)

    for fid, n_pkt in enumerate(file_lengths):
        cutoff = int(train_ratio * n_pkt)
        in_file = file_ids == fid
        train_mask |= in_file & (win_ends <= cutoff)
        test_mask |= in_file & (win_starts >= cutoff)

    return train_mask, test_mask


def evaluate_models(X, y, train_mask, test_mask, class_names, feature_names=None):
    """Train all models on train_mask and compute accuracy, precision, recall, F1, latency."""
    X_train, y_train = X[train_mask], y[train_mask]
    X_test, y_test = X[test_mask], y[test_mask]

    models = build_models()
    results = {}

    for name, model in models.items():
        t0 = time.perf_counter()
        model.fit(X_train, y_train)
        train_time_ms = (time.perf_counter() - t0) * 1000.0

        t1 = time.perf_counter()
        y_pred = model.predict(X_test)
        infer_ms_per_sample = ((time.perf_counter() - t1) * 1000.0) / max(1, len(X_test))

        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, average="macro", zero_division=0)
        rec = recall_score(y_test, y_pred, average="macro", zero_division=0)
        f1 = f1_score(y_test, y_pred, average="macro", zero_division=0)
        cm = confusion_matrix(y_test, y_pred, labels=list(range(len(class_names))))
        report = classification_report(
            y_test, y_pred, target_names=class_names, digits=4, zero_division=0
        )

        top_features = []
        if feature_names is not None and hasattr(model, "feature_importances_"):
            imp = model.feature_importances_
            top_idx = np.argsort(imp)[-10:][::-1]
            top_features = [(str(feature_names[i]), float(imp[i])) for i in top_idx]

        results[name] = {
            "accuracy": float(acc),
            "precision_macro": float(prec),
            "recall_macro": float(rec),
            "f1_macro": float(f1),
            "train_time_ms": float(train_time_ms),
            "infer_ms_per_sample": float(infer_ms_per_sample),
            "confusion_matrix": cm.tolist(),
            "report": report,
            "top_features": top_features,
        }

    return results, len(X_train), len(X_test)


def main():
    data = np.load(DATASET_NPZ, allow_pickle=False)
    X = data["X_features"]
    y = data["y"]
    class_names = [str(c) for c in data["class_names"]]
    sessions = data["sessions"]
    file_ids = data["file_ids"]
    win_starts = data["win_starts"]
    win_ends = data["win_ends"]
    file_lengths = data["file_lengths"]
    feature_names = data["feature_names"]

    # 1. Zero-leakage Chronological Within-Session Split (70% train / 30% test per recording)
    tr_mask, te_mask = chronological_split_masks(file_ids, win_starts, win_ends, file_lengths, 0.70)
    within_res, n_tr, n_te = evaluate_models(
        X, y, tr_mask, te_mask, class_names, feature_names
    )

    print(f"=== Evaluation A: Zero-Leakage Chronological Split (Train={n_tr}, Test={n_te}) ===")
    for name, m in within_res.items():
        print(
            f"  {name:18s} | Acc={m['accuracy']*100:6.2f}% | Prec={m['precision_macro']*100:6.2f}% "
            f"| Rec={m['recall_macro']*100:6.2f}% | F1={m['f1_macro']*100:6.2f}% "
            f"| Infer={m['infer_ms_per_sample']:.3f} ms/win"
        )

    best_name = max(within_res, key=lambda k: within_res[k]["f1_macro"])
    print(f"\nBest Model (Within-Session): {best_name}")
    print(within_res[best_name]["report"])
    if within_res["Random Forest"]["top_features"]:
        print("Top 10 Most Important Features (Random Forest):")
        for fname, val in within_res["Random Forest"]["top_features"]:
            print(f"  {fname:24s}: {val:.4f}")

    # 2. Cross-Session Evaluation (Train ses3 -> Test ses4, Train ses4 -> Test ses3)
    # Test both all 84 features and dynamic-only features (first 34 domain-invariant features)
    dyn_mask = np.array([("_band" not in str(fn)) for fn in feature_names])
    X_dyn = X[:, dyn_mask]

    cross_summary = {}
    for feat_label, X_sub in [("All_84_Features", X), ("Dynamic_34_Features", X_dyn)]:
        res_3to4, _, _ = evaluate_models(X_sub, y, sessions == "3", sessions == "4", class_names)
        res_4to3, _, _ = evaluate_models(X_sub, y, sessions == "4", sessions == "3", class_names)
        cross_summary[feat_label] = {}
        print(f"\n=== Evaluation B: Cross-Session Split ({feat_label}) ===")
        for name in res_3to4:
            acc_avg = 0.5 * (res_3to4[name]["accuracy"] + res_4to3[name]["accuracy"])
            f1_avg = 0.5 * (res_3to4[name]["f1_macro"] + res_4to3[name]["f1_macro"])
            cross_summary[feat_label][name] = {
                "ses3_to_ses4_acc": res_3to4[name]["accuracy"],
                "ses4_to_ses3_acc": res_4to3[name]["accuracy"],
                "mean_acc": float(acc_avg),
                "mean_f1": float(f1_avg),
            }
            print(
                f"  {name:18s} | ses3->4={res_3to4[name]['accuracy']*100:5.1f}% "
                f"| ses4->3={res_4to3[name]['accuracy']*100:5.1f}% "
                f"| Mean Acc={acc_avg*100:5.1f}% | Mean F1={f1_avg*100:5.1f}%"
            )

    # Save structured metrics JSON
    out_json = os.path.join(FOLDER, "model_evaluation_results.json")
    with open(out_json, "w", encoding="utf-8") as fp:
        json.dump(
            {
                "within_session_split": {"n_train": int(n_tr), "n_test": int(n_te), "models": within_res},
                "cross_session_split": cross_summary,
                "best_within_model": best_name,
            },
            fp,
            indent=2,
        )
    print(f"\nSaved metrics JSON: {out_json}")

    # Plot evaluation dashboard
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    # Panel 1: Model Accuracy & Macro-F1 Comparison (Within-Session)
    names = list(within_res.keys())
    accs = [within_res[n]["accuracy"] * 100 for n in names]
    f1s = [within_res[n]["f1_macro"] * 100 for n in names]
    x = np.arange(len(names))
    w = 0.35
    b1 = axes[0].bar(x - w / 2, accs, w, label="Accuracy (%)")
    b2 = axes[0].bar(x + w / 2, f1s, w, label="Macro F1 (%)")
    axes[0].bar_label(b1, fmt="%.1f", fontsize=8)
    axes[0].bar_label(b2, fmt="%.1f", fontsize=8)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(names, rotation=18, ha="right")
    axes[0].set_ylim(0, 112)
    axes[0].set_ylabel("Score (%)")
    axes[0].set_title(f"Within-Session Model Comparison\n(Zero-Leakage Split: Train={n_tr}, Test={n_te})")
    axes[0].legend(loc="lower right")
    axes[0].grid(axis="y", alpha=0.3)

    # Panel 2: Confusion Matrix of Best Model
    cm = np.array(within_res[best_name]["confusion_matrix"])
    im = axes[1].imshow(cm, cmap="Blues")
    axes[1].set_xticks(np.arange(len(class_names)))
    axes[1].set_yticks(np.arange(len(class_names)))
    axes[1].set_xticklabels([c.upper() for c in class_names], rotation=20)
    axes[1].set_yticklabels([c.upper() for c in class_names])
    axes[1].set_xlabel("Predicted Label")
    axes[1].set_ylabel("True Label")
    axes[1].set_title(f"Confusion Matrix: {best_name}\n(Acc={within_res[best_name]['accuracy']*100:.1f}%)")
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            color = "white" if cm[i, j] > cm.max() / 2 else "black"
            axes[1].text(j, i, str(cm[i, j]), ha="center", va="center", color=color, fontweight="bold")
    fig.colorbar(im, ax=axes[1], fraction=0.046)

    # Panel 3: Top-8 Random Forest Features
    top8 = within_res["Random Forest"]["top_features"][:8][::-1]
    f_labels = [t[0] for t in top8]
    f_vals = [t[1] for t in top8]
    axes[2].barh(f_labels, f_vals, color="#2563eb")
    axes[2].set_xlabel("Feature Importance")
    axes[2].set_title("Top-8 CSI Features (Random Forest)")
    axes[2].grid(axis="x", alpha=0.3)

    plt.tight_layout()
    out_png = os.path.join(FOLDER, "Model_Evaluation_Results.png")
    plt.savefig(out_png)
    plt.show()
    print(f"Saved evaluation chart: {out_png}")


if __name__ == "__main__":
    main()
