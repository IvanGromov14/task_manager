import sys
dek = []
def main():
    global digits
    input_data = sys.stdin.read().splitlines()
    digits = "".join(filter(str.isdigit, input_data))
    if input_data == f"push_back {digits}":
        push_back(dek)
    elif input_data == f"push_front {digits}":
        push_front(dek)
    elif input_data == "pop_front":
        pop_front(dek)
    elif input_data == "pop_back":
        pop_back(dek)
    elif input_data == "front":
        front(dek)
    elif input_data == "back":
        back(dek)
    elif input_data == "size":
        size(dek)
    elif input_data == "clear":
        clear(dek)
    elif input_data == "exit":
        out()
    else:
        print("ERROR")


def push_front(dek):
    dek.insert(0,digits)
    print("ok")
    input_data = input()
def push_back(dek):
    dek.insert(-1,digits)
    print("ok")
    input_data = input()
def pop_front(dek):
    c = dek[0:]
    print(c)
    c.pop(0)
    input_data = input()
def pop_back(dek):
    c1 = dek[:-1]
    print(c1)
    c1.pop(-1)
    input_data = input()
def front(dek):
    d = dek[0:]
    print(d)
    input_data = input()
def back(dek):
    d1 = dek[:-1]
    print(d1)
    input_data = input()
def size(dek):
    print(len(dek))
    input_data = input()
def clear(dek):
    dek.clear()
    print("ok")
    input_data = input()
def out():
    print("bye")
    exit()

main()
