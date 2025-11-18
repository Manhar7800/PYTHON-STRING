s1="Apple"
s2=" "

for c in s1.lower():
    if c in "aeiou":
        s2+="*"
    else:
        s2+=c
    print(s1)
    print(s2)