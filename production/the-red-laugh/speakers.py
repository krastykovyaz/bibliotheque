"""Who speaks each paragraph: (part, paragraph) -> speaker. Everything not listed is read by the part's default voice
(NARRATOR for fragments I-IX: the officer who comes home; BROTHER for X-XIX: his younger brother who writes the manuscript).
In XV and XIX the dead officer speaks to his brother again, in the NARRATOR voice. One speaker per paragraph (a paragraph is one row)."""
DEFAULT = {p: "NARRATOR" for p in "I II III IV V VI VII VIII IX".split()}
DEFAULT.update({p: "BROTHER" for p in "X XI XII XIII XIV XV XVI XVII XVIII XIX".split()})
S = {}
def put(part, speaker, *nums):
    for n in nums:
        S[(part, n)] = speaker
put("IV", "SOLDIER", 7, 10, 14, 16, 18, 20)
put("IV", "OFFICER", 23, 25, 26, 28, 30, 31, 33, 34, 35, 36, 37, 38, 40, 42, 43, 44, 46, 48, 50, 51, 52)
put("V", "DOCTOR", 2, 4, 6, 9, 12, 26, 37, 42, 52, 57, 61, 66, 81)
put("V", "SOLDIER", 14, 16, 17, 18, 19, 46, 47, 49, 51, 55, 64, 68)
put("V", "STUDENT", 21, 23, 25, 30, 32, 35, 43, 54, 70, 73, 74, 77)
put("VI", "DOCTOR", 6, 8, 10, 12, 16, 18, 21, 23, 26, 28, 30, 32, 34, 37, 39, 43, 46, 47, 49)
put("VIII", "WOMAN", 3, 13, 19, 20, 38, 40, 42, 45)
put("VIII", "BROTHER", 5, 9, 17, 25, 29, 32, 34, 47)
put("IX", "BROTHER", 2, 5, 7, 10, 12, 15, 19, 22)
put("XI", "SOLDIER", 4, 6)
put("XII", "SOLDIER", 4, 5)
put("XIII", "SOLDIER", 4)
put("XIV", "SOLDIER", 8, 10, 15)
put("XV", "WOMAN", 5)
put("XV", "NARRATOR", 11, 13, 15, 17, 19, 21, 23)
put("XVI", "WOMAN", 11, 13, 16, 20, 23, 25, 27)
put("XVIII", "OFFICER", 4, 5, 6, 7, 8)
put("XIX", "SOLDIER", 3, 5, 8, 10, 12)
put("XIX", "NARRATOR", 31, 34, 37, 40, 42, 48, 51)
put("XIX", "WOMAN", 39, 44, 46, 47)
def speaker(part, n):
    return S.get((part, n), DEFAULT[part])
