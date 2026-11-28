from sklearn import svm, metrics
import glob, os.path, re, json

import matplotlib.pyplot as plt
import pandas as pd



files = glob.glob("./lang/18b-lang/train/*.txt")

train_data = []
train_label = []

for file_name in files:
    #label구하기
    basename = os.path.basename(file_name)
    lang = basename.split("-")[0]
    #텍스트 추출하기
    file = open(file_name, "r", encoding = "utf-8")
    text = file.read().lower()
    file.close()
    #알파벳 출현빈도 구하기
    code_a = ord('a')
    code_z = ord('z')
    count = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

    for character in text:
        code_current = ord(character)
        if code_a <= code_current <= code_z:
            count[code_current-code_a] += 1
    #정규화
    total = sum(count)
    count = list(map(lambda n:n/total,count))
    


    #리스트에 넣기
    train_data.append(count)
    train_label.append(lang)


#그래프 준비하기
graph_dict = {}
asclist = [chr(n) for n in range(97,97+26)]
print(asclist)


for i in range(0, len(train_data)):
    label = train_label[i]
    data =train_data[i]

    if not (label in graph_dict):
        graph_dict[label] = data


df = pd.DataFrame(graph_dict, index=asclist)

#그래프 그리기
plt.style.use("default")
df.plot(kind = "bar", ylim = (0,0.15))
plt.savefig("lang.plot.png")
