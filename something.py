def kirienko(s: str) -> str:
    stack = []
    mapping = {")": "(", "]": "[", "}": "{"}

    for char in s:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping.keys():
            if not stack or stack[-1] != mapping[char]:
                return "no"
            stack.pop()

    return "yes" if not stack else "no"

s = input().strip()
print(kirienko(s))
