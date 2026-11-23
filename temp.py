
import glob
import os
from sklearn import svm, metrics

# 텍스트 파일을 학습 데이터로 변환
def load_files(path):
    data = []
    labels = []

    for filename in glob.glob(path):
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read().lower()

        # a~z 알파벳 출현 빈도 계산
        count = [text.count(chr(i)) for i in range(97, 123)]
        total = sum(count)

        if total == 0:
            continue

        freq = [n / total for n in count]

        data.append(freq)
        labels.append(os.path.basename(filename).split("-")[0])

    return data, labels


# 학습용 데이터
train_data, train_label = load_files("./lang/18b-lang/train/*.txt")

# 테스트용 데이터
test_data, test_label = load_files("./lang/18b-lang/test/*.txt")

# SVM 학습
clf = svm.SVC()
clf.fit(train_data, train_label)

# 예측 및 평가
results = clf.predict(test_data)
score = metrics.accuracy_score(test_label, results)

print("예측 결과 :", results)
print("실제 정답 :", test_label)
print("정답률 :", score)
