try:
    name=input()
    with open(name,'r') as f:
        t=f.read()
    print(len(t))
    print(len(t.split()))
except Exception as e:
    print(e)