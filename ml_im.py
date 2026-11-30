from sklearn import svm, metrics
import glob, os.path, re, json

import matplotlib.pyplot as plt
import pandas as pd


clf = svm.SVC()
clf.fit(train_data, train_label)
predict = clf.predict(test_data)
score = metrics.accuracy_score(test_label, predict)
report = metrics.classification_report(test_label, predict)
print("Score = ", score)
print("=====report=====")
print(report)