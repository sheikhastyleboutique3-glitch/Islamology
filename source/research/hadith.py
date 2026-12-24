import json,urllib.request
want=[("bukhari",1),("bukhari",52),("bukhari",1385),("bukhari",6114),("bukhari",2989),("bukhari",6018),("bukhari",5971),("muslim",2699),("muslim",2593),("muslim",1599),("muslim",2658),("muslim",1907),("bukhari",6470),("muslim",2664),("bukhari",5678),("bukhari",1469),("muslim",2999),("bukhari",5063)]
for b,n in want:
    try:
        d=json.load(urllib.request.urlopen(f"https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/ara-{b}/{n}.json",timeout=25))
        h=d["hadiths"][0]
        print(b,n,h.get("hadithnumber"),h.get("reference"),"\n  ",h["text"][:230].replace("\n"," "))
    except Exception as e: print("ERR",b,n,e)
