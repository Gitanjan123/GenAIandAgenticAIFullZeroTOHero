s="python is easy and python is powerful"

words=s.split()

mp={}

for word in words:
    if word in mp:
        mp[word]+=1
    else:
        mp[word]=1
print(mp)
