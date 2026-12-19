#zertal
import os
import random
import string

MAX_CYCLES = 250
FILE_SIZE = 1024 * 1024

BASE_DIR = os.path.expanduser("~/storage/shared")

MESSAGE = "This is a joke from ZERTAL. Don't cry. 😂🫵\n"
ENCODED = MESSAGE.encode("utf-8")
DATA = (ENCODED * (FILE_SIZE // len(ENCODED) + 1))[:FILE_SIZE]

CHARS = string.ascii_letters + string.digits + "%+@#"

def random_name(length=9):
    return "".join(random.choices(CHARS, k=length))

def main():
    os.makedirs(BASE_DIR, exist_ok=True)
    print("\033[92mOPERATION STARTED\033[0m")

    for _ in range(MAX_CYCLES):
        folder = os.path.join(BASE_DIR, random_name())
        os.makedirs(folder)

        with open(os.path.join(folder, "ZERTAL.txt"), "wb") as file:
            file.write(DATA)

if __name__ == "__main__":
    main()

