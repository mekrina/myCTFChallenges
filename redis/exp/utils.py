import os
import re
import sys
from time import sleep

CLRF = "\r\n"

def din(sock, cnt, silent=False):
    """从socket接收数据"""
    msg = sock.recv(cnt)
    if b'ERR' in msg:
        header_color_code = "\033[1;31;40m"  # 红色
    else:
        header_color_code = "\033[1;34;40m"  # 蓝色
        
    if not silent:
        if len(msg) < 300:
            print("{}[->]\033[0m {}".format(header_color_code, msg))
        else:
            print("{}[->]\033[0m {}......{}".format(header_color_code, msg[:80], msg[-80:]))
    
    if sys.version_info < (3, 0):
        res = re.sub(r'[^\x00-\x7f]', r'', msg)
    else:
        res = re.sub(b'[^\x00-\x7f]', b'', msg)
    return res.decode()

def dout(sock, msg, silent=False):
    """向socket发送数据"""
    if type(msg) != bytes:
        msg = msg.encode()
    sock.send(msg)
    if not silent:
        if sys.version_info < (3, 0):
            msg = repr(msg)
        if len(msg) < 300:
            print("\033[1;32;40m[<-]\033[0m {}".format(msg))
        else:
            print("\033[1;32;40m[<-]\033[0m {}......{}".format(msg[:80], msg[-80:]))