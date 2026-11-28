from PIL import Image
import numpy as np

with open("32b-Tokyo-tower.jpg", "rb") as file:
    img = Image.open(file)
    img = img.convert("RGB")
    img = img.resize((64, 64))
    data = np.asarray(img)

    print(len(list(data)))
    print(len(list(data[0])))
    print(data[0][0])

    img.save("test.png")