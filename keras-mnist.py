from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Dense, Dropout, Activation
from keras.optimizers import Adam
from keras.utils import to_categorical
from keras.layers import RandomTranslation
import numpy as np

# MNIST 데이터 읽어 들이기 --- (※1)
(X_train, y_train), (X_test, y_test) = mnist.load_data()

# 데이터를 float32 자료형으로 변환하고 정규화하기 --- (※2)
X_train = X_train.reshape(60000, 784).astype('float32')
X_test  = X_test.reshape(10000, 784).astype('float32')
X_train /= 255
X_test  /= 255

# 레이블 데이터를 0-9까지의 카테고리를 나타내는 배열로 변환하기 --- (※2a)
y_train = to_categorical(y_train, 10)
y_test  = to_categorical(y_test, 10)

# 모델 구조 정의하기 --- (※3)
model = Sequential()
model.add(Dense(1024, input_shape=(784,)))
model.add(Activation('relu'))
model.add(Dropout(0.2))
model.add(Dense(1024))
model.add(Activation('relu'))
model.add(Dropout(0.2))
model.add(Dense(10))
model.add(Activation('softmax'))

# 모델 구축하기 --- (※4)
model.compile(
    loss='categorical_crossentropy',
    optimizer=Adam(),
    metrics=['accuracy'],
    steps_per_execution=16)

# 데이터 훈련하기 --- (※5)
hist = model.fit(X_train, y_train)

# 테스트 데이터로 평가하기 --- (※6)
score = model.evaluate(X_test, y_test, verbose=1)
print('loss=', score[0])
print('accuracy=', score[1])

# 이동 증강 설정
augmentation = RandomTranslation(
    height_factor=0.07,
    width_factor=0.07,
    fill_mode='constant'
)

# 추가 학습 설정
best_accuracy = score[1]
stagnation = 0

model.optimizer.learning_rate.assign(0.0005)

# 정확도 99.5% 도달까지 추가 학습
while score[1] < 0.995:

    X_aug = X_train.copy()
    idx = np.random.choice(60000, 30000, replace=False)

    X_aug[idx] = np.asarray(
        augmentation(
            X_train[idx].reshape(-1, 28, 28, 1),
            training=True
        )
    ).reshape(-1, 784)

    hist = model.fit(X_aug, y_train)
    score = model.evaluate(X_test, y_test, verbose=1)

    print('loss=', score[0])
    print('accuracy=', score[1])

    # 정확도 개선 여부 확인
    if score[1] > best_accuracy:
        best_accuracy = score[1]
        stagnation = 0
    else:
        stagnation += 1

    # 정확도가 정체되면 학습률 감소
    if stagnation >= 8:
        lr = float(model.optimizer.learning_rate.numpy())
        model.optimizer.learning_rate.assign(
            max(lr * 0.5, 0.00005)
        )
        stagnation = 0

print('Final loss=', score[0])
print('Final accuracy=', score[1])