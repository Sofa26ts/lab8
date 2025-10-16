import random
import string
N = int(input("Введіть число N: "))
lines = []

for i in range(N):
    line = ''.join(random.choice(string.ascii_lowercase) for j in range(N))
    lines.append(line)
print("\nВже згенеровані рядки:")
for line in lines:
    print(line)
max_o_count = -1
line_with_most_o = ""
for line in lines:
    count_o = line.count('o')
    if count_o > max_o_count:
        max_o_count = count_o
        line_with_most_o = line
print("\nРядок, який має найбільшу кількість 'o':")
print(line_with_most_o)

