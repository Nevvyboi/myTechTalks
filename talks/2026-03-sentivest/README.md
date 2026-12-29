<!-- gen:top:start -->
<h1 align="center"><img src="../../assets/tickets/sentivest.svg" alt="Talk 01: SentiVest, 19 March 2026, Investec Developer Community meetup" width="100%"></h1>

**An AI private banking agent with a personal financial knowledge graph**

[Back to all talks](../../README.md)
<!-- gen:top:end -->

Banking apps show you a balance and a list of transactions, and that is where they stop. SentiVest is what I built to see how far an agent could go instead: it watches every transaction, scores it for fraud, keeps a knowledge graph of your accounts, merchants, budgets, loans and goals, and warns you before a problem lands. You can talk to it by voice. The model is a small Qwen 2.5 running locally through Ollama, so no financial data leaves the laptop, and if the model is not running the app falls back to rules and keeps working.

<p align="center">
  <img src="https://raw.githubusercontent.com/Nevvyboi/SentiVest/main/docs/screenshots/02-knowledge-graph.png" alt="The SentiVest knowledge graph and life simulator" width="100%">
</p>

| **Event** | Investec Developer Community meetup |
|---|---|
| **When** | 19 March 2026 |
| **Format** | About 17 minutes, slides plus a live demo |
| **Code** | [github.com/Nevvyboi/SentiVest](https://github.com/Nevvyboi/SentiVest) |
| **Event page** | [Investec Developer Meetup on Luma](https://luma.com/vszmuaec) |
| **LinkedIn post** | [The write-up from the night](https://www.linkedin.com/feed/update/urn:li:activity:7440645944376930305/) |

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/sentivest/on-the-night-dark.svg"><img src="../../assets/headers/sentivest/on-the-night-light.svg" alt="On the night" width="100%"></picture></h2>

<p align="center"><img src="../../assets/photos/sentivest-1.jpg" alt="Nevin explaining why SentiVest uses a knowledge graph" width="85%"><br><sub>Explaining why a knowledge graph beats a flat table</sub></p>

<!-- gen:stack:start -->
<p><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/stacks/sentivest-dark.svg"><img src="../../assets/stacks/sentivest-light.svg" alt="Tech stack: Python 3.10+, FastAPI async, Ollama Qwen 2.5, knowledge graph custom, in memory, D3.js graph view, WebSocket real time, Investec Open API" width="100%"></picture></p>
<!-- gen:stack:end -->

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/sentivest/abstract-dark.svg"><img src="../../assets/headers/sentivest/abstract-light.svg" alt="Abstract" width="100%"></picture></h2>

I bank with Investec, and like most people I open the app, check my balance, scroll a few transactions and close it. I do not learn anything from it. The talk starts from that itch: what would a banking app look like if it understood you?

SentiVest is my answer. It is an agent, as opposed to an app or a chatbot. An app waits for you to press buttons. A chatbot answers and forgets. An agent keeps watching, remembers who you are, and comes to you first. SentiVest runs a loop of five behaviours: it perceives each transaction as it arrives over a WebSocket, classifies it as SAFE, FLAG, ALERT or BLOCK, warns you when a budget or a balance is in trouble, remembers your goals between sessions, and acts (freezing a card, moving money between accounts, running a payment).

The thing that makes this possible is a personal financial knowledge graph. Accounts, merchants, categories, budgets, loans, investments, insurance and goals are nodes, and the relationships between them are what the agent reasons over. A row in a database tells you a purchase happened. The graph can walk from that purchase to the budget it broke, to the savings rate that dropped, to the house deposit that moved further away.

The demo covered the voice interface, the command center with its financial health score and loan eligibility check, and a life simulator that squeezes months of salary, debit orders, fraud attempts and life events into seconds so the room can watch the graph react.

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/sentivest/key-takeaways-dark.svg"><img src="../../assets/headers/sentivest/key-takeaways-light.svg" alt="Key takeaways" width="100%"></picture></h2>

1. **The graph is the brain.** A database tells you what happened. A knowledge graph can tell you why it matters and what to do about it, because the connections are already there to follow.
2. **Small and local is enough for this job.** The model is Qwen 2.5 (3 billion parameters) running through Ollama on a laptop. Financial data never leaves the device, there are no API costs, and there are no rate limits.
3. **Always have a fallback.** If Ollama is not running, SentiVest drops to rule-based keyword matching and carries on. The demo cannot die because a model did not load.
4. **Not everything needs a model.** Fraud scoring is six weighted indicators (unknown merchant, late night, high value, foreign origin, rapid succession, round amounts). The multi-turn "Pay Mom R500" voice flow is regular expressions and a state machine.
5. **A wishlist for the Investec API team, who were in the room.** Push events for transactions, a transfer and payment endpoint in the sandbox, a beneficiary API, and richer sandbox data. The sandbox being pull-only is the reason the life simulator exists.

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/sentivest/tech-stack-dark.svg"><img src="../../assets/headers/sentivest/tech-stack-light.svg" alt="Tech stack" width="100%"></picture></h2>

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python, async) |
| Model | Qwen 2.5 3B through Ollama, with a rule-based fallback |
| Knowledge graph | Custom in-memory graph engine |
| Real time | WebSocket |
| Banking API | Investec Open API (OAuth2) |
| Voice | Web Speech API |
| Visualisation | D3.js |
| Frontend | One HTML file, plain JavaScript and CSS |

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/sentivest/materials-dark.svg"><img src="../../assets/headers/sentivest/materials-light.svg" alt="Materials" width="100%"></picture></h2>

- Slides: [`presentation.html`](https://github.com/Nevvyboi/SentiVest/blob/main/presentation.html). Download it and open it in a browser. Space or the arrow keys move between slides, `F` goes fullscreen, `N` shows the speaker notes.
- Speaker script: [`SPEECH.md`](https://github.com/Nevvyboi/SentiVest/blob/main/SPEECH.md)
- The app itself: [`main.py`](https://github.com/Nevvyboi/SentiVest/blob/main/main.py) starts it, and the [README](https://github.com/Nevvyboi/SentiVest#readme) has the setup steps. Without Investec credentials it runs on demo data.
- Screenshots: [`docs/screenshots/`](https://github.com/Nevvyboi/SentiVest/tree/main/docs/screenshots)
