import re

text = "Contact the Guntur office at 9848012345 before 5 pm."

found = re.search(r"[6-9]\d{9}", text)
print(found)
print(found.group())
print(found.start(), found.end())
print()

print(re.search(r"Nellore", text))
print(re.match(r"[6-9]\d{9}", text))
print(re.match(r"Contact", text).group())
