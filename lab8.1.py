n = int(input("Введіть кількість рядків (N): "))
spysok = []
for i in range(n):
    ryadok = input(f"Введіть рядок №{i+1}: ")
    spysok.append(ryadok)
max_len = len(max(spysok, key=len))
for i in range(n):
    spysok[i] = spysok[i].ljust(max_len, '*')
print("\nРезультат:")
for s in spysok:
    print(s)
    
    