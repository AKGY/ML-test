from PIL import Image

img = Image.open("32b-Tokyo-tower.jpg")
img = img.convert("RGB")

counter = 0

for angle in range(-20, 21, 5):
    # 회전
    img2 = img.rotate(angle, expand=True)
    img2.save("./image/" + str(counter) + f"_rotate_{angle}.png")
    counter = counter + 1

    # 반전
    img3 = img2.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    img3.save("./image/" + str(counter) + f"_flip_rotate_{angle}.png")
    counter = counter + 1

print("ok", counter)