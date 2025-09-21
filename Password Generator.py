import random
import string
def main():
    print("please input your want password length")
    while True:
        try:
            l = int(input("how long do you want your password be(minimum of 8 number)"))
            if l >= 8:
                break
            else:
                print("length must be at least 8")
        except ValueError:
            print("You should input a number")
    allchar = getchar()
    password="".join(random.sample(allchar,l))
    print(password)


def getchar():
        a = string.digits+string.ascii_lowercase+string.ascii_uppercase+string.punctuation
        return a

main()