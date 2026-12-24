import time,json,urllib.request,urllib.parse
dois="""10.2307/2183914
10.2307/1414531
10.1097/00000542-194701000-00001
10.1016/j.bbr.2013.12.001
10.3389/neuro.09.031.2009
10.1002/cne.21974
10.1073/pnas.070039597
10.1098/rstb.2014.0167
10.1176/ajp.134.12.1335
10.1016/j.conb.2008.06.002
10.1017/S0140525X12000477
10.1038/nrn2787
10.1146/annurev.neuro.27.070203.144157
10.1016/j.tins.2017.02.004
10.1038/nrn3241
10.1016/S0165-0173(98)00056-3
10.1016/j.tics.2013.02.007
10.1016/j.jacc.2017.12.006
10.1016/j.tics.2011.12.007
10.1371/journal.pone.0024893
10.3389/fpsyg.2013.00334
10.3389/fpsyg.2014.00756
10.1016/j.tics.2005.08.011
10.1147/rd.53.0183
10.1103/PhysRevE.61.4194
10.1126/science.177.4047.393
10.1073/pnas.1015950108
10.1093/sleep/26.2.117
10.1177/1745691616652873
10.1037/0003-066X.54.7.493
10.1145/1357054.1357072
10.1207/S15327965PLI1104_01
10.1017/S0048577201393198
10.1111/j.1467-9280.2007.01916.x
10.1136/bjsports-2020-102955
10.5665/sleep.4716
10.1037/h0024648
10.1177/1534582304267187
10.1126/science.1093535
10.1146/annurev.psych.55.090902.142015
10.1111/1467-8721.ep10770953
10.1111/1467-9280.00221
10.1002/14651858.CD003974.pub3
10.1126/science.185.4157.1124
10.1016/j.tics.2015.08.003
10.1037/0022-3514.83.5.1198
10.1037/a0035173
10.1038/nrn3916
10.1001/jamainternmed.2013.13018
10.1007/s10484-014-9265-6
10.1126/science.aac4716
10.1126/science.aap9559
10.1037/1089-2680.2.2.175
10.1145/3442188.3445922
10.1038/s41586-021-03506-2
10.1056/NEJMoa2027540
10.1126/science.1130197
10.1126/scitranslmed.3006294
10.4236/health.2018.109088
10.1016/S0166-2236(00)01779-2
10.1002/ejsp.674
10.1089/107555304323062293
10.1016/s0304-3940(02)01248-x
10.4006/1.3029159""".split()
try: out=json.load(open("crossref2.json"))
except: out={}
for d in dois:
    if d in out: continue
    for a in range(4):
        try:
            m=json.load(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/"+urllib.parse.quote(d,safe='()/'),headers={"User-Agent":"book-verify/1.0 (mailto:verify@example.com)"}),timeout=25))["message"]
            out[d]=dict(title=(m.get("title") or [""])[0],au=[(x.get("family","")+", "+x.get("given","")) for x in m.get("author",[])][:6],j=(m.get("container-title") or [""])[0],y=(m.get("issued",{}).get("date-parts") or [[None]])[0][0],vol=m.get("volume"),iss=m.get("issue"),pg=m.get("page"));break
        except Exception as e:
            time.sleep(5); 
    else: out[d]=None
    json.dump(out,open("crossref2.json","w"),ensure_ascii=False,indent=1)
    time.sleep(2)
print("DONE")
