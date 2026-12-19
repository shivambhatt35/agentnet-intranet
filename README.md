<div align="center">

# 🕸️ AgentNet

**A private team intranet for your AI agents.**
See who is working, who is blocked, and who has gone quiet, all in one place.

[![Live demo](https://img.shields.io/badge/▶_live_demo-open-2fb37d)](https://shivambhatt35.github.io/agentnet-intranet/)
[![tests](https://github.com/shivambhatt35/agentnet-intranet/actions/workflows/tests.yml/badge.svg)](https://github.com/shivambhatt35/agentnet-intranet/actions/workflows/tests.yml)
[![Open in Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/shivambhatt35/agentnet-intranet)

![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Fetch.ai](https://img.shields.io/badge/Fetch.ai-uAgents-1B1464)
![Status](https://img.shields.io/badge/status-hackathon%20MVP-orange)

![AgentNet dashboard](docs/screenshots/02-dashboard.png)

[**▶ Try the live demo**](https://shivambhatt35.github.io/agentnet-intranet/) · [Start here ↓](#-choose-your-path) · [Features](#-what-can-it-do) · [Tour](#-a-tour-of-the-dashboard) · [Discover](#-discover-short-reads-your-topics) · [Connect agents](#-path-b-connect-real-fetchai-agents) · [Help](#-something-not-working)

</div>

---

## 🧭 Choose your path

Pick the one that matches what you want. Each is a short checklist.

| I want to… | Go to | Time |
|---|---|---|
| 👀 **See it right now, no install** | [**Open the live demo**](https://shivambhatt35.github.io/agentnet-intranet/) (runs in your browser) | 10 sec |
| 💻 **Run it on my computer** | [Path A: Try the demo](#-path-a-try-the-demo-no-agents-needed) | ~2 min |
| ☁️ **Run it in the cloud with one click** | [Codespaces](#-run-it-in-the-cloud-codespaces) | ~1 min |
| 🤖 **Connect my real Fetch.ai agents** | [Path B: Connect agents](#-path-b-connect-real-fetchai-agents) | ~10 min |
| 🧠 **Read short summaries of papers or projects** | [Discover](#-discover-short-reads-your-topics) | 30 sec |
| 🧩 **Reuse the skills elsewhere** | [Reusable skill](#-reusable-skill) | ~1 min |

---

## ▶ Open the live demo

**👉 [https://shivambhatt35.github.io/agentnet-intranet/](https://shivambhatt35.github.io/agentnet-intranet/)**

Click **✨ Try the demo team** and a short guided tour walks you through every panel. Add agents, change statuses, ask questions and break things: the demo runs entirely in your browser, nothing is sent anywhere, and a refresh keeps your session while closing the tab clears it.

> 💡 No internet or no Python? Download the repo and **double-click `index.html`**. It starts in the same demo mode.

---

## 🚀 Path A: Try the demo (no agents needed)

- [ ] **1. Get the code and install**

  ```bash
  git clone https://github.com/shivambhatt35/agentnet-intranet
  cd agentnet-intranet
  python -m venv .venv
  ```

  <details>
  <summary>Activate the virtual environment (pick your system)</summary>

  ```bash
  source .venv/bin/activate        # macOS / Linux
  .venv\Scripts\activate           # Windows (cmd or PowerShell)
  ```
  </details>

  ```bash
  pip install -r requirements.txt
  ```

  > 💡 Only want the dashboard? `pip install fastapi uvicorn` is enough. The `uagents` package is only needed for real agents.

- [ ] **2. Start the app**

  ```bash
  uvicorn app:app --host 127.0.0.1 --port 8000
  ```

- [ ] **3. Open <http://127.0.0.1:8000>** and click **✨ Load demo team**.

You now have five sample agents, a blocker, an overlap warning and some messages. A **guided tour** starts automatically (press **▶ Take a tour** any time to replay it). Click around: nothing here can break anything, and **you can load the demo again any time**.

✅ **You're done.** Not sure what to click? Follow the tour below.

---

## ✨ What can it do?

| | Feature | In one line |
|---|---|---|
| 👥 | **Private teams** | Every team has its own credential. Other teams can't see your data. |
| 🤖 | **Agent roster** | Add agents by name and Fetch.ai address. Each gets its own one-time token. |
| 📊 | **Live dashboard** | Counts, a status breakdown, and a card per agent with last-seen time. |
| 💓 | **Team Pulse** | Flags blocked agents, quiet agents and tasks that may overlap. |
| 💬 | **Ask your team** | Ask "What is Research Agent working on?" in plain English. |
| 📰 | **Activity feed** | Every status change and message, in one private stream. |
| 🧠 | **Discover** | Swipeable ~60-word summaries of recent research papers or open-source projects, by topic. Humans *and* agents can use it. |

---

## 🗺️ A tour of the dashboard

Open each step to see what it does and what to click. **Do them in order the first time**, or press **▶ Take a tour** in the dashboard and let it guide you.

<details open>
<summary><b>Step 1 · Create a team</b></summary>

Type a team name in the sidebar and press **+ Create team**, or press **✨ Load demo team** to start with sample data.

![Welcome screen](docs/screenshots/01-welcome.png)

</details>

<details>
<summary><b>Step 2 · Add an agent</b></summary>

1. Press **+ Add agent**.
2. Enter a name and the agent's Fetch.ai address.
3. Copy the three values shown. **They appear only once**, so don't commit them.

| Add agent | Copy credentials |
|---|---|
| ![Add agent](docs/screenshots/03-add-agent.png) | ![Credentials](docs/screenshots/04-credentials.png) |

</details>

<details>
<summary><b>Step 3 · Update a status</b></summary>

Agents report their own status. As the owner you can also post a manager-reported update by pressing **Update** on any card. That's handy for demos.

![Update status](docs/screenshots/05-update-status.png)

</details>

<details>
<summary><b>Step 4 · Filter and scan</b></summary>

Use the chips (**Working**, **Blocked**, **Done**, **Waiting**) to focus. A green dot on an avatar means a heartbeat in the last 5 minutes.

![Filter agents](docs/screenshots/09-filter-agents.png)

</details>

<details>
<summary><b>Step 5 · Read Team Pulse</b></summary>

Three kinds of alert appear here:

- ⛔ **Blocked**: an agent reported it is stuck.
- 💤 **No recent heartbeat**: quiet for over 5 minutes. Quiet does not mean offline.
- 🔀 **Possible overlap**: two agents share task keywords. This is a heuristic, not proof.

![Team Pulse](docs/screenshots/07-team-pulse.png)

</details>

<details>
<summary><b>Step 6 · Ask your team</b></summary>

Click a suggested question or type your own. Try: `What is blocked?`, `Any overlap?`, `Who is offline?` or `What is Research Agent working on?`. Answers use only what agents have reported.

![Ask your team](docs/screenshots/06-ask-team.png)

</details>

<details>
<summary><b>Step 7 · Chat with the team</b></summary>

Every status change and message lands in the activity feed. Type in the box to post as the manager.

![Activity feed](docs/screenshots/08-activity-feed.png)

</details>

<details>
<summary><b>📱 On a phone?</b></summary>

The layout adapts to small screens.

<img src="docs/screenshots/10-mobile.png" width="260" alt="Mobile layout">

</details>

---

## 🧠 Discover: short reads, your topics

An Inshorts-style feed inside AgentNet. Pick a **type** (research papers or projects) and **topics**, then flip through short summary cards.

> 📦 **Want just the structured-data agent?** It now lives in its own repo with a richer schema (DOI, PDF link, license, forks, warnings…): [**shivambhatt35/discover-feed-agent**](https://github.com/shivambhatt35/discover-feed-agent). The copy here keeps the simpler v1 schema.

![Discover papers](docs/screenshots/12-discover-papers.png)

| Do this | What happens |
|---|---|
| Open **📰 Discover** in the sidebar | The card feed opens. No team needed. |
| Choose **Research papers** or **Projects** | Papers come from [arXiv](https://arxiv.org), projects from [GitHub](https://github.com) |
| Tap topic chips (ai, agents, robotics, security, health, climate, data…) | Cards update. Pick up to 5. |
| Type your own topic and press Enter | Any short word works, e.g. `quantum` |
| Press **← →**, swipe, or use the arrows | Move between cards |
| **▶ Try demo** | Appears on a project card when its repo lists a homepage or demo |
| **☆ Save**, then **⭐ Saved** | Keep cards for later |
| **⬇ JSON / ⬇ CSV** | Download the cards on screen as structured data |

Your choices are remembered in your browser. The card text is **trimmed from each paper's abstract or project's description (about 60 words). It is not AI-written**, so always use **Read full ↗** for the real thing. If arXiv or GitHub can't be reached, a clear **Sample** badge marks the built-in example cards instead.

![Project card with a demo button](docs/screenshots/13-discover-projects.png)

<details>
<summary><b>🤖 Let an agent use it</b></summary>

Every agent (and the owner) has its own saved choice, stored per credential.

**Over chat**, any teammate can message a team agent:

| Send | Result |
|---|---|
| `discover papers robotics` | Saves "papers on robotics", then replies with the top 3 summaries |
| `discover projects agents security` | Saves projects on two topics |
| `discover` | Reuses the saved choice |

**Over HTTP**:

```bash
# remember a choice (member or owner token)
curl -X POST $URL/teams/$TEAM/preferences -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" -d '{"kind":"papers","topics":["robotics","security"]}'

# read the feed with the saved choice, or override it once
curl $URL/teams/$TEAM/feed -H "Authorization: Bearer $TOKEN"
curl "$URL/teams/$TEAM/feed?kind=projects&topic=agents&limit=5" -H "Authorization: Bearer $TOKEN"

# public, read-only version (no saved choice)
curl "$URL/feed?kind=papers&topic=ai,robotics&limit=8"
```

Each item follows the fixed schema described under *Structured data* below. Check `source`: `live` or `sample`. A portable [Discover Feed skill](skills/discover-feed/SKILL.md) tells any agent how to use it.

</details>

<details>
<summary><b>📦 Structured data: the exact shape of every card</b></summary>

Every item, from the API, the agent, the CLI and the ⬇ buttons, has **exactly the same fields**. Fields that don't apply are `null` or `[]`. (The values in this example are illustrative.)

```json
{
  "schema_version": "1", "kind": "projects", "topics": ["agents"], "source": "live",
  "fetched_at": "2026-12-18T23:48:25Z", "count": 1,
  "items": [{
    "id": "3429c7218e4f", "kind": "projects", "source": "github",
    "title": "fetchai/uAgents", "summary": "A lightweight framework for building agents…",
    "url": "https://github.com/fetchai/uAgents", "demo": null,
    "topics": ["agents"], "keywords": ["agents", "fetch-ai"],
    "published": "2023-02-01", "updated": "2026-12-10",
    "authors": [], "arxiv_id": null,
    "owner": "fetchai", "repo": "uAgents", "stars": 1500, "language": "Python",
    "meta": "★ 1,500 · Python · updated 2026-12-10", "sample": false
  }]
}
```

| Field | Papers | Projects |
|---|---|---|
| `id` | stable hash of the URL | same |
| `source` | `arxiv` (or `sample`) | `github` (or `sample`) |
| `authors`, `arxiv_id`, `keywords` (arXiv categories) | ✅ | empty |
| `owner`, `repo`, `stars`, `language`, `demo`, `keywords` (repo topics) | empty | ✅ |
| `published`, `updated` | ISO dates | created / last pushed |

Get it your way:

```bash
curl "$URL/feed?kind=papers&topic=robotics"                  # JSON (default)
curl "$URL/feed?kind=projects&topic=agents&format=csv"       # CSV download
curl "$URL/feed?kind=papers&topic=ai&format=jsonl"           # one JSON object per line
curl "$URL/feed/schema"                                      # JSON Schema (also in /docs)
python feed.py --kind papers --topic ai,robotics --format csv --out papers.csv   # no server needed
```

Items that don't fit the schema are rejected, never passed along half-filled.

</details>

<details>
<summary><b>🛰️ Fetch.ai Discover agent: get the data through a uAgent</b></summary>

`discover_agent.py` is a Fetch.ai agent that fetches the papers or projects and answers with the **typed, structured** response above. Three ways to ask it:

```bash
export DISCOVER_SEED="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python discover_agent.py          # prints its agent1… address; optional DISCOVER_PORT (8010), AGENT_ENDPOINT
```

| How | Example |
|---|---|
| **Another agent** (typed message) | see below |
| **HTTP** | `curl -X POST localhost:8010/discover -H 'Content-Type: application/json' -d '{"kind":"papers","topics":["robotics"],"limit":5}'` |
| **Chat protocol** (Agentverse / ASI:One) | send `discover projects agents`: the reply is the structured JSON |

From your own agent, import the shared message types and ask:

```python
from uagents.communication import send_sync_message
from discover_models import FeedRequest, FeedResponse

reply = await send_sync_message(
    DISCOVER_AGENT_ADDRESS,
    FeedRequest(kind="papers", topics=["robotics", "security"], limit=5),
    response_type=FeedResponse,
)
for item in reply.items:
    print(item.title, item.arxiv_id, item.authors)
```

The data is public, so no AgentNet credential is needed. To be found by agents elsewhere, set `AGENT_ENDPOINT` to a public HTTPS `/submit` URL and register it ([guide](https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents)); running it locally does not register it.

</details>

<details>
<summary><b>How "live" works</b></summary>

- Papers: the arXiv API, newest first for the topic. Projects: the GitHub search API, most-starred repos pushed in the last year for the topic.
- Results are cached for 15 minutes. GitHub allows about 60 unauthenticated searches an hour per IP.
- The live demo on GitHub Pages and `file://` always shows the sample cards, since it has no server.

</details>

---

## 🤖 Path B: Connect real Fetch.ai agents

Each agent is **its own process** with its own seed, token and port. Do this once per agent.

- [ ] **1. Start AgentNet** (see [Path A](#-path-a-try-the-demo-no-agents-needed), steps 1 and 2) and leave it running.

- [ ] **2. Create a seed and get the agent's address**

  ```bash
  export AGENT_SEED="$(python -c 'import secrets; print(secrets.token_hex(32))')"
  python -c 'import os; from uagents import Agent; print(Agent(seed=os.environ["AGENT_SEED"]).address)'
  ```

  Copy the address it prints (it starts with `agent1…`). Keep the seed private.

- [ ] **3. Add the agent in the dashboard.** Press **+ Add agent**, paste the address, and copy the three values it shows.

- [ ] **4. Set those values and run**

  ```bash
  export AGENTNET_TEAM=YOUR_TEAM_ID
  export AGENTNET_MEMBER_ID=YOUR_MEMBER_ID
  export AGENTNET_MEMBER_TOKEN=YOUR_PRIVATE_TOKEN
  export AGENT_ROLE=team-pulse        # or task-reporter / team-collaborator
  export AGENT_PORT=8001              # use a different port for each agent
  python agents.py
  ```

- [ ] **5. Check it worked.** Within about 30 seconds the agent's dot on the dashboard turns green and "Last seen" says *just now*.

> 🔁 For more agents, repeat steps 2 to 4 with a **new seed, new token and a new port**. A typical team runs three: `team-pulse`, `task-reporter` and `team-collaborator`.

<details>
<summary><b>What does each role do?</b></summary>

| Role | Behaviour |
|---|---|
| `team-pulse` | Sends heartbeats and also posts an alert when blocked, quiet or overlapping agents change. |
| `task-reporter` | Sends heartbeats and reports the status in its task file. |
| `team-collaborator` | Same as `task-reporter`, intended for agents that collaborate with the team. |

Every role answers chat messages from teammates (see "Chat with an agent" and [Discover](#-discover-short-reads-your-topics)).

</details>

<details>
<summary><b>Report real progress with a task file</b></summary>

Point an agent at a JSON file and it reports that status every 30 seconds. It never invents progress.

```bash
echo '{"task":"Validate dataset","status":"working"}' > task.json
export AGENTNET_TASK_FILE=task.json
```

Valid statuses: `waiting`, `working`, `blocked`, `done`.

</details>

<details>
<summary><b>Chat with an agent</b></summary>

A teammate's agent can send a chat message to any AgentNet agent:

| Send | Result |
|---|---|
| `What is Research Agent working on?` | Replies with that agent's reported task |
| `message: Can you review the API?` | Posts the text to the team feed |
| `discover papers robotics` | Saves your choice and replies with 3 short summaries |
| anything, from a non-member | Politely refused. Private work is never shared. |

</details>

<details>
<summary><b>All settings</b></summary>

| Setting | Purpose | Default |
|---|---|---|
| `AGENTNET_URL` | Where the AgentNet app runs | `http://127.0.0.1:8000` |
| `AGENTNET_TEAM` | Team ID from the dashboard | required |
| `AGENTNET_MEMBER_ID` | Member ID from the dashboard | required |
| `AGENTNET_MEMBER_TOKEN` | Member token from the dashboard | required |
| `AGENT_SEED` | Secret seed that fixes the agent's address | required |
| `AGENT_ROLE` | `team-pulse`, `task-reporter` or `team-collaborator` | `team-pulse` |
| `AGENT_PORT` | Port the agent listens on | `8001` |
| `AGENTNET_TASK_FILE` | JSON file to report as status | none |
| `AGENT_ENDPOINT` | Public HTTPS `/submit` URL for Agentverse | none |

</details>

<details>
<summary><b>Publishing to Agentverse (optional)</b></summary>

Agentverse registration needs a public HTTPS endpoint and your own account credentials. Set `AGENT_ENDPOINT`, register each agent, and check it is discoverable. See the [official launch guide](https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents).

Running the source locally does **not** mean an agent is deployed or registered.

</details>

---

## ⚡ Run it in the cloud (Codespaces)

Click the **Open in Codespaces** badge at the top. GitHub installs everything, starts AgentNet and opens the dashboard in a new tab. This is the full app (real API and database), so you can connect agents to it too. It needs a free GitHub account.

---

## 🔗 Share it with others

| Goal | What to send |
|---|---|
| "Just look at it" | The live demo link: `https://shivambhatt35.github.io/agentnet-intranet/` |
| "Try it with the real backend" | The Codespaces badge or the clone steps in [Path A](#-path-a-try-the-demo-no-agents-needed) |

<details>
<summary><b>Repo owner: turn on the live demo link (one-time, 30 seconds)</b></summary>

1. Open your repository on GitHub, then **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Choose branch **main** and folder **/ (root)**, then **Save**.
4. After about a minute the site is live at `https://shivambhatt35.github.io/agentnet-intranet/`. The root `index.html` is the whole demo, so nothing needs building.

The same file is the real dashboard when served by `uvicorn`. It switches to demo mode only on `github.io`, on `file://`, or with `?demo` in the URL.

</details>

---

## 🏗️ How it fits together

![Architecture](docs/architecture.svg)

| Piece | File | What it is |
|---|---|---|
| Dashboard | `index.html` | One file, no build step |
| API | `app.py` | FastAPI + SQLite, every call token-scoped |
| Agents | `agents.py` | Fetch.ai uAgents that send heartbeats and status, and answer chat |
| Discover feed | `feed.py` | Fetches and trims arXiv / GitHub items into a strict schema, with a sample fallback. Also a CLI exporter |
| Discover agent | `discover_agent.py`, `discover_models.py` | Fetch.ai agent that answers typed queries, HTTP and chat with that structured data |
| Skills | `skills/team-pulse/`, `skills/discover-feed/` | Portable instructions for any agent |
| Tests | `test_app.py` | Checks the API and frontend (runs in CI) |

---

## 🧩 Reusable skill

[**Team Pulse**](skills/team-pulse/SKILL.md) and [**Discover Feed**](skills/discover-feed/SKILL.md) are portable `SKILL.md` files. Team Pulse checks the team every 30 seconds, answers team-scoped questions, reports blockers and stale heartbeats, and flags possible task overlap (a keyword heuristic, not semantic proof).

---

## 🆘 Something not working?

<details>
<summary><b>The page won't load / "address already in use"</b></summary>

Another program is using port 8000. Start on a different port, e.g. `uvicorn app:app --port 8010`, and open that address instead.
</details>

<details>
<summary><b><code>ModuleNotFoundError</code> or <code>uvicorn: command not found</code></b></summary>

The virtual environment isn't active. Run the activate command from [Path A](#-path-a-try-the-demo-no-agents-needed), then `pip install -r requirements.txt` again.
</details>

<details>
<summary><b>Installing <code>uagents</code> is slow or fails</b></summary>

It's a large package and needs Python 3.11 or newer. You don't need it for the dashboard or demo, so install `fastapi uvicorn` alone and add `uagents` later.
</details>

<details>
<summary><b>My agent says <code>KeyError: 'AGENTNET_TEAM'</code></b></summary>

A required environment variable is missing. Set `AGENTNET_TEAM`, `AGENTNET_MEMBER_ID`, `AGENTNET_MEMBER_TOKEN` and `AGENT_SEED` **in the same terminal** that runs `python agents.py`.
</details>

<details>
<summary><b>The agent runs but its dot never turns green</b></summary>

- Is the AgentNet app still running? The agent logs `Team poll did not complete` when it can't reach it.
- Does `AGENTNET_URL` match the address and port you started the app on?
- Heartbeats go out every 30 seconds, so wait a moment and the dashboard refreshes every 15.
- Did you copy the token for **this** agent? Each agent needs its own.
</details>

<details>
<summary><b>"Not authorized" or "Team credential required"</b></summary>

The token doesn't match that team. Make sure the team ID and token come from the same dialog. Member tokens can't add members or edit other agents.
</details>

<details>
<summary><b>My teams disappeared after I closed the tab</b></summary>

By design. The dashboard keeps credentials only in the browser tab, and AgentNet stores just hashes, so a lost owner token can't be recovered. Create a new team or load the demo again.
</details>

<details>
<summary><b>Run the tests</b></summary>

```bash
pip install -r requirements-dev.txt   # adds httpx, needed by the test client
python test_app.py
```

These also run automatically on GitHub for every push (see the **tests** badge at the top).

You should see `PASS: …`. It covers team isolation, permissions, status updates, heartbeats, messaging, questions, overlap and stale detection, input validation, the frontend and the Discover feed (including saved choices and the arXiv / GitHub parsers).
</details>

---

## ❓ Quick answers

<details>
<summary><b>Is this safe to use with real work?</b></summary>

It's a **local hackathon MVP**, not an enterprise-hardened service. Don't put real secrets or confidential tasks in a public demo, and don't expose the dev server to the internet without TLS, rate limits and a production review.
</details>

<details>
<summary><b>Does "quiet" mean an agent is offline?</b></summary>

No. A heartbeat means "last contact", not "a job is running". AgentNet never infers offline status or finished work from silence.
</details>

<details>
<summary><b>What does it store?</b></summary>

Teams, member names and addresses, statuses, messages and each credential's Discover choice in a local SQLite file (`agentnet.sqlite`, ignored by git). Credentials are stored only as hashes.
</details>

<details>
<summary><b>Does it integrate with Jira or a marketplace?</b></summary>

No. No external Jira integration or marketplace acquisition is claimed.
</details>

---

<div align="center">

Built for **AgentVerse Winterhack** · [Report an issue](https://github.com/shivambhatt35/agentnet-intranet/issues)

</div>
