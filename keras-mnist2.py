import os
import warnings

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TF_FORCE_GPU_ALLOW_GROWTH'] = 'true'

warnings.filterwarnings('ignore')

import numpy as np
import keras
from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Dense, Dropout, Activation
from keras.layers import Input, Reshape, Conv2D
from keras.layers import MaxPooling2D, Flatten
from keras.layers import BatchNormalization
from keras.layers import RandomTranslation, RandomRotation
from keras.layers import RandomZoom
from keras.layers import Add, Rescaling
from keras.optimizers import Adam
from keras.utils import to_categorical
from keras.callbacks import ReduceLROnPlateau, EarlyStopping
from keras.callbacks import Callback

# 학습 결과 출력
class PrintResult(Callback):

    def on_epoch_begin(self, epoch, logs=None):
        self.bar = keras.utils.Progbar(
            target=self.params['steps'],
            stateful_metrics=['accuracy', 'loss']
        )

    def on_train_batch_end(self, batch, logs=None):
        self.bar.update(
            min(batch + 1, self.params['steps']),
            values=[
                ('accuracy', logs['accuracy']),
                ('loss', logs['loss'])
            ]
        )

    def on_epoch_end(self, epoch, logs=None):
        print('loss=', logs['val_loss'])
        print('accuracy=', logs['val_accuracy'])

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

# 검증 데이터 분리
rng = np.random.default_rng(42)
idx = rng.permutation(60000)

X_val = X_train[idx[:5000]]
y_val = y_train[idx[:5000]]

X_train = X_train[idx[5000:]]
y_train = y_train[idx[5000:]]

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
hist = model.fit(
    X_train, y_train,
    epochs=15,
    batch_size=32,
    validation_data=(X_val, y_val),
    callbacks=[PrintResult()],
    verbose=0
)

# CNN 모델 생성
def make_cnn():

    cnn = Sequential()

    cnn.add(Input(shape=(784,)))
    cnn.add(Reshape((28, 28, 1)))

    # 데이터 증강
    cnn.add(RandomTranslation(
        0.07, 0.07, fill_mode='constant'))
    cnn.add(RandomRotation(
        0.025, fill_mode='constant'))
    cnn.add(RandomZoom(
        0.08, 0.08, fill_mode='constant'))

    cnn.add(Conv2D(32, (3, 3), padding='same'))
    cnn.add(BatchNormalization())
    cnn.add(Activation('relu'))

    cnn.add(Conv2D(32, (3, 3), padding='same'))
    cnn.add(BatchNormalization())
    cnn.add(Activation('relu'))

    cnn.add(MaxPooling2D((2, 2)))
    cnn.add(Dropout(0.15))

    cnn.add(Conv2D(64, (3, 3), padding='same'))
    cnn.add(BatchNormalization())
    cnn.add(Activation('relu'))

    cnn.add(Conv2D(64, (3, 3), padding='same'))
    cnn.add(BatchNormalization())
    cnn.add(Activation('relu'))

    cnn.add(MaxPooling2D((2, 2)))
    cnn.add(Dropout(0.2))

    cnn.add(Conv2D(128, (3, 3), padding='same'))
    cnn.add(BatchNormalization())
    cnn.add(Activation('relu'))

    cnn.add(Flatten())

    cnn.add(Dense(128))
    cnn.add(BatchNormalization())
    cnn.add(Activation('relu'))
    cnn.add(Dropout(0.3))

    cnn.add(Dense(10))
    cnn.add(Activation('softmax'))

    cnn.compile(
        loss='categorical_crossentropy',
        optimizer=Adam(learning_rate=0.001),
        metrics=['accuracy'],
        steps_per_execution=16,
        jit_compile=False
    )

    return cnn


# CNN 모델 3개 학습
cnn_models = []

for i in range(3):

    keras.utils.set_random_seed(100 + i)

    cnn = make_cnn()

    lr_scheduler = ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=4,
        min_lr=0.00001,
        verbose=0
    )

    early_stopping = EarlyStopping(
        monitor='val_loss',
        patience=10,
        restore_best_weights=True,
        verbose=0
    )

    cnn.fit(
        X_train, y_train,
        batch_size=128,
        epochs=40,
        validation_data=(X_val, y_val),
        callbacks=[
            lr_scheduler,
            early_stopping,
            PrintResult()
        ],
        verbose=0
    )

    cnn_models.append(cnn)


# 앙상블 모델 구축
inputs = Input(shape=(784,))

outputs = [
    Rescaling(0.1)(model(inputs))
]

for cnn in cnn_models:
    outputs.append(
        Rescaling(0.3)(cnn(inputs))
    )

outputs = Add()(outputs)

ensemble = keras.Model(inputs, outputs)

ensemble.compile(
    loss='categorical_crossentropy',
    metrics=['accuracy'],
    jit_compile=False
)

# 테스트 데이터로 평가하기 --- (※6)
score = ensemble.evaluate(X_test, y_test, verbose=1)

print('\nFinal result')
print('loss=', score[0])
print('accuracy=', score[1])