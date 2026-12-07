import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.search(r'(\d*):?(\d*)?\s(AM|PM)\sto\s(\d*):?(\d*)?\s(AM|PM)',s)
    if match:
        if match.group(2):
            print("group2 pass")
            check_minutes(match.group(2))
        if match.group(5):
            print("group5 pass")
            check_minutes(match.group(5))
    else:
        return f"not match"



def check_minutes(s):
     if int(s) > 59:
        print (f"Wrong minutes")

def check_hours(h,s):
     if s == "PM":
         print(int(h)+12)




if __name__ == "__main__":
    main()