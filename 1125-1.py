from sklearn import svm, metrics
import glob, os.path, re, json

train_files = glob.glob("./lang/18b-lang/train/*.txt")
test_files = glob.glob("./lang/18b-lang/test/*.txt")

train_data = []
train_label = []

test_data = []
test_label = []

for file_name in train_files:
    #label 구하기
    basename = os.path.basename(file_name)
    lang = basename.split("-")[0]

    #text 추출하기
    print(basename, lang)
    file = open(file_name, "r", encoding="utf-8")
    text = file.read().lower()
    file.close()

    #알파벳 출현 빈도 구하기
    count = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    code_a = ord('a')
    code_z = ord('z')

    for character in text:
        code_current = ord(character)   
        if code_a <= code_current <= code_z:
            count[code_current - code_a] += 1
    #정규화
    total = sum(count)
    count = list(map(lambda n : n/total,count))
    #리스트에 넣기
    train_label.append(lang)
    train_data.append(count)
     
for file_name in test_files:
    basename = os.path.basename(file_name)
    lang = basename.split("-")[0]
    file = open(file_name,"r",encoding = "utf-8")
    text = file.read().lower()
    file.close()
    count = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    code_a = ord("a")
    code_z = ord("z")
    for caracter in text:
        code_current = ord(caracter)
        if code_a <= code_current <= code_z :
            count[code_current - code_a] += 1
    total = sum(count)
    count = list(map(lambda n: n/total, count))
    #리스트에 저장
    test_label.append(lang)
    test_data.append(count)

# SVM 학습
clf = svm.LinearSVC()
clf.fit(train_data, train_label)

predict = clf.predict(test_data)
score = metrics.accuracy_score(test_label, predict)
report = metrics.classification_report(test_label, predict)
print("Score = ", score)
print("---------------Report---------------")
print(report)
'''
import matplotlib.pyplot as plt
import pandas as pd

plt.style.use("dark_background")

fig, ax = plt.subplots(1, 3, figsize=(16, 5))
fig.patch.set_facecolor("#111827")

for a in ax:
    a.set_facecolor("#111827")

# 혼동 행렬
metrics.ConfusionMatrixDisplay.from_predictions(
    test_label, predict,
    cmap="Purples",
    ax=ax[0],
    colorbar=False
)

ax[0].set_title("Confusion Matrix", color="#a78bfa")
ax[0].grid(False)

# 언어별 분류 성능
result = metrics.classification_report(
    test_label, predict, output_dict=True
)

df = pd.DataFrame(result).T
df = df.drop(["accuracy", "macro avg", "weighted avg"])

df[["precision", "recall", "f1-score"]].plot(
    kind="barh",
    ax=ax[1],
    color=["#a78bfa", "#2dd4bf", "#fb7185"]
)

ax[1].set_title("Classification Metrics", color="#a78bfa")
ax[1].set_xlim(0, 1.1)
ax[1].grid(axis="x", alpha=0.15)
ax[1].legend(loc="lower right")

# 정확도 도넛 차트
correct = sum(test_label == predict)
incorrect = len(test_label) - correct

ax[2].pie(
    [correct, incorrect],
    colors=["#2dd4bf", "#fb7185"],
    startangle=90,
    wedgeprops={"width": 0.2}
)

ax[2].text(
    0, 0, f"{score:.2%}",
    ha="center", va="center",
    fontsize=26, fontweight="bold"
)

ax[2].set_title("Accuracy", color="#a78bfa")
ax[2].legend(
    [f"Correct: {correct}", f"Incorrect: {incorrect}"],
    loc="lower center"
)

# 전체 제목
fig.suptitle(
    "SVM | Language Classification Analysis",
    fontsize=20, fontweight="bold"
)

plt.tight_layout()
plt.savefig("result.png", dpi=300)
plt.close()

'''

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

# 데이터 준비
X_train = np.array(train_data)
X_test = np.array(test_data)
y_train = np.array(train_label)
y_test = np.array(test_label)

labels = sorted(set(train_label + test_label))
alphabet = list("abcdefghijklmnopqrstuvwxyz")
x = np.arange(len(labels))

train_predict = clf.predict(train_data)
train_score = metrics.accuracy_score(train_label, train_predict)

correct = np.sum(y_test == predict)
incorrect = len(y_test) - correct

train_counts = [np.sum(y_train == l) for l in labels]
test_counts = [np.sum(y_test == l) for l in labels]

cm = metrics.confusion_matrix(
    test_label, predict, labels=labels
)

precision, recall, f1, support = (
    metrics.precision_recall_fscore_support(
        test_label, predict,
        labels=labels, zero_division=0
    )
)

# 디자인 설정
plt.style.use("dark_background")

BG = "#0b1120"
PANEL = "#172033"
PURPLE = "#a78bfa"
GREEN = "#2dd4bf"
RED = "#fb7185"
YELLOW = "#fbbf24"
BLUE = "#38bdf8"
GRAY = "#94a3b8"

colors = [PURPLE, GREEN, YELLOW, RED]

fig, axes = plt.subplots(4, 3, figsize=(24, 20))
fig.patch.set_facecolor(BG)
ax = axes.flatten()

for a in ax:
    a.set_facecolor(PANEL)
    a.tick_params(colors=GRAY)
    a.grid(alpha=0.08)

    for spine in a.spines.values():
        spine.set_visible(False)


# 1. 학습 / 테스트 데이터 개수 비교
ax[0].bar(x - 0.18, train_counts, 0.36,
          color=PURPLE, label="Train")
ax[0].bar(x + 0.18, test_counts, 0.36,
          color=GREEN, label="Test")

ax[0].set_xticks(x, labels)
ax[0].set_title("01 / Dataset Distribution")
ax[0].set_ylabel("Number of Samples")
ax[0].legend()

for container in ax[0].containers:
    ax[0].bar_label(container, padding=3, fontsize=9)

ax[0].margins(y=0.15)


# 2. 학습 / 테스트 정확도 비교
bars = ax[1].barh(
    ["Train", "Test"],
    [train_score, score],
    color=[PURPLE, GREEN],
    height=0.4
)

ax[1].bar_label(
    bars,
    labels=[f"{train_score:.2%}", f"{score:.2%}"],
    padding=5
)

ax[1].set_xlim(0, 1.15)
ax[1].set_title("02 / Train vs Test Accuracy")


# 3. 정확도 도넛 차트
ax[2].pie(
    [correct, incorrect],
    colors=[GREEN, RED],
    startangle=90,
    wedgeprops={"width": 0.22}
)

ax[2].text(
    0, 0.05, f"{score:.2%}",
    ha="center", va="center",
    fontsize=30, fontweight="bold"
)

ax[2].text(
    0, -0.18, "ACCURACY",
    ha="center", color=GRAY
)

ax[2].legend(
    [f"Correct: {correct}", f"Incorrect: {incorrect}"],
    loc="lower right"
)

ax[2].set_title("03 / Prediction Results")


# 4. Confusion Matrix
metrics.ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
).plot(
    ax=ax[3],
    cmap="magma",
    colorbar=False
)

ax[3].set_title("04 / Confusion Matrix")
ax[3].set_xlabel("Predicted Language")
ax[3].set_ylabel("Actual Language")
ax[3].grid(False)


# 5. Precision / Recall / F1-score
ax[4].barh(
    x - 0.24, precision, 0.22,
    color=PURPLE, label="Precision"
)

ax[4].barh(
    x, recall, 0.22,
    color=GREEN, label="Recall"
)

ax[4].barh(
    x + 0.24, f1, 0.22,
    color=YELLOW, label="F1-score"
)

ax[4].set_yticks(x, labels)
ax[4].set_xlim(0, 1.18)
ax[4].set_title("05 / Classification Metrics")
ax[4].legend(loc="lower right")

for container in ax[4].containers:
    ax[4].bar_label(
        container, fmt="%.4f",
        padding=3, fontsize=8
    )


# 6. 언어별 오분류 개수
errors = cm.sum(axis=1) - np.diag(cm)

bars = ax[5].bar(labels, errors, color=RED)

ax[5].bar_label(bars, padding=4)
ax[5].set_ylim(0, max(1, max(errors)) * 1.3)
ax[5].set_title("06 / Errors by Language")
ax[5].set_ylabel("Incorrect Predictions")


# 언어별 평균 알파벳 출현 빈도
train_freq = np.array([
    X_train[y_train == l].mean(axis=0)
    for l in labels
])

test_freq = np.array([
    X_test[y_test == l].mean(axis=0)
    for l in labels
])

vmax = max(train_freq.max(), test_freq.max())


# 7. 학습 데이터 알파벳 빈도 히트맵
im = ax[6].imshow(
    train_freq * 100,
    cmap="magma",
    aspect="auto",
    vmin=0, vmax=vmax * 100
)

ax[6].set_xticks(range(26), alphabet)
ax[6].set_yticks(x, labels)
ax[6].set_title("07 / Train Character Frequency")
ax[6].grid(False)

fig.colorbar(im, ax=ax[6], label="Frequency (%)")


# 8. 테스트 데이터 알파벳 빈도 히트맵
im = ax[7].imshow(
    test_freq * 100,
    cmap="magma",
    aspect="auto",
    vmin=0, vmax=vmax * 100
)

ax[7].set_xticks(range(26), alphabet)
ax[7].set_yticks(x, labels)
ax[7].set_title("08 / Test Character Frequency")
ax[7].grid(False)

fig.colorbar(im, ax=ax[7], label="Frequency (%)")


# 9. 학습 / 테스트 특성 분포 차이
diff = (test_freq - train_freq) * 100
limit = max(np.abs(diff).max(), 0.001)

im = ax[8].imshow(
    diff,
    cmap="RdBu_r",
    aspect="auto",
    vmin=-limit, vmax=limit
)

ax[8].set_xticks(range(26), alphabet)
ax[8].set_yticks(x, labels)
ax[8].set_title("09 / Feature Distribution Shift")
ax[8].grid(False)

fig.colorbar(im, ax=ax[8], label="Difference (pp)")


# 10. PCA를 이용한 26차원 데이터 시각화
pca = PCA(n_components=2)

train_pca = pca.fit_transform(X_train)
test_pca = pca.transform(X_test)

for i, label in enumerate(labels):

    color = colors[i % len(colors)]

    ax[9].scatter(
        train_pca[y_train == label, 0],
        train_pca[y_train == label, 1],
        color=color,
        alpha=0.15,
        s=10
    )

    ax[9].scatter(
        test_pca[y_test == label, 0],
        test_pca[y_test == label, 1],
        color=color,
        alpha=0.7,
        s=18,
        label=label
    )

# 잘못 분류된 데이터에 X 표시
wrong = y_test != predict

ax[9].scatter(
    test_pca[wrong, 0],
    test_pca[wrong, 1],
    color="white",
    marker="x",
    s=100,
    label="Misclassified"
)

ax[9].set_title("10 / PCA Feature Space")
ax[9].set_xlabel(
    f"PC1 ({pca.explained_variance_ratio_[0]:.1%})"
)
ax[9].set_ylabel(
    f"PC2 ({pca.explained_variance_ratio_[1]:.1%})"
)
ax[9].legend()


# 11. SVM Support Vector 개수
bars = ax[10].barh(
    clf.classes_,
    clf.n_support_,
    color=[colors[i % len(colors)]
           for i in range(len(clf.classes_))]
)

ax[10].bar_label(bars, padding=4)
ax[10].set_title("11 / SVM Support Vectors")
ax[10].set_xlabel("Number of Support Vectors")
ax[10].margins(x=0.2)


# 12. 전체 알파벳 출현 빈도 비교
ax[11].plot(
    alphabet,
    X_train.mean(axis=0) * 100,
    color=PURPLE,
    marker="o",
    linewidth=2,
    label="Train"
)

ax[11].plot(
    alphabet,
    X_test.mean(axis=0) * 100,
    color=GREEN,
    marker="s",
    linestyle="--",
    linewidth=2,
    label="Test"
)

ax[11].fill_between(
    alphabet,
    X_train.mean(axis=0) * 100,
    X_test.mean(axis=0) * 100,
    color=BLUE,
    alpha=0.15
)

ax[11].set_title("12 / Alphabet Frequency Profile")
ax[11].set_ylabel("Frequency (%)")
ax[11].legend()


# 전체 제목
fig.suptitle(
    "SVM  /  LANGUAGE CLASSIFICATION DASHBOARD",
    fontsize=30,
    fontweight="bold",
    color="white",
    y=0.985
)

# 상단 핵심 지표
summary = [
    ("TRAIN SAMPLES", f"{len(train_data):,}", PURPLE),
    ("TEST SAMPLES", f"{len(test_data):,}", BLUE),
    ("ACCURACY", f"{score:.2%}", GREEN),
    ("FEATURES", str(X_train.shape[1]), YELLOW),
    ("LANGUAGES", str(len(labels)), PURPLE),
    ("ERRORS", str(incorrect), RED)
]

for i, (name, value, color) in enumerate(summary):

    xpos = (i + 0.5) / len(summary)

    fig.text(
        xpos, 0.95, name,
        ha="center", color=GRAY,
        fontsize=12
    )

    fig.text(
        xpos, 0.925, value,
        ha="center", color=color,
        fontsize=28, fontweight="bold"
    )

plt.tight_layout(rect=[0.01, 0.02, 0.99, 0.90])

# 이미지 저장
plt.savefig(
    "svm_dashboard.png",
    dpi=200,
    facecolor=BG,
    bbox_inches="tight"
)

plt.close()

print("Dashboard saved: svm_dashboard.png")