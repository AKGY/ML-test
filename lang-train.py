from sklearn import svm, metrics
import glob, os.path, re, json
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

from sklearn.datasets import make_circles, make_classification, make_moons
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis
from sklearn.ensemble import AdaBoostClassifier, RandomForestClassifier
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.gaussian_process.kernels import RBF
from sklearn.inspection import DecisionBoundaryDisplay
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier


train_files = glob.glob("./lang/18b-lang/train/*.txt")
test_files = glob.glob("./lang/18b-lang/test/*.txt")

train_data = []
train_label = []

test_data = []
test_label = []

for file_name in train_files:
    # label 구하기
    basename = os.path.basename(file_name)
    lang = basename.split("-")[0]

    #text 추출하기
    file = open(file_name, "r", encoding="utf-8")
    text = file.read().lower()
    file.close()

    # 알파벳 출현 빈도 구하기
    count = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    code_a = ord('a')
    code_z = ord('z')
    for character in text:
        code_current = ord(character)   
        if code_a <= code_current <= code_z:
            count[code_current - code_a] += 1

    # 정규화
    total = sum(count)
    count = list(map(lambda n : n/total,count))

    # 리스트에 넣기
    train_label.append(lang)
    train_data.append(count)


# test data 반복     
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
    test_label.append(lang)
    test_data.append(count)


# 학습시키기
clf = MLPClassifier()
clf.fit(train_data, train_label)
predict = clf.predict(test_data)
score = metrics.accuracy_score(test_label, predict)
print("MLP")
print("Score = ", score)
print("")

clf = AdaBoostClassifier()
clf.fit(train_data, train_label)
predict = clf.predict(test_data)
score = metrics.accuracy_score(test_label, predict)
print("AdaBoost")
print("Score = ", score)
print("")

clf = RandomForestClassifier()
clf.fit(train_data, train_label)
predict = clf.predict(test_data)
score = metrics.accuracy_score(test_label, predict)
print("RandomForest")
print("Score = ", score)
print("")

clf = svm.LinearSVC()
clf.fit(train_data, train_label)
predict = clf.predict(test_data)
score = metrics.accuracy_score(test_label, predict)
print("LinearSVC")
print("Score = ", score)
print("")

clf = GaussianNB()
clf.fit(train_data, train_label)
predict = clf.predict(test_data)
score = metrics.accuracy_score(test_label, predict)
print("Gaussian")
print("Score = ", score)
print("")