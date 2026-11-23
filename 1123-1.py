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
        #print(character)
        code_current = ord(character)
        #print(code_current)
        if code_a <= code_current <= code_z:
            count[code_current - code_a] += 1
    #정규화
    total = sum(count)
    count = list(map(lambda n : n/total,count))
    #리스트에 넣기
    train_label.append(lang)
    train_data.append(count)

    print("label : ",train_label)
    print("data : ",train_data)
   
   
'''
for file_name in test_files:
    basename = os.path.basename(file_name)
    lang = basename.split("-")[0]
    #print(basename, lang)
    with open(file_name, "r", encoding="utf-8") as f:
        text = f.read().lower()
    count = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    code_a = ord('a')
    code_z = ord('z')
'''

for file_name in test_files:
    basename = os.path.basename(file_name)
    lang = basename.split("-")[0]
    file = open(file_name,"r",encoding = "utf-8")
    text = file.read()
    text.lower()
    file.close()
    count = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    code_a = ord("a")
    code_z = ord("z")
    for caracter in text:
        code_current = ord(caracter)
        if code_a <= code_current <= code_z :
            count[code_current - code_a] += 1
    total = sum(count)
    count = map(lambda n: n/total, count)
    #리스트에 저장
    test_label.append(lang)
    test_data.append(count)