import hashlib


x = input("string to hash: ")

def hash(c):
    c = c.encode()
    m = hashlib.md5()
    m.update(c)
    hashc = m.hexdigest()
    return hashc

print(hash(x))
