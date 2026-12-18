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
os.unlink(os.environ["AGENTNET_DB"])
print("PASS: team isolation, members, updates, heartbeat, messaging, status query, overlap and frontend")
