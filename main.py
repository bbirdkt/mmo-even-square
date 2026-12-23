import sys
data = sys.stdin.read().split()
total = 0
for tok in data:
    n = int(tok)
    if n % 2 == 0:
        total += n * n
sys.stdout.write(str(total))