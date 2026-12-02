import urllib.request,json,xml.etree.ElementTree as ET
CH="UC6SQKNGnFj98qRHCLRwKV_Q"
r=urllib.request.Request(f"https://www.youtube.com/feeds/videos.xml?channel_id={CH}",headers={"User-Agent":"Mozilla/5.0"})
root=ET.fromstring(urllib.request.urlopen(r,timeout=30).read())
ns={"a":"http://www.w3.org/2005/Atom","y":"http://www.youtube.com/xml/schemas/2015"}
out=[]
for e in root.findall("a:entry",ns)[:6]:
    v=e.find("y:videoId",ns).text
    out.append({"platform":"يوتيوب","text":e.find("a:title",ns).text,"image":f"https://i.ytimg.com/vi/{v}/mqdefault.jpg","url":f"https://www.youtube.com/watch?v={v}","date":e.find("a:published",ns).text[:10]})
if out: json.dump(out,open("yt.json","w"),ensure_ascii=False,indent=1)
