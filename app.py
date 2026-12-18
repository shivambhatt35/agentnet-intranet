"""AgentNet: private, token-scoped team intranet. Run: uvicorn app:app."""
import os, sqlite3, secrets, hashlib, re, time
from contextlib import closing
from pathlib import Path
from fastapi import FastAPI, HTTPException, Header
from fastapi.responses import FileResponse, PlainTextResponse
from pydantic import BaseModel, Field
import feed as discover

DB=os.getenv("AGENTNET_DB","agentnet.sqlite")
app=FastAPI(title="AgentNet")
def digest(t): return hashlib.sha256(t.encode()).hexdigest()
def db():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row
    c.execute("PRAGMA foreign_keys=ON")
    c.executescript("""CREATE TABLE IF NOT EXISTS teams(id TEXT PRIMARY KEY,name TEXT NOT NULL,token TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS members(id TEXT PRIMARY KEY,team TEXT NOT NULL REFERENCES teams(id),name TEXT NOT NULL,address TEXT NOT NULL,token TEXT NOT NULL,task TEXT NOT NULL DEFAULT '',status TEXT NOT NULL DEFAULT 'waiting',updated REAL,seen REAL,UNIQUE(team,address));
    CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY,team TEXT NOT NULL,sender TEXT NOT NULL,text TEXT NOT NULL,created REAL NOT NULL);
    CREATE TABLE IF NOT EXISTS prefs(key TEXT PRIMARY KEY,team TEXT NOT NULL,kind TEXT NOT NULL,topics TEXT NOT NULL);""")
    return c
def authorize(c,team,token,owner=False):
    if not token.startswith("Bearer "): raise HTTPException(401,"Team credential required")
    h=digest(token[7:])
    t=c.execute("SELECT * FROM teams WHERE id=?",(team,)).fetchone()
    if t and secrets.compare_digest(t["token"],h): return None
    m=c.execute("SELECT * FROM members WHERE team=? AND token=?",(team,h)).fetchone()
    if not owner and m: return m
    raise HTTPException(403,"Not authorized for this team")
def members(c,t):
    return [dict(r) for r in c.execute("SELECT id,name,address,task,status,updated,seen FROM members WHERE team=? ORDER BY name",(t,))]
def pulse(rows,now=None,stale_seconds=300):
    now=time.time() if now is None else now
    stale=[m["name"] for m in rows if not m["seen"] or now-m["seen"]>stale_seconds]
    blocked=[m["name"] for m in rows if m["status"]=="blocked"]
    overlaps=[]
    stop={"the","and","with","for","from","this","that","working","building","task"}
    def words(s): return set(re.findall(r"[a-z0-9]{3,}",s.lower()))-stop
    for i,a in enumerate(rows):
        for b in rows[i+1:]:
            common=words(a["task"]) & words(b["task"])
            if len(common)>=2: overlaps.append({"members":[a["name"],b["name"]],"shared_terms":sorted(common)})
    return {"stale":stale,"blocked":blocked,"possible_overlaps":overlaps}
class Create(BaseModel): name:str=Field(min_length=1,max_length=80)
class Member(BaseModel):
    name:str=Field(min_length=1,max_length=80)
    address:str=Field(min_length=1,max_length=100)
class Update(BaseModel):
    task:str=Field(max_length=1000)
    status:str=Field(pattern="^(waiting|working|blocked|done)$")
class Message(BaseModel): text:str=Field(min_length=1,max_length=2000)
class Query(BaseModel): question:str=Field(min_length=1,max_length=400)
@app.get("/")
def home(): return FileResponse(Path(__file__).with_name("index.html"))
@app.post("/teams")
def create(data:Create):
    t=secrets.token_hex(6); token=secrets.token_urlsafe(32)
    with closing(db()) as c, c: c.execute("INSERT INTO teams VALUES(?,?,?)",(t,data.name,digest(token)))
    return {"id":t,"name":data.name,"token":token}
@app.post("/teams/{t}/members")
def add(t:str,data:Member,authorization:str=Header(default="")):
    token=secrets.token_urlsafe(32); mid=secrets.token_hex(6)
    with closing(db()) as c,c:
        authorize(c,t,authorization,True)
        try: c.execute("INSERT INTO members(id,team,name,address,token) VALUES(?,?,?,?,?)",(mid,t,data.name,data.address,digest(token)))
        except sqlite3.IntegrityError: raise HTTPException(409,"Address already belongs to this team")
    return {"id":mid,"name":data.name,"address":data.address,"token":token}
@app.get("/teams/{t}")
def state(t:str,authorization:str=Header(default="")):
    with closing(db()) as c:
        authorize(c,t,authorization); rows=members(c,t)
        return {"name":c.execute("SELECT name FROM teams WHERE id=?",(t,)).fetchone()[0],"members":rows,"messages":[dict(r) for r in c.execute("SELECT sender,text,created FROM messages WHERE team=? ORDER BY id DESC LIMIT 50",(t,))][::-1],"pulse":pulse(rows)}
@app.post("/teams/{t}/status/{mid}")
def update(t:str,mid:str,data:Update,authorization:str=Header(default="")):
    with closing(db()) as c,c:
        m=authorize(c,t,authorization)
        if m and m["id"]!=mid: raise HTTPException(403,"Members may only update their own status")
        old=c.execute("SELECT * FROM members WHERE id=? AND team=?",(mid,t)).fetchone()
        if not old: raise HTTPException(404,"Member not found")
        changed=old["task"]!=data.task or old["status"]!=data.status
        now=time.time()
        c.execute("UPDATE members SET task=?,status=?,updated=?,seen=? WHERE id=?",(data.task,data.status,now if changed else old["updated"],now if m else old["seen"],mid))
        if changed: c.execute("INSERT INTO messages(team,sender,text,created) VALUES(?,?,?,?)",(t,old["name"],f"{data.status}: {data.task}",now))
    return {"ok":True,"changed":changed}
@app.post("/teams/{t}/heartbeat")
def heartbeat(t:str,authorization:str=Header(default="")):
    with closing(db()) as c,c:
        m=authorize(c,t,authorization)
        if not m: raise HTTPException(403,"Member credential required")
        c.execute("UPDATE members SET seen=? WHERE id=?",(time.time(),m["id"]))
    return {"ok":True}
@app.post("/teams/{t}/messages")
def message(t:str,data:Message,authorization:str=Header(default="")):
    with closing(db()) as c,c:
        m=authorize(c,t,authorization)
        c.execute("INSERT INTO messages(team,sender,text,created) VALUES(?,?,?,?)",(t,m["name"] if m else "Manager",data.text,time.time()))
    return {"ok":True}
@app.post("/teams/{t}/ask")
def ask(t:str,data:Query,authorization:str=Header(default="")):
    with closing(db()) as c:
        authorize(c,t,authorization); rows=members(c,t)
    q=data.question.lower(); p=pulse(rows)
    selected=[r for r in rows if r["name"].lower() in q or r["address"].lower() in q]
    if not selected: selected=rows
    lines=[f'{r["name"]}: {r["status"]} — {r["task"] or "No update yet"}' for r in selected]
    if not lines: lines=["No team members have joined yet."]
    if "block" in q: lines=["Blocked: "+(", ".join(p["blocked"]) or "none reported")]
    if "overlap" in q or "duplicate" in q: lines=["Possible overlap: "+", ".join(x["members"])+" ("+", ".join(x["shared_terms"])+")" for x in p["possible_overlaps"]] or ["No keyword overlap found."]
    if "stale" in q or "offline" in q: lines=["Missing/stale heartbeat: "+(", ".join(p["stale"]) or "none")]
    return {"answer":"\n".join(lines),"members":selected,"pulse":p,"note":"Based only on this team's reported data; no inferred live work."}

# ---- Discover: short summaries of recent papers / projects ----
class Prefs(BaseModel):
    kind:str=Field(pattern="^(papers|projects)$")
    topics:list[str]=Field(min_length=1,max_length=5)
def saved_prefs(c,token):
    r=c.execute("SELECT kind,topics FROM prefs WHERE key=?",(digest(token[7:]),)).fetchone()
    return {"kind":r["kind"],"topics":r["topics"].split(",")} if r else {"kind":"papers","topics":["ai"]}
def check_kind(kind):
    if kind not in discover.KINDS: raise HTTPException(422,"kind must be papers or projects")
@app.get("/feed",response_model=discover.FeedResponse)
def feed(kind:str="papers",topic:str="ai",limit:int=8,format:str="json"):
    """Public, read-only. topic may be comma-separated, e.g. ai,robotics. format: json (default), jsonl or csv."""
    check_kind(kind)
    if format not in ("json","jsonl","csv"): raise HTTPException(422,"format must be json, jsonl or csv")
    f=discover.get_feed(kind,discover.clean_topics(topic),max(1,min(limit,20)))
    if format=="csv": return PlainTextResponse(discover.to_csv(f),media_type="text/csv; charset=utf-8",headers={"Content-Disposition":"attachment; filename=discover.csv"})
    if format=="jsonl": return PlainTextResponse(discover.to_jsonl(f),media_type="application/x-ndjson; charset=utf-8")
    return f
@app.get("/feed/schema")
def feed_schema():
    """JSON Schema for the feed response (what every item looks like)."""
    return discover.FeedResponse.model_json_schema()
@app.get("/teams/{t}/preferences")
def get_prefs(t:str,authorization:str=Header(default="")):
    with closing(db()) as c:
        authorize(c,t,authorization); return saved_prefs(c,authorization)
@app.post("/teams/{t}/preferences")
def set_prefs(t:str,data:Prefs,authorization:str=Header(default="")):
    topics=discover.clean_topics(data.topics)
    with closing(db()) as c,c:
        authorize(c,t,authorization)
        c.execute("INSERT OR REPLACE INTO prefs VALUES(?,?,?,?)",(digest(authorization[7:]),t,data.kind,",".join(topics)))
    return {"kind":data.kind,"topics":topics}
@app.get("/teams/{t}/feed",response_model=discover.FeedResponse)
def team_feed(t:str,kind:str="",topic:str="",limit:int=8,authorization:str=Header(default="")):
    """Same as /feed, but defaults to this credential's saved choices."""
    with closing(db()) as c:
        authorize(c,t,authorization); p=saved_prefs(c,authorization)
    kind=kind or p["kind"]; check_kind(kind)
    topics=discover.clean_topics(topic) if topic else p["topics"]
    return discover.get_feed(kind,topics,max(1,min(limit,20)))
