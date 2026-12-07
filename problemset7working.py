import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.search(r'(\d*):?(\d*)?\s(AM|PM)\sto\s(\d*):?(\d*)?\s(AM|PM)',s)
    if match:
        if int(match.group(1)) > 12 or int(match.group(4)) > 12 :
            raise ValueError
        if match.group(2):
            check_minutes(match.group(2))
        if match.group(5):
            check_minutes(match.group(5))

        return f"{check_hours(match.group(1),match.group(3)):02}:{match.group(2):02} to {check_hours(match.group(4),match.group(6)):02}:{match.group(5):02}"
    else:
        raise ValueError



def check_minutes(s):
     if int(s) > 59:
        raise ValueError

def check_hours(h,s):
     if s == "PM":
         return (int(h)+12)
     else:
         return (int(h))
    




if __name__ == "__main__":
    main()