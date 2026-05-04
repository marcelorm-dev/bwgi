from src.file_reader import last_lines
from pprint import pprint

for line in last_lines("my_file.txt"):
    print(line, end="")


lines = last_lines("my_file.txt")
pprint(next(lines))
pprint(next(lines))
pprint(next(lines))
