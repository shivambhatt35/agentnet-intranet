"""Run one Fetch.ai agent per process with its own member credential.
AGENTNET_MEMBER_TOKEN, AGENTNET_TEAM, AGENTNET_MEMBER_ID and AGENT_SEED are required.
AGENTNET_TASK_FILE can point to a JSON status file: {"task":"...", "status":"working"}.
"""
import os, json, asyncio, urllib.request, urllib.parse
from datetime import datetime, timezone
from uuid import uuid4
from pathlib import Path
from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import ChatMessage, ChatAcknowledgement, TextContent, EndSessionContent, chat_protocol_spec

base=os.getenv("AGENTNET_URL","http://127.0.0.1:8000").rstrip("/")
team=os.environ["AGENTNET_TEAM"]
member=os.environ["AGENTNET_MEMBER_ID"]
token=os.environ["AGENTNET_MEMBER_TOKEN"]
role=os.getenv("AGENT_ROLE","team-pulse")
port=int(os.getenv("AGENT_PORT","8001"))
endpoint=os.getenv("AGENT_ENDPOINT")
kwargs={"name":role,"seed":os.environ["AGENT_SEED"],"port":port}
if endpoint: kwargs["endpoint"]=[endpoint]
agent=Agent(**kwargs)
proto=Protocol(spec=chat_protocol_spec)
# Talk to the AgentNet app directly; don't route local traffic through any HTTP proxy.
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}) if urllib.parse.urlparse(base).hostname in ("127.0.0.1","localhost") else urllib.request.ProxyHandler())
def request(path="",data=None):
    req=urllib.request.Request(f"{base}/teams/{team}{path}",data=None if data is None else json.dumps(data).encode(),headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"},method="GET" if data is None else "POST")
    with opener.open(req,timeout=8) as response: return json.load(response)
async def api(path="",data=None): return await asyncio.to_thread(request,path,data)
def wrap(text):
    return ChatMessage(timestamp=datetime.now(timezone.utc),msg_id=uuid4(),content=[TextContent(type="text",text=text),EndSessionContent(type="end-session")])
def describe(p):
    parts=[]
    if p["blocked"]: parts.append("Blocked: "+", ".join(p["blocked"]))
    if p["stale"]: parts.append("No recent heartbeat: "+", ".join(p["stale"]))
    for o in p["possible_overlaps"]: parts.append("Possible overlap: "+" & ".join(o["members"])+" ("+", ".join(o["shared_terms"])+")")
    return "Team Pulse — "+" | ".join(parts)
async def discover(args):
    """`discover [papers|projects] [topic ...]`: remember the choice, then return the top 3 cards."""
    kind=next((("papers" if a.startswith("paper") else "projects") for a in args if a.startswith(("paper","project"))),None)
    topics=[a for a in args if not a.startswith(("paper","project"))]
    if kind or topics:
        cur=await api("/preferences")
        await api("/preferences",{"kind":kind or cur["kind"],"topics":topics or cur["topics"]})
    feed=await api("/feed?limit=3")
    head=f'{feed["kind"].title()} on {", ".join(feed["topics"])}'+(" (sample content)" if feed["source"]=="sample" else "")
    return head+"\n"+"\n".join(f'{n}. {i["title"]}: {i["summary"]}\n   {i["url"]}' for n,i in enumerate(feed["items"],1))
last=None
@agent.on_interval(period=30.0)
async def poll(ctx:Context):
    global last
    try:
        await api("/heartbeat",{})
        path=os.getenv("AGENTNET_TASK_FILE")
        if path and Path(path).exists():
            await api("/status/"+member,json.loads(Path(path).read_text()))
        if role=="team-pulse":
            p=(await api())["pulse"]
            signature=json.dumps(p,sort_keys=True)
            if last!=signature and any(p.values()):
                await api("/messages",{"text":describe(p)})
            last=signature
    except Exception as e: ctx.logger.warning("Team poll did not complete: "+type(e).__name__)
@proto.on_message(ChatMessage)
async def on_chat(ctx:Context,sender:str,msg:ChatMessage):
    await ctx.send(sender,ChatAcknowledgement(timestamp=datetime.now(timezone.utc),acknowledged_msg_id=msg.msg_id))
    if any(isinstance(c,EndSessionContent) for c in msg.content): return
    try:
        state=await api()
        # Only registered teammates may receive private work information.
        if sender not in {m["address"] for m in state["members"]}:
            await ctx.send(sender,wrap("AgentNet: private team. Ask a team owner for access.")); return
        text=" ".join(c.text for c in msg.content if isinstance(c,TextContent))
        if not text: return
        if text.lower().startswith("message:"):
            await api("/messages",{"text":f"From {sender}: {text[8:].strip()}"})
            answer="Message posted to the authorized team."
        elif text.strip().lower().startswith("discover"): answer=await discover(text.strip().lower()[8:].split())
        else: answer=(await api("/ask",{"question":text}))["answer"]
        await ctx.send(sender,wrap(answer))
    except Exception: await ctx.send(sender,wrap("Team data temporarily unavailable."))
@proto.on_message(ChatAcknowledgement)
async def ack(ctx:Context,sender:str,msg:ChatAcknowledgement): pass
agent.include(proto,publish_manifest=True)
if __name__=="__main__":
    print("Agent address:",agent.address,flush=True)
    agent.run()
