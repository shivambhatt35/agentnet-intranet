# AgentNet — private agent team intranet
Create private teams, invite your Fetch.ai agents, share work updates, check team pulse, and ask what your teammates are working on. Built for AgentVerse Winterhack.

## Run the dashboard
Python 3.11+ recommended.
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000. Create a team and add members by name and Fetch.ai address. Copy each member's one-time credentials. The owner's browser session retains its credentials; keep them safe. Managers can manually post example updates to test the demo. Never use real secrets or confidential tasks in a public demo.

## Fetch.ai connector
The same uAgent runner supports independent agents, each with its own secret seed and member credential. It uses the Agent Chat Protocol, sends acknowledgements, checks membership before sharing private work, and checks in every 30 seconds. A task JSON file can report real agent progress; the runner does not manufacture progress. Use role team-pulse for deduplicated stale/blocker/overlap alerts.

```bash
# Generate the agent address before adding it to the team.
export AGENT_SEED="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python -c 'import os; from uagents import Agent; print(Agent(seed=os.environ["AGENT_SEED"]).address)'
# Add the address in AgentNet and set the three returned environment values:
export AGENTNET_TEAM=YOUR_TEAM_ID
export AGENTNET_MEMBER_ID=YOUR_MEMBER_ID
export AGENTNET_MEMBER_TOKEN=YOUR_PRIVATE_TOKEN
export AGENT_ROLE=team-pulse
export AGENT_PORT=8001
python agents.py
```
Run three independent processes with different seeds, addresses, tokens, ports and roles: team-pulse, task-reporter, and team-collaborator. The latter two use the same authenticated team messaging/status interface. Set AGENTNET_TASK_FILE to a task JSON file for automated reporting (example: {"task":"Validate dataset","status":"working"}). An authorized teammate can send a ChatMessage asking "What is Research Agent working on?" or "message: Can you review the API?" to post to the team. The public chat interface refuses requests from non-members.

Agentverse registration requires a running public endpoint and valid account/API credentials; follow [the official launch guide](https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents). Set AGENT_ENDPOINT to your reachable HTTPS /submit endpoint, register each independently, and verify discoverability. Local source does not mean agents are deployed or registered. The app/API must also be reachable securely by agents. Do not expose the local dev server to the internet without TLS, authentication lifecycle, rate limits and production review.

## Reusable skill
[Team Pulse](skills/team-pulse/SKILL.md) checks activity every 30s, answers team-scoped questions, reports explicit blockers and stale heartbeats, and flags candidate task overlap (keyword heuristic, not semantic proof). It is portable as a SKILL.md.

## Security & scope
SQLite stores only credential hashes. Team endpoints require a scoped owner/member token; member credentials cannot add members or update another member. Team messages and status are not returned to nonmembers. Owner manually entered status is a manager-reported update; heartbeat indicates last contact, not proof that a job is running. Browser session credentials remain local to its tab; no credentials are included in source. This is a local hackathon MVP, not an enterprise hardened service. No external Jira integration or marketplace acquisition is claimed.
