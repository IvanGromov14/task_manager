def skobki1():
    global n
    n = input()
    for i in n:
        if "(" in n and ")" in n:
            print("yes")
            break
        else:
            print("no")
            break

def skobki2():
    global n
    n = input()
    for i in n:
        if "[" in n and "]" in n:
            print("yes")
            break
        else:
            print("no")
            break

def skobki3():
    global n
    n = input()
    for i in n:
        if "{" in n and "}" in n:
            print("yes")
            break
        else:
            print("no")
            break


def solve_skobki():
    n = input()
    for i in n:
        if len(n) > 100000:
            break
        elif skobki1 and "[" in n or "]" in n and "{" in n or "}":
            print("no")
            break
        elif skobki2 and "(" in n or ")" in n and "{" in n or "}":
            print("no")
            break
        elif skobki3 and "(" in n or ")" in n and "[" in n or "]" in n:
            print("no")
            break
        elif skobki1:
            print("yes")
            break
        elif skobki2:
            print("yes")
            break
        elif skobki3:
            print("yes")
            break
        else:
            print("no")
            break
solve_skobki()
