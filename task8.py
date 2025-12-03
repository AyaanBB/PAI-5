try:
    a=int(input())
    b=int(input())
    print(a/b)
except ZeroDivisionError:
    print('zero')
except ValueError:
    print('value')
except Exception as e:
    print(e)