try:
    n=input()
    c=input()
    a=input()
    s=input()
    with open('emp.txt','w') as f:
        f.write(n+","+c+","+a+","+s)
    k=input()
    with open('emp.txt','a') as f:
        f.write(","+k)
    with open('emp.txt','r') as f:
        print(f.read())
except Exception as e:
    print(e)