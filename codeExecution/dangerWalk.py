# import collections, re, datetime
# for mod in [collections, re, datetime]:
#     hits = sorted(k for k in mod.__dict__.keys() if any(x in k for x in ['os','sys','subprocess','importlib','builtins']))
#     print(mod.__name__, hits[:50])
    
# mods = ['json', 'collections', 're', 'datetime', 'itertools', 'math']
# for name in mods:
#     print('===', name)
#     try:
#         m = __import__(name)
#         print('loaded', m)
#     except Exception as e:
#         print('ERR', e)
#         continue
#     candidates = []
#     for sub in sorted(['__main__','abc','_compiler','_parser','_constants','_casefix','tool']):
#         fq = name + '.' + sub
#         try:
#             sm = __import__(fq, fromlist=['*'])
#             keys = set(sm.__dict__.keys())
#             hits = sorted(k for k in keys if k in {'os','_os','sys','subprocess','importlib','builtins','__builtins__','posix','Path','pathlib','argparse'})
#             if hits:
#                 print(fq, hits)
#         except Exception:
#             pass
        
import re, datetime, math, itertools, types, json, collections
seen = set()
target_names = {'os','_os','sys','_sys','importlib','argparse','subprocess','builtins','__builtins__'}
mods = {'json': json, "collections": collections, 're': re, 'datetime': datetime, 'math': math, 'itertools': itertools}
def walk(obj, path, depth):
    if depth < 0:
        return
    oid = id(obj)
    if oid in seen:

        return
    seen.add(oid)
    if isinstance(obj, types.ModuleType):
        keys = [k for k in obj.__dict__.keys() if k in target_names]
        if keys:
            print(path, '=>', keys)
    # recurse through modules/classes only via public-ish attrs or single underscore attrs
    names = []
    if isinstance(obj, types.ModuleType):
        names = [k for k,v in obj.__dict__.items() if (not k.startswith('__')) and isinstance(v, (types.ModuleType, type))]
    elif isinstance(obj, type):
        names = [k for k,v in obj.__dict__.items() if (not k.startswith('__')) and isinstance(v, (types.ModuleType, type))]
    for k in names:
        try:
            v = getattr(obj, k)
        except Exception:
            continue
        walk(v, path + '.' + k, depth-1)
for name, mod in mods.items():
    print('===', name)
    seen.clear()
    walk(mod, name, 4)
    