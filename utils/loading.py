import time


def dots(text, amount=6, speed=0.25):
    print(text, end="", flush=True)

    for _ in range(amount):
        print(".", end="", flush=True)
        time.sleep(speed)

    print()


def countdown(seconds):

    for number in range(seconds, 0, -1):
        print(number)
        time.sleep(1)