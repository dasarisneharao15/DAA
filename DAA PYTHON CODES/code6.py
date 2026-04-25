# write a Python program to implement Horspool’s Algorithm for string matching. 
def horspool(text,pattern):
    m = len(pattern)
    n = len(text)

    shift = {c: m for c in set(text)}
    for i in range(m-1):
        shift[pattern[i]] = m-i-1
    
    i = m-1

    while i<n:
        k = 0
        while k<m and pattern[m-1-k] == text[i-k]:
            k +=1

        if k == m:
            return i-m+1
        else:
            i+= shift.get(text[i], m)

    return -1

text = "THIS IS A TEST TEXT"
pattern = "TEST"

