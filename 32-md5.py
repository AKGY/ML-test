import hashlib

with open("32b-Tokyo-tower.jpg", "rb") as file:
    string = file.read()
    m = hashlib.md5()
    m.update(string)
    result = m.digest()
    print(result)