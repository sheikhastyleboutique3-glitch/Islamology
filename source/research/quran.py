import json,urllib.request,time
refs="17:85 50:16 13:28 51:21 91:7 91:8 91:9 91:10 15:29 32:9 23:12 23:13 23:14 3:190 3:191 17:36 16:78 30:30 2:152 48:4 29:45 2:45 94:5 94:6 65:3 3:159 41:34 25:63 3:134 2:83 31:19 20:44 41:53 17:70 95:4 2:286 59:2 88:17 88:18 2:164 7:172 91:7 39:42 6:60 12:53 75:2 89:27 89:28 8:2 33:41 33:42 2:153 20:114 96:1 96:3 96:4 96:5 16:125 49:6 2:42 9:119 2:195 7:31 17:44 2:115".split()
out={}
for r in dict.fromkeys(refs):
    for a in range(3):
        try:
            d=json.load(urllib.request.urlopen(f"https://api.alquran.cloud/v1/ayah/{r}/quran-uthmani",timeout=20))["data"]
            out[r]=dict(text=d["text"],surah=d["surah"]["name"],sn=d["surah"]["number"],n=d["numberInSurah"]);break
        except Exception as e: time.sleep(2)
    else: print("ERR",r)
json.dump(out,open("quran.json","w"),ensure_ascii=False,indent=1)
for k in ["17:85","50:16","13:28","51:21","91:7","91:10","2:152"]: print(k,out[k])
