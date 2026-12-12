# Reverse-Engineering Password Checks (NCL Write-Up)

This write-up covers how I approached the Enumeration & Exploitation challenges in the National Cyber League (NCL). Several gave me a small program that checks a password, and the goal was to work out which input the program would accept.

**Category:** Enumeration & Exploitation · **Tools:** Python, an IDE

## Breaking down a Python password checker

Four of the challenges gave me Python source code. This is the structure of one of them:

```python
#!/usr/bin/python
import sys

def main():
  if len(sys.argv) != 2:
    print("Invalid args")
    return
  password = sys.argv[1]
  builder = 0
  for c in password:
    builder += ord(c)
  if builder == 1000 and len(password) == 10 and ord(password[1]) == 83:
    print("correct")
  else:
    print("incorrect")
```

The program looked more complicated than it was. My first step was to remove the parts that didn't matter. The command-line argument handling only delivered the input, so I rewrote `main` to take the password as a parameter. That let me test guesses directly in an IDE instead of from a terminal.

```python
def main(password):
  builder = 0
  for c in password:
    builder += ord(c)
  print(builder, len(password), ord(password[1]) == 83)  # show each condition
  if builder == 1000 and len(password) == 10 and ord(password[1]) == 83:
    print("correct")
  else:
    print("incorrect")
```

Next, I read the `if` statement as a list of constraints. The password had to meet three conditions at once:

1. It is exactly 10 characters long.
2. The second character has ASCII code 83.
3. The ASCII values of all characters add up to exactly 1000.

To check my guesses, I added a print statement that showed the current value of each condition. This turned the problem into quick guess-and-adjust: fix the length and the second character first, then raise or lower the other characters until the total hit the target. Each challenge took about 5–15 minutes this way, and it didn't need a full mathematical solution.

## Handling programs not written in Python

Not every challenge was in Python. For those, the work was understanding what the program did and then rebuilding that logic in Python, where I could test it easily. One challenge checked input against a stored list of bytes using a single-byte XOR key. Once I had found the key and the check values, I reversed the operation by XOR-ing each value with the key again:

```python
xor_key = 0x84
check = [...]  # byte values taken from the program
decoded = ''.join(chr(b ^ xor_key) for b in check)
```

XOR undoes itself, so this recovered the expected input directly.

## What I took away

- Remove code that doesn't affect the logic until only the constraints are left.
- Printing intermediate values is a quick, low-risk way to understand unfamiliar code.
- Translating logic into a language I know well is often faster than working in the original.

Source notes: [Enumeration & Exploitation guide](../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/Enumeration%20%26%20Exploitation.md)
