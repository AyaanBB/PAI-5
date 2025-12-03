try:
    fn=input()
    s=input()
    r=input()
    with open(fn,'r') as f:
        t=f.read()
    t=t.replace(s,r)
    with open(fn,'w') as f:
        f.write(t)
except Exception as e:
    print(e)