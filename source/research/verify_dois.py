import json,urllib.request,urllib.parse,sys
dois="""10.1016/S0140-1750(81)80036-X
10.1038/nature09486
10.1073/pnas.172399499
10.1097/00004647-200110000-00001
10.1007/BF01797193
10.1126/science.1099745
10.1016/j.neuron.2011.03.018
10.1186/1471-2202-5-42
10.1037/bul0000021
10.1038/s41586-025-08888-1
10.1113/jphysiol.1952.sp004764
10.1111/1467-9213.00309
10.1073/pnas.1320040111
10.1371/journal.pone.0015591
10.1126/science.1241224
10.1016/S0022-5371(74)80011-3
10.1038/35021052
10.3389/fnhum.2018.00353
10.1002/ejsp.674
10.1016/j.explore.2019.04.001
10.1068/p281059
10.1037/h0043158
10.1017/S0140525X01003922
10.1371/journal.pmed.0020124
10.1089/acm.2004.10.307
10.1016/S0304-3940(02)01406-9
10.1103/RevModPhys.76.1267
10.1002/j.1538-7305.1948.tb01338.x
10.1073/pnas.1301228110
10.1038/nn.2726
10.1136/bmj.323.7327.1446
10.5402/2012/278730
10.1126/science.1241224""".split()
out={}
for d in dict.fromkeys(dois):
    try:
        r=urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/"+urllib.parse.quote(d,safe='()/'),headers={"User-Agent":"book-verify (mailto:none@example.com)"}),timeout=20)
        m=json.load(r)["message"]
        au=[(a.get("family","")+", "+a.get("given","")) for a in m.get("author",[])][:4]
        out[d]=dict(title=m["title"][0] if m.get("title") else "",au=au,j=(m.get("container-title") or [""])[0],y=(m.get("issued",{}).get("date-parts") or [[None]])[0][0],vol=m.get("volume"),iss=m.get("issue"),pg=m.get("page"))
        print("OK ",d,"|",out[d]["y"],out[d]["j"][:40],"|",out[d]["title"][:80],"|",out[d]["au"][:2])
    except Exception as e:
        print("ERR",d,e)
json.dump(out,open("research/crossref.json","w"),ensure_ascii=False,indent=1)
