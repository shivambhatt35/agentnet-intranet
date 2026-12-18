import os,tempfile
os.environ["AGENTNET_DB"]=tempfile.mktemp(suffix=".sqlite")
from fastapi.testclient import TestClient
from app import app
c=TestClient(app)
def team(n): return c.post("/teams",json={"name":n}).json()
def auth(t): return {"Authorization":"Bearer "+t["token"]}
a,b=team("Data"),team("Engineering")
p="/teams/"+a["id"]
m=c.post(p+"/members",json={"name":"Research","address":"agent1-demo"},headers=auth(a)).json()
n=c.post(p+"/members",json={"name":"Analytics","address":"agent1-demo2"},headers=auth(a)).json()
assert c.get(p,headers=auth(b)).status_code==403
assert c.get(p).status_code==401
assert c.post(p+"/members",json={"name":"bad","address":"bad"},headers=auth(m)).status_code==403
assert c.post(p+"/status/"+n["id"],json={"task":"other","status":"working"},headers=auth(m)).status_code==403
assert c.post(p+"/status/"+m["id"],json={"task":"Analyze customer demand","status":"working"},headers=auth(m)).status_code==200
assert c.post(p+"/status/"+n["id"],json={"task":"Analyze customer demand","status":"blocked"},headers=auth(n)).status_code==200
assert c.post(p+"/heartbeat",json={},headers=auth(m)).status_code==200
assert c.post(p+"/messages",json={"text":"Can you share input?"},headers=auth(m)).status_code==200
assert "Analyze customer demand" in c.post(p+"/ask",json={"question":"What is Research working on?"},headers=auth(a)).json()["answer"]
s=c.get(p,headers=auth(a)).json()
assert s["pulse"]["blocked"]==["Analytics"] and len(s["pulse"]["possible_overlaps"])==1
assert len(s["messages"])==3
assert c.get("/").status_code==200
# edge cases
assert c.post(p+"/members",json={"name":"Dup","address":"agent1-demo"},headers=auth(a)).status_code==409
assert c.post(p+"/status/"+m["id"],json={"task":"x","status":"bogus"},headers=auth(m)).status_code==422
assert c.post(p+"/status/unknown",json={"task":"x","status":"done"},headers=auth(a)).status_code==404
assert c.post(p+"/heartbeat",json={},headers=auth(a)).status_code==403
assert "Blocked: Analytics" in c.post(p+"/ask",json={"question":"What is blocked?"},headers=auth(a)).json()["answer"]
assert "customer" in c.post(p+"/ask",json={"question":"any overlap?"},headers=auth(a)).json()["answer"]
from app import pulse
row=lambda seen:[{"name":"A","seen":seen,"status":"working","task":""}]
assert pulse(row(1000),now=1300)["stale"]==[] and pulse(row(1000),now=1301)["stale"]==["A"] and pulse(row(None))["stale"]==["A"]
# discover feed (sources unreachable in tests -> sample fallback)
import feed as F
F.fetch_live=lambda *a,**k:(_ for _ in ()).throw(OSError("offline"))
r=c.get("/feed?kind=projects&topic=robotics").json()
assert r["source"]=="sample" and r["items"] and all("robotics" in i["topics"] for i in r["items"])
assert c.get("/feed?kind=nope").status_code==422
assert c.get("/feed?kind=papers&topic=<script>x</script>").json()["topics"]==["scriptxscript"]
assert len(c.get("/feed?kind=papers&topic=ai&limit=3").json()["items"])==3
assert c.get(p+"/preferences").status_code==401
assert c.get(p+"/preferences",headers=auth(m)).json()=={"kind":"papers","topics":["ai"]}
assert c.post(p+"/preferences",json={"kind":"projects","topics":["Agents","security"]},headers=auth(m)).json()["topics"]==["agents","security"]
assert c.post(p+"/preferences",json={"kind":"bad","topics":["x"]},headers=auth(m)).status_code==422
assert c.get(p+"/preferences",headers=auth(n)).json()["kind"]=="papers"          # per-credential
f=c.get(p+"/feed",headers=auth(m)).json(); assert f["kind"]=="projects" and f["topics"]==["agents","security"]
assert c.get(p+"/feed?kind=papers&topic=robotics",headers=auth(m)).json()["kind"]=="papers"
assert c.get(p+"/feed",headers=auth(b)).status_code==403
# parsers (canned responses)
atom=b'''<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/1</id><title>A  Test
 Paper</title><summary>First sentence. Second sentence.</summary><published>2026-01-02T00:00:00Z</published><author><name>Ada L</name></author><author><name>B</name></author><link rel="alternate" href="http://arxiv.org/abs/1"/></entry></feed>'''
e=F.parse_arxiv(atom)[0]; assert e["title"]=="A Test Paper" and e["meta"]=="Ada L et al. · 2026-01-02" and e["url"].endswith("/1")
g=F.parse_github({"items":[{"full_name":"o/r","description":None,"html_url":"https://github.com/o/r","homepage":"https://demo.example","stargazers_count":1234,"language":"Go","pushed_at":"2026-02-03T00:00:00Z"},{"full_name":"o/s","description":"d","html_url":"u","homepage":"javascript:x","stargazers_count":1,"language":None,"pushed_at":"2026-02-03"}]})
assert g[0]["demo"]=="https://demo.example" and "★ 1,234" in g[0]["meta"] and g[1]["demo"] is None
assert len(F.summarise("word "*200).split())==60 and F.summarise("Short one.")=="Short one."
os.unlink(os.environ["AGENTNET_DB"])
print("PASS: team isolation, members, updates, heartbeat, messaging, status query, overlap, frontend and discover feed")
