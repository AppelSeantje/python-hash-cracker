# MD5 hash brute-forcer + dictionary attacker
#### Video Demo: <https://youtu.be/NeB1nxsGL0c>
#### Description
The `project.py` file contains the main logic required to attempt to "crack" MD5 hashes by use of two "modes" which will be explained further below. The `hashgen.py` file is a helper file that generates the necessary hashes to test `project.py`.


#### Usage
In the context of testing the program, I recommend starting by running `python hashgen.py`. This prompts the user for a string which will then return a hashed version of the string for use in testing the main program.

Opening the terminal and running `python project.py -h` or with the option `--help` will provide the user with instructions on how to use the program.

`project.py` requires one of 2 arguments (aside from `-h/--help`).
Running `python project.py -d` or with the option `--dictionary` instead, allows the user to input a hash and attempt to crack it by comparing it to a predefined list of common passwords (dictionary attack). If it fails, the user will be prompted if they'd like to try "brute-force mode" with the same hash.

Running `python project.py -b` or with the option `--bruteforcer` instead, allows the user to input a hash and attempt to crack it by generating a large amount of strings (brute-force attack), hashing those strings and comparing those hashes to the inputted hash. This process can take a while and will not stop until a match is found or until the program is interrupted.

#### Dependencies
- I used the [hashlib](https://docs.python.org/3/library/hashlib.html) built-in library to convert strings to hashes to compare them to other hashes, as well as the documentation.
- I used the [product](https://docs.python.org/3/library/itertools.html#itertools.product) function from the built-in [itertools](https://docs.python.org/3/library/itertools.html#module-itertools) library to efficiently generate thousands of string combinations, as well as the documentation.
- The built-in [argparse](https://docs.python.org/3/library/argparse.html#) library was used to validate and implement command-line options and generate helpful small manuals for said options. The documentation was also consulted for this library.
- The [fullmatch](https://docs.python.org/3/library/re.html#re.fullmatch) function from the built-in [re](https://docs.python.org/3/library/re.html) library was used to validate if the user's input is a valid hash.
- The third-party [pytest](https://pypi.org/project/pytest/) library was used to write unit tests and validate the behaviour of the implemented functions in `project.py`.

Almost all of  the libraries that I used were part of Python's standard library. The only exception is pytest, which readers will need to install to run the unit tests contained in `test_project.py`.
##### Pytest
To install pytest, run `pip install pytest` in your terminal window. To then use it on the test file, run `pytest test_project.py`. This will be explained in more detail in [Unit Tests](#unit-tests).

#### Idea
The initial thought in my head for this project was literally "a hash decrypter or a password brute forcer". I had heard of hashing before and compared a checksum once or twice, so I thought it would be an interesting project. However, after some research into how cryptographic hashing works, I figured out that decoding hashes is very difficult and at the very least infeasible to try to realize in this project. This meant that I had to build a little more around the latter of my ideas, but I still wanted to incorporate hashing in some way. The main function goal for my program that I landed on ended up being a "MD5 hash brute-forcer" with a relatively less advanced option also available in my program in the form of a dictionary attack. At first, I wanted to implement both modes by prompting the user for either a `b` or a `d` but this felt inelegant. This is why I decided to use a command-line in the form of options, which is described more below.


#### What does it do?
When entering `python project.py` the user will quickly be shown an error telling them that one of two arguments (`-d/--dictionary` or `-b/--bruteforcer`) is required. These two options correspond to the aforementioned functionalities of the program. When providing `-d` or `--dictionary` as an option after `project.py`, the program enters what I call "dictionary mode". The user will firstly, be prompted for a hash (specifically the hexadecimal notation of MD5) and the prompt will only accept inputs of this format, exiting the program with an error message when provided an incorrect input. After inputting a hash of the right format, the program will iterate over a wordlist of possible common passwords that is located in the same directory as this README. Every item it iterates over is hashed to the same hashing format as the input of the user(MD5). This 32-character hex string is then compared to the hash that the user provided the program. If the two hashes match, the program prints to the user that the match is found and the string that corresponds to the matched hash. The program then exits. If no match is found, the program keeps iterating until it exhausts the wordlist after which it will inform the user that no match was found and prompt the user if they'd like to try the "brute-force mode" with the same hash. If the user responds affirmatively, the program will either intialize the brute-force mode or the program will exit.

The brute-force mode can be initialized by the dictionary mode failing to find a match as mentioned before, or it can be accessed by using the `-b` or `--bruteforcer` options when running the program from the command-line. When providing a relevant option, the user will be prompted for a hash of the same format as before (the user is not prompted again for a hash if the mode is accessed by the failure of the dictionary mode). The program then starts generating strings character by character, hashing them and comparing them to the inputted hash. If a match is found, the program will inform the user of the word that belongs to the provided hash. Unlike the dictionary mode, the brute-forcer will not stop on its own until a match is found. Generating larger and larger strings while attempting to find a match. This method of finding a corresponding hash is effective, but can be time-consuming. For this reason, I implemented an "easy" way to try to find a match in the form of the dictionary mode.

#### How does it work?

##### hash function
While building the program, I used a helper file called `hashgen.py` which the reader can also find in the same directory as this file. The file is very simple and uses a function identical to one of the same name in `project.py`. All it does, using the hashlib library, is taking a string as input and converting it into a hexadecimal MD5 hash. I used this helper program to generate hashes to input into my main file. This hash is also a string. An earlier incarnation of my project used the `.digest` function of the hashlib libary instead of the `.hexdigest` function that my final project uses. The reason for this was that my vision for the program was to prompt the user for a hash using the input function and then converting that input to a hash using my hash function. The problem that I quickly ran into was that the input function always returns a string. This is completely fine for a hex string like the ones I use in my current program, but `.digest` returns a bytes object which the input function converts into a strings. This effectively transforms the hash into something completely different, hence why I opted for the `.hexdigest` route. The `hash` function is simple, but it is crucial to this project.

##### parser
The first thing one will encounter when reading through my code is the block that initializes the parser (from argparse). I structured the code as recommended in the official documentation of the argparse library. It is written so both of the options or command-line arguments are defined and have a brief explanation when using the `-h` or `--help` option in the command-line that at least one of the arguments is required when running the program.

##### inputval function
I will be describing the functions of my program in order of relevance. One of the first relevant functions is the `inputval` function which takes one argument, the user's input and uses a regular expression to check if the input is a string of 32 characters, only containing characters between a-z and 0-9 and returns `True` or `False` depending on whether the regular expression returns a match. This function is used near the top of the program to immediately validate if the user's input is of the specified format by using a while loop.

##### characters function
The second relevant function (after the aforementioned [hash function](#hash-function)) is the `characters` function which takes no arguments. It first creates an empty list, then it iterates over the characters in the range of 97 to 123, on every iteration `chr` is called to convert the number to the character that represents the relevant unicode. This effectively creates a list from a-z in lower case by appending to the empty list in every iteration. The characters are then joined into a string, concatenated with a capitalized version of the string, a string containing the numbers 0-9 and a series of special characters. This is how I have created the string of characters that I will be pulling from to generate combinations of strings. I have added a reasonable amount of special characters to the string as a proof of concept and decided to not increase it further as the efficiency of the program suffers for every character that I add to the string.

##### iterator function
The next function called `iterator` takes one argument with `1` as a default value and is a generator function. This function calls the [characters function](#characters-function) and utilizes itertools' product function to generate list of strings with each strings length being determined by the aforementioned argument. It achieves this by using a for loop combined with the `yield` keyword, returning 1 value at a time and saving the inner state of the for loop until the next iteration.

##### bruteforce_mode function
The `bruteforce_mode` function also takes one argument (typically the user's input). It then, uses a for loop which calls the [iterator function](#iterator-function) with a value contained in a variable that's also declared in the `bruteforce_mode` function. Every iteration, the value contained within is converted into a string(as it is currently a tuple with 1 value). This string is then passed to the aforementioned [hash function](#hash-function) and checked against the user's input. If the values are the same, a conditional will return an fstring that will eventually inform the user that a match has been found. The for loop I just described is wrapped in a while loop. This means that it will run until a match is found or until it is interrupted by the user or another outside factor. If the loop is not interrupted and the user is looking for the hash of a string containing characters within the characterset I am using, the function will find a match. However, I acknowledge that if the user is trying to find the hash of a string that contains characters that aren't in my characterset, the program will keep running until it finds a match that will never come or until it hits a physical restriction of some sort(if applicable). This is a design decision as including more characters increases the possible combinations of strings that the `bruteforce_mode` function can generate greatly, increasing the needed runtime of the program.
##### dictionary_mode function
The `dictionary_mode` function takes one argument(the user's input). This function first opens the `wordlist.txt` file also located in the same directory as this file. It then reads the file and splits it, returning a list. It then iterates over the list using a for loop, hashes every string in the list using the [hash function](#hash-function) and compares it to the user's input. If a match is found, the function returns an fstring which eventually informs the user that a match was found, similar to the previous function. If a match isn't found when the for loop finishes, the function returns `False`.

##### yesno function and argument validation
To understand why the `yesno` function exist, I first need to explain what caused it to exist. My main function contains the input function used to prompt the user and some conditional logic. The first conditional asks if the `-b` or `--bruteforcer` argument was provided by the user. If it was, it prints a message informing the user that the program is looking for a match after which it calls the [bruteforce_mode function](#bruteforce_mode-function) with the user's input as argument and prints the return value. This should result in a string informing the user that a match has been found before ending the program. If the user provided the `-d` or `--dictionary` argument instead, another conditional will trigger, print the same informational message as the previous conditional and check if the [dictionary_mode function](#dictionary_mode-function) returned `False`. If it did, the program will inform the user that no match was found and a while loop will trigger prompting if they would like to "try brute-forcing mode". The answer to this question is passed to the `yesno` function which returns `"yes"` or `"no"` depending on the answer of the user. This is the last function in the program. The `yesno` function then hands the return value back to a conditional inside the aforementioned while loop. If the return value is equal to `"yes"`, the program will inform the user again that it is looking for a match before calling the [bruteforce_mode function](#bruteforce_mode-function) and attempting to find a match through that function as described before. Assuming the function finds a match, it will print the match, break out of the loop and end the program. If `yesno` returns `"no"`, another conditional is triggered and the program exits. However, if [dictionary_mode](#dictionary_mode-function) does not return `False`, the program immediately prints the string corresponding to the user's input. This concludes the functionality of `project.py`.


#### Unit Tests
- The directory in which my project file is located also includes a file names `test_project.py` containing unit tests to check if the functions in my program behave as they should. I utilized the pytest library which the user can install by running the command `pip install pytest` and subsequently run by running `pytest test_project.py` while in the directory of the file. The first unit test determines whether the [hash function](#hash-function) returns a correct hash when passing a string to it.

- The second one tests if the [characters function](#characters-function) returns the correct string of characters.

- The third tests if the [iterator function](#iterator-function) functions as expected by passing it a value of `1` and asserting that it will return a list of characters of length equal to `1`, the same is done with the argument being `0` which returns an empty list as expected. I did not include tests of any arguments higher than `1` as this would impede readability.

- The fourth test determines if the [bruteforce_mode](#bruteforce_mode-function) functions as expected by passing it a hash and expecting that it returns a string with the corresponding match. Another test inside this test function is directly passing a function call to [hash](#hash-function) with a string as argument and expecting the same string in the return value.

- The [dictionary_mode function](#dictionary_mode-function) is tested in a similar way by passing the return value of the [hash function](#hash-function) call with a string as argument to itself and comparing the end result to its return value.

- The [yesno function](#yesno-function-and-argument-validation) is tested by testing a range of input strings.

- Lastly, the [inputval function](#inputval-function) is given a set of correct hashes and expected to return them as `True`, a string which is expected to be `False` and a hash with a few characters removed which is expected to be returned as `False`.




# Sources
 - The wordlist was sourced from (https://weakpass.com/wordlists/common_passwords.txt_1526)
 - The official python [documentation](https://docs.python.org/3/) was used as educational material and guide.


# Disclaimer
This tool was developed strictly for educational purposes and authorized security testing as part of Harvard's CS50P course. Unauthorized access to computer systems or attempting to crack hashes without explicit permission from the system owner is illegal. The author assumes no responsibility or liability for any misuse or damage caused by this program.
