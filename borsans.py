import sys

def size(stack):
    a = len(stack)
    print(a)
def back(stack):
    c = stack[-1]
    print(c)
def pop(stack):
    c1 = stack[-1]
    print(c1)
    stack.discart(c1)
def exit():
    print("bye")
    exit()
def clear(stack):
    stack.clear()
    print("ok")
def push(stack,n):
    stack.append(n)
    print("ok")


def main(stack):
    input_data = sys.stdin.read().strip()
    n = input_data
    if input_data == f"push {n}":
        push(stack,n)
    elif input_data == "pop":
        pop(stack)
    elif input_data == "back":
        back(stack)
    elif input_data == "size":
        size(stack)
    elif input_data == "clear":
        clear(stack)
    elif input_data == "exit":
        exit()
    else:
        print("ERROR NOT FOUND")
stack = []
main(stack)
