import pytest
from project import hash
from project import characters
from project import iterator
from project import bruteforce_mode
from project import dictionary_mode
from project import yesno
from project import inputval

def test_hash():
    assert hash("CS50") == "902fb7f84b3b3c612377b78faf4ae831"
    assert hash("Hj1@.>") == "cf5641cdfe9cbfffcd74213ea955781d"


def test_characters():
    assert characters() == "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789~!@#$%^&*.,></:;"

def test_iterator():
    assert list(iterator(1)) == [
                            ('a',), ('b',), ('c',), ('d',), ('e',), ('f',), ('g',), ('h',), ('i',), ('j',), ('k',)
                           , ('l',), ('m',), ('n',), ('o',), ('p',), ('q',), ('r',), ('s',), ('t',), ('u',), ('v',)
                           , ('w',), ('x',), ('y',), ('z',), ('A',), ('B',), ('C',), ('D',), ('E',), ('F',), ('G',), ('H',)
                           , ('I',), ('J',), ('K',), ('L',), ('M',), ('N',), ('O',), ('P',), ('Q',), ('R',), ('S',), ('T',), ('U',), ('V',)
                           , ('W',), ('X',), ('Y',), ('Z',), ('0',), ('1',), ('2',), ('3',), ('4',), ('5',), ('6',), ('7',), ('8',), ('9',)
                           , ('~',), ('!',), ('@',), ('#',), ('$',), ('%',), ('^',), ('&',), ('*',), ('.',), (',',), ('>',), ('<',), ('/',), (':',), (';',)
                           ]
    assert list(iterator(0)) == [()]
    #I didn't include a test of list(iterator(2)) because of the length of that list, but it does function as expected.

#Because of the nature of hashing and bruteforcing those hashes, this might take a while
def test_bruteforce_mode():
    assert bruteforce_mode("902fb7f84b3b3c612377b78faf4ae831") == "'CS50' is a match!"
    assert bruteforce_mode(hash("aB4.")) == "'aB4.' is a match!"


def test_dictionary_mode():
    assert dictionary_mode(hash("america")) == "'america' is a match!"
    assert dictionary_mode(hash("cat")) is False

def test_yesno():
    assert yesno("yes") == "yes"
    assert yesno("y") == "yes"
    assert yesno("Y") == "yes"
    assert yesno("NO") == "no"
    assert yesno("no") == "no"
    assert yesno("n") == "no"
    assert yesno("maybe") == None
    assert yesno(" yEs") == "yes"


def test_inputval():
    assert inputval("908c3145fb0649b4bb074f7d5373efa2") is True
    assert inputval("c7137168361b9e4bf068ffb5bad82a1a") is True
    assert inputval("hash") is False
    assert inputval("c7137168361b9e4bf068ffb5bad82") is False

