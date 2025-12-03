def fix():
    try:
        with open('replacement_needed.txt','r') as f:
            t=f.read()
        o=input()
        n=input()
        t=t.replace(o,n)
        with open('replacement_needed.txt','w') as f:
            f.write(t)
    except Exception as e:
        print(e)
fix()