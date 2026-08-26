import sys

def kirienko():
  stack = []
  lines = sys.stdin.read().splitlines()

  for line in lines:
    if not line.strip():
      continue
    parts = line.split()
    command = parts[0]

    if command == 'push':
      n = int(parts[1])
      stack.append(n)
      print('ok')
    elif command == 'pop':
      if len(stack) > 0:
        print(stack.pop())
      else:
        print('error')
    elif command == 'back':
      if len(stack) > 0:
        print(stack[-1])
      else:
        print('error')
    elif command == 'size':
      print(len(stack))
    elif command == 'clear':
      stack.clear()
      print('ok')
    elif command == 'exit':
      print('bye')
      break

kirienko()
