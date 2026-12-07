from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Dense, Dropout, Activation
from keras.optimizers import Adam 
from keras.utils import to_categorical

import numpy as np
from keras.layers import RandomTranslation
from keras.layers import RandomRotation
from keras.layers import RandomZoom

# MNIST 데이터 읽어 들이기 --- (※1)
(X_train, y_train), (X_test, y_test) = mnist.load_data()
# 데이터를 float32 자료형으로 변환하고 정규화하기 --- (※2)
X_train = X_train.reshape(60000, 784).astype('float32')
X_test  = X_test.reshape(10000, 784).astype('float')
X_train /= 255
X_test  /= 255
# 레이블 데이터를 0-9까지의 카테고리를 나타내는 배열로 변환하기 --- (※2a)
y_train = to_categorical(y_train, 10)
y_test  = to_categorical(y_test, 10)
# 모델 구조 정의하기 --- (※3)
model = Sequential()
model.add(Dense(512, input_shape=(784,)))
model.add(Activation('relu'))
model.add(Dropout(0.2))
model.add(Dense(512))
model.add(Activation('relu'))
model.add(Dropout(0.2))
model.add(Dense(10))
model.add(Activation('softmax'))
# 모델 구축하기 --- (※4)
model.compile(
    loss='categorical_crossentropy',
    optimizer=Adam(),
    metrics=['accuracy'])
# 데이터 훈련하기 --- (※5)
hist = model.fit(X_train, y_train)
# 테스트 데이터로 평가하기 --- (※6)
score = model.evaluate(X_test, y_test, verbose=1)
print('loss=', score[0])
print('accuracy=', score[1])





import numpy as np
from keras.layers import RandomTranslation, RandomElasticTransform

augmentation = Sequential([
    RandomTranslation(0.07, 0.07, fill_mode='constant'),
    RandomElasticTransform(
        factor=1.0,
        scale=(0.15, 0.35),
        fill_mode='constant',
        value_range=(0, 1)
    )
])

epoch = 1
model.optimizer.learning_rate.assign(0.0003)

while score[1] < 0.995:
    epoch += 1

    X_aug = X_train.copy()
    idx = np.random.choice(60000, 30000, replace=False)

    for i in range(0, 30000, 512):
        batch = idx[i:i+512]

        X_aug[batch] = np.asarray(
            augmentation(
                X_train[batch].reshape(-1, 28, 28, 1),
                training=True
            )
        ).reshape(-1, 784)

    hist = model.fit(X_aug, y_train)
    score = model.evaluate(X_test, y_test, verbose=1)

    print('loss=', score[0])
    print('accuracy=', score[1])

    if epoch == 30:
        model.optimizer.learning_rate.assign(0.0001)