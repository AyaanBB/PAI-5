try:
    a=input().split()
    b=input().split()
    if len(a)!=len(b):
        raise Exception()
    d={}
    for i in range(len(a)):
        d[a[i]]=b[i]
    with open('dict.txt','w') as f:
        f.write(str(d))
except Exception as e:
    print(e)