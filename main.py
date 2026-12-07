import re
import sys

x = input("Enter ")

match = re.search(r'^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$',x)

if match:
        if len(match.group(1)) > 1 and match.group(1).startswith("0"):
              sys.exit("zero")
              
        if 0<= (int(match.group(1))) <= 255 and 0<= (int(match.group(2))) <= 255 and 0<= (int(match.group(3))) <= 255 and 0<= (int(match.group(4))) <= 255 :
                print("True")
        else: 
            print("False")
else: 
    print("False")
        