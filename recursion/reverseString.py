def revStr(s):
    if len(s) == 0:
        return s
    
    return revStr(s[1:]) + s[0]
print(revStr("rajeev"))