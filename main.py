import sys
data = sys.stdin.read().split()
sys.stdout.write(str(sum(n * n for n in map(int, data) if n % 2 == 0)))