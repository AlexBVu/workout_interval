# beep interval project
# 11/1/25

import random
import sys
import winsound
import time

def get_min_max():
        try:
                floor = int(input("Minimum interval: "))
                ceiling = int(input("Maximum interval: "))
                if floor > ceiling:
                        raise ValueError("Ceiling is greater than floor!\n")
                return floor, ceiling
        except ValueError as e:
                sys.exit(f"Error: {e}")

def random_beep():
        floor, ceiling = get_min_max()
        interval = random.randint(floor, ceiling)
        print(f"interval is: {interval}\n")
        while True:
                time.sleep(interval)
                winsound.Beep(2500, 750)

def main():
        random_beep()


if __name__ == "__main__":
        main()