e = int(input())
def facrotial(n: int):
    fact = 1
    n = int(input())
    for i in range(1,n + 1):
        fact *= i
    print(fact)


w = str(input('Введите слово '))
def s (word: str):
    letters = ['а', 'е', 'ё', 'и', 'о', 'у', 'ы', 'э', 'ю', 'я','a', 'e', 'i', 'o', 'u']
    n = 0
    for i in range(len(word)):
        if word[i] in letters:
            n += 1
    print(n)




s(w)