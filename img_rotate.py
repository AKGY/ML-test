
from PIL import Image
import os, glob
import numpy as np

# 분류 대상 카테고리 선택하기
caltech_dir = "./image/101_ObjectCategories"
categories = ["chair","camera","butterfly","elephant","flamingo"]
nb_classes = len(categories)

# 이미지 크기 지정
image_w = 64
image_h = 64
pixels = image_w * image_h * 3

# 이미지 데이터 읽어 들이기
counter = 0
flag = False

X_train = []
X_test = []
y_train = []
y_test = []

for idx, cat in enumerate(categories):

    # 레이블 지정
    label = [0 for i in range(nb_classes)]
    label[idx] = 1

    # 이미지
    image_dir = caltech_dir + "/" + cat
    files = glob.glob(image_dir + "/*.jpg")

    train_count = int(len(files) * 0.7)

    for i, f in enumerate(files):
        img = Image.open(f)
        img = img.convert("RGB")
        img = img.resize((image_w, image_h))
        data = np.asarray(img)

        if i < train_count:

            X_train.append(data)
            y_train.append(label)

            if flag == False:
                img.save("./image/" + str(counter) + ".png")
                counter = counter + 1

            for angle in range(-20, 20, 5):

                # 회전 데이터 추가
                img2 = img.rotate(angle)
                data = np.asarray(img2)

                X_train.append(data)
                y_train.append(label)

                if flag == False:
                    img2.save("./image/" + str(counter) + ".png")
                    counter = counter + 1

                # 반전 데이터 추가
                img2 = img2.transpose(Image.FLIP_LEFT_RIGHT)
                data = np.asarray(img2)

                X_train.append(data)
                y_train.append(label)

                if flag == False:
                    img2.save("./image/" + str(counter) + ".png")
                    counter = counter + 1

        else:
            X_test.append(data)
            y_test.append(label)

X_train = np.array(X_train)
X_test = np.array(X_test)
y_train = np.array(y_train)
y_test = np.array(y_test)

xy = (X_train, X_test, y_train, y_test)

np.save("./image/5obj.npy", np.array(xy, dtype=object))

print("ok")
print("Train:", len(X_train))
print("Test:", len(X_test))
