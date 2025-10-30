import random
letter = ('A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
          'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
          'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
          'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z')
numbers = ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9')
symbols = ('!', '#', '$', '%', '&', '*', ',', '-', '.', '/', ':', ';', '@')
password_list = []
len_letter = int(input("enter the number of letter"))
len_number = int(input("enter the number of numbers"))
len_symbol = int(input("enter the number of sym"))
for i in range(1, len_letter+1):
    char = random.choice(letter)
    password_list += char
for i in range(1, len_number+1):
    char = random.choice(numbers)
    password_list += char
for i in range(1, len_symbol+1):
    char = random.choice(symbols)
    password_list += char
    random.shuffle(password_list)
password = ''
for i in password_list:
    password += i


print(f"{password}")












