alpha = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
         'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def encrypt(plain_word, shift_key):
    cyper_word = " "
    for i in plain_word:
        position = alpha.index(i)
        new_position = (position + shift_key) % 26
        cyper_word += alpha[new_position]

    print(f"cyper word is: {cyper_word}")


def decrypt(words, key):
    re_word = ""
    for i in words:
        position = alpha.index(i)
        new_position = (position - key) % 26
        re_word += alpha[new_position]

    print(f"decrypt word is: {re_word}")


end = False
while not end:
    to_do = input("type encrypt or decrypt for action").lower()
    word = input("enter the word: ")
    shift = int(input("enter the number to shift"))

    if to_do == "encrypt":
        encrypt(plain_word=word, shift_key=shift)
    elif to_do == "decrypt":
        decrypt(word, shift)
    play = input("want to play again: 'yes' to continue and 'no' to stop")
    if play == "no":
        end = True

