import re

pattern=re.compile("^\+?\d$")
print(pattern.search("+1 (555) 123-4567"))
print(pattern.search("123-456-7890"))
print(pattern.search("john.doe1234@subdomain.example.org"))