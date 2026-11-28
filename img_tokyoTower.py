import hashlib
from PIL import Image
import numpy as np

with open("32b-Tokyo-tower.jpg", "rb") as file:
    string = file.read()
    m = hashlib.md5()
    m.update(string)
    result = m.digest()
    print(result)

with open("./image/12_rotate_10.png", "rb") as file:
    string = file.read()
    m = hashlib.md5()
    m.update(string)
    result = m.digest()
    print(result)

# 이미지 데이터를 Average Hash로 변환하기
def average_hash(fname, size = 16):
    img = Image.open(fname) # 이미지 데이터 열기
    img = img.convert('L') # 그레이스케일로 변환하기 
    img = img.resize((size, size), Image.Resampling.LANCZOS) # 리사이즈하기 
    pixel_data = img.getdata() # 픽셀 데이터 가져오기
    pixels = np.array(pixel_data) # Numpy 배열로 변환하기
    pixels = pixels.reshape((size, size)) # 2차원 배열로 변환하기 
    avg = pixels.mean() # 평균 구하기
    diff = 1 * (pixels > avg) # 평균보다 크면 1, 작으면 0으로 변환하기 
    return diff

# 이진 해시로 변환하기 q
def np2hash(ahash):
    bhash = []
    for nl in ahash.tolist():
        sl = [str(i) for i in nl]
        s2 = "".join(sl)
        i = int(s2, 2) # 이진수를 정수로 변환하기
        bhash.append("%04x" % i)
    return "".join(bhash)



# Average Hash 출력하기
ahash = average_hash('32b-Tokyo-tower.jpg')
print("Average Hash : ")
print(ahash)
print(np2hash(ahash))


# 해밍 거리 구하기
def haming_dist(a, b):
    aa = a.reshape(1, -1)  # 1차원 배열로 변환하기
    bb = b.reshape(1, -1)
    dist = (aa != bb).sum()
    return dist

bhash = average_hash("./image/12_rotate_10.png")
print("Rotated Average Hash : ")
print(bhash)
print(np2hash(bhash))
print(haming_dist(ahash, bhash))