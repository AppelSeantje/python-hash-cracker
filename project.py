import hashlib
from itertools import product
import argparse
from re import fullmatch

def main():

    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-d", "--dictionary", help="starts a dictionary attack on the inputted hash, returning 'no match found' if unsuccessful", action="store_true")
    group.add_argument("-b", "--bruteforcer",help="starts a brute-force attack on the inputted hash, continuing until a match is found",  action="store_true")
    args = parser.parse_args()

    while True:
        userinput = input("Input valid MD5 hash: ").lower().strip()
        if inputval(userinput) is True:
            break

    mstring = "Looking for matches..."
    dictm = dictionary_mode(userinput)

#checks which option was used and prompts the user for brute-force mode if no match is found in dict mode
    if args.bruteforcer:
        print(mstring)
        print(bruteforce_mode(userinput))
    elif args.dictionary:
        print(mstring)
        if dictm is False:
            print("No match found")
            while True:
                question = input("Try brute-force mode?(y/n): ")
                if yesno(question) == "yes":
                    print(mstring)
                    print(bruteforce_mode(userinput))
                    break
                elif yesno(question) == "no":
                    break
        else:
            print(dictm)

#checks user's answer to prompt
def yesno(y):
    y = y.strip().lower()
    if y == "y" or y == "yes":
        return "yes"
    elif y == "n" or y == "no":
        return "no"

#checks if userinput is a valid hash
def inputval(u):
    check = fullmatch(r"[a-z0-9]{32}", u)
    if check:
        return True
    else:
        return False



#turns a string into a hexadecimal md5 hash
def hash(c):
    c = c.encode()
    m = hashlib.md5()
    m.update(c)
    hashc = m.hexdigest()
    return hashc




#generates the list of characters
def characters():
    characters = []
    for l in range(97, 123):
        l = chr(l)
        characters.append(l)
    characters = "".join(characters)
    characters = characters + characters.upper() + "0123456789" + "~!@#$%^&*.,></:;"
    return characters


#generates combinations of length equal to x
def iterator(x=1):
    characterset = characters()
    for c in product(characterset, repeat=x):
        yield c

#loops over combinations until finding a match
def bruteforce_mode(u):
    i = u
    x = 1
    while True:
        m = 0
        for c in iterator(x):
            c = "".join(c)
            if hash(c) == i:
                m = 1
                return f"'{c}' is a match!"
        if m == 1:
            break
        x += 1



#loops over wordlist and checks hashed words against the inputted hash
def dictionary_mode(i):
    if inputval(i):
        with open("/workspaces/295971967/project/wordlist.txt") as f:
                read_data = f.read()
                read_data = read_data.split()

                for w in read_data:
                    if hash(w) == i:
                        return f"'{w}' is a match!"
                return False












if __name__ == "__main__":
    main()






