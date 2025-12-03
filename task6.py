try:
    s=input()
    if s.endswith('?'):
        with open('questions.txt','w') as f:
            f.write(s)
except Exception as e:
    print(e)