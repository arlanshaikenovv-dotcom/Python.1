# Version 1: values are automatically limited to range 1..5
import random
import string

BLetters = string.ascii_letters.upper()
SLetters = string.ascii_letters.lower()
Numbers = '1', '2', '3', '4', '5', '6', '7', '8', '9', '0'
SC = '!', '@', '#', '$', '%', '^', '&', '*', '(', ')'

def random_Letter():
        Us_Prfncs = int(input("How many uppercase letters from 1 to 5: "))
        if Us_Prfncs <= 5 and Us_Prfncs > 0:
            return Us_Prfncs
        if Us_Prfncs > 5:
            Us_Prfncs = 5
            return Us_Prfncs
        if Us_Prfncs <= 0:
            Us_Prfncs = 1
            return Us_Prfncs

def random_letter():
    Us_Prfncs_1 = int(input("How many lowercase letters from 1 to 5: "))
    if Us_Prfncs_1 <= 5 and Us_Prfncs_1 > 0:
        return Us_Prfncs_1
    if Us_Prfncs_1 > 5:
        Us_Prfncs_1 = 5
        return Us_Prfncs_1
    if Us_Prfncs_1 <= 0:
        Us_Prfncs_1 = 1
        return Us_Prfncs_1

def random_Number():
    Us_Prfncs_2 = int(input("How many numbers from 1 to 5: "))
    if Us_Prfncs_2 <= 5 and Us_Prfncs_2 > 0:
        return Us_Prfncs_2
    if Us_Prfncs_2 > 5:
        Us_Prfncs_2 = 5
        return Us_Prfncs_2
    if Us_Prfncs_2 <= 0:
        Us_Prfncs_2 = 1
        return Us_Prfncs_2

def random_SC():
    Us_Prfncs_3 = int(input("How many special characters from 1 to 5: "))
    if Us_Prfncs_3 <= 5 and Us_Prfncs_3 > 0:
        return Us_Prfncs_3
    if Us_Prfncs_3 > 5:
        Us_Prfncs_3 = 5
        return Us_Prfncs_3
    if Us_Prfncs_3 <= 0:
        Us_Prfncs_3 = 1
        return Us_Prfncs_3

Us_Prfncs = random_Letter()
Us_Prfncs_1 = random_letter()
Us_Prfncs_2 = random_Number()
Us_Prfncs_3 = random_SC()

Generated_Password = ''.join(random.choice(BLetters) for _ in range(Us_Prfncs)) + ''.join(random.choice(SLetters) for _ in range(Us_Prfncs_1)) + ''.join(random.choice(Numbers) for _ in range(Us_Prfncs_2)) +''.join(random.choice(SC) for _ in range(Us_Prfncs_3))
GP = ''.join(random.sample(Generated_Password, k = (Us_Prfncs + Us_Prfncs_1 + Us_Prfncs_2 + Us_Prfncs_3)))
print(f"Your randomly generated password:" ,GP)