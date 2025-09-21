import random

def create_permutation(n):
    lst = []
    random_num = random.randint(0,n-1)
    while len(lst) != n:
        if random_num not in lst:
            lst.append(random_num)
        random_num = random.randint(0,n-1)

    return lst

print(create_permutation(6))
print(create_permutation(6))


def scramble_word(word):
    scrambled_word = ''
    indexes = create_permutation(len(word))
    for elmnt in indexes:
        scrambled_word += word[elmnt]

    return scrambled_word

print(scramble_word('pokemon'))
print(scramble_word('pokemon'))