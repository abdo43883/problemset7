import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    url = re.search(
        r'<iframe.*src="(https?://(www\.)?youtube\.com/embed/)(\S+)".*</iframe>', s, re.IGNORECASE)
    if url:
        return f'https://youtu.be/{url.group(3)}'

if __name__ == "__main__":
    main()
