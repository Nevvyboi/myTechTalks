<h1 align="center"><img src="assets/banner.svg" alt="myTechTalks by Nevin Tom. A line-up poster for 2026: SentiVest on 19 March, One Prompt. Many Workers. on 12 August, The Treasurer Is a Smart Contract on 8 December." width="100%"></h1>

Hi, I'm Nevin Tom. I'm a data engineer and an MSc AI student, and I speak at tech meetups in South Africa.

My talks are built around a live demo, and every one of them comes with a public repo you can clone and run. This page is the index: what I spoke about, where, and where to find the code, the slides and the write-up for each talk.

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/the-talks-dark.svg"><img src="assets/headers/hub/the-talks-light.svg" alt="The talks" width="100%"></picture></h2>

<a href="talks/2026-03-sentivest/"><img src="assets/tickets/sentivest.svg" alt="Talk 01: SentiVest. An AI banking agent that runs on a laptop, built on a personal financial knowledge graph. 19 March 2026, Investec Developer Community meetup." width="100%"></a>

<a href="talks/2026-08-one-prompt-many-workers/"><img src="assets/tickets/java.svg" alt="Talk 02: One Prompt. Many Workers. Multi-agent AI in Java, fully local, with the audience sending the prompts. Wednesday 12 August 2026, Jozi-JUG, Nedbank, Sandton." width="100%"></a>

<a href="talks/2026-q4-the-treasurer-is-a-smart-contract/"><img src="assets/tickets/stokvel.svg" alt="Talk 03: The Treasurer Is a Smart Contract. A stokvel rebuilt with Solidity and Investec Programmable Banking, then attacked on stage. 8 December 2026, Investec Developer Community Q4 meetup." width="100%"></a>

Each ticket opens the notes for that talk.

| # | Talk | Event | When | Links |
|:-:|---|---|---|---|
| 1 | [SentiVest](#1-sentivest) | Investec Developer Community meetup | 19 March 2026 | [Notes](talks/2026-03-sentivest/) · [Code](https://github.com/Nevvyboi/SentiVest) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7440645944376930305/) |
| 2 | [One Prompt. Many Workers.](#2-one-prompt-many-workers) | Jozi-JUG, Nedbank, Sandton | 12 August 2026 | [Notes](talks/2026-08-one-prompt-many-workers/) · [Code](https://github.com/Nevvyboi/OnePromptManyWorkers) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7494664353493979136/) |
| 3 | [The Treasurer Is a Smart Contract](#3-the-treasurer-is-a-smart-contract) | Investec developer community | 8 December 2026 | [Notes](talks/2026-q4-the-treasurer-is-a-smart-contract/) · [Code](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity) · [Slides (PDF)](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pdf) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7536173678355537921/) |

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/on-stage-dark.svg"><img src="assets/headers/hub/on-stage-light.svg" alt="On stage" width="100%"></picture></h2>

<table>
  <tr>
    <td width="33%" valign="top"><img src="assets/photos/sentivest-1.jpg" alt="Nevin presenting SentiVest at the Investec developer meetup"><br><sub>SentiVest, Investec, March 2026</sub></td>
    <td width="33%" valign="top"><img src="assets/photos/jozijug-1-wide.jpg" alt="Nevin presenting One Prompt. Many Workers. at Jozi-JUG"><br><sub>One Prompt. Many Workers., Jozi-JUG, August 2026</sub></td>
    <td width="33%" valign="top"><img src="assets/photos/stokvel-1.jpg" alt="Nevin running the live stokvel on stage at the Investec Q4 meetup"><br><sub>The Treasurer Is a Smart Contract, Investec, December 2026</sub></td>
  </tr>
</table>

<h2><a name="1-sentivest"></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/talk-01-dark.svg"><img src="assets/headers/hub/talk-01-light.svg" alt="1. SentiVest" width="100%"></picture></h2>

**An AI private banking agent with a personal financial knowledge graph**

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stacks/sentivest-dark.svg"><img src="assets/stacks/sentivest-light.svg" alt="Tech stack: Python, FastAPI, Ollama, Knowledge graph, D3.js, WebSocket, Investec Open API" width="100%"></picture></p>

| **Event** | Investec Developer Community meetup |
|---|---|
| **When** | 19 March 2026 |
| **Format** | About 17 minutes, slides plus a live demo |

Banking apps show you a balance and a list of transactions, and that is where they stop. SentiVest is what I built to see how far an agent could go instead: it watches every transaction, scores it for fraud, keeps a knowledge graph of your accounts, merchants, budgets, loans and goals, and warns you before a problem lands. You can talk to it by voice. The model is a small Qwen 2.5 running locally through Ollama, so no financial data leaves the laptop, and if the model is not running the app falls back to rules and keeps working.

**Links**

- Code: [Nevvyboi/SentiVest](https://github.com/Nevvyboi/SentiVest)
- Slides: [`presentation.html`](https://github.com/Nevvyboi/SentiVest/blob/main/presentation.html) (download and open in a browser)
- Speaker script: [`SPEECH.md`](https://github.com/Nevvyboi/SentiVest/blob/main/SPEECH.md)
- Event page: [Investec Developer Meetup, 19 March 2026](https://luma.com/vszmuaec)
- LinkedIn post: [the write-up from the night](https://www.linkedin.com/feed/update/urn:li:activity:7440645944376930305/)
- Talk notes: [talks/2026-03-sentivest](talks/2026-03-sentivest/)

<h2><a name="2-one-prompt-many-workers"></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/talk-02-dark.svg"><img src="assets/headers/hub/talk-02-light.svg" alt="2. One Prompt. Many Workers." width="100%"></picture></h2>

**Building multi-agent AI systems in Java, where a single sentence commands a whole crew**

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stacks/java-dark.svg"><img src="assets/stacks/java-light.svg" alt="Tech stack: Java, Spring Boot, LangChain4j, Ollama, Server-Sent Events, Local" width="100%"></picture></p>

| **Event** | Jozi-JUG |
|---|---|
| **When** | Wednesday 12 August 2026 |
| **Where** | Nedbank, Sandton, Johannesburg |
| **Format** | About 30 minutes, with a live build driven by the audience |

The talk climbs from a single prompt, to an agent (a model, tools and a loop), to a crew of agents that split one job between them. Then it does it for real: people in the room scan a QR code and send an idea from their phones, and a crew of local agents turns each idea into a landing page on the projector while everyone watches the handoffs happen. Everything runs on one laptop through Ollama, with Spring Boot and LangChain4j doing the orchestration. The line I wanted people to leave with: you do not program an agent, you constrain it.

**Links**

- Code: [Nevvyboi/OnePromptManyWorkers](https://github.com/Nevvyboi/OnePromptManyWorkers)
- Slides (PowerPoint): [light edition](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/slides/One-Prompt-Many-Workers-Light.pptx) · [dark edition](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/slides/One-Prompt-Many-Workers.pptx)
- Slides (HTML): [`deck/index.html`](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/deck/index.html) (download and open in a browser)
- Live demo app: [`live-build/`](https://github.com/Nevvyboi/OnePromptManyWorkers/tree/main/live-build) · Minimal CLI demo: [`demo-cli/`](https://github.com/Nevvyboi/OnePromptManyWorkers/tree/main/demo-cli)
- Speaker script: [`talk/SPEECH.md`](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/talk/SPEECH.md)
- Event page: [Jozi-JUG Monthly Java/JVM Meetup on Meetup](https://www.meetup.com/jozi-jug/events/315967362/)
- LinkedIn post: [the write-up from the night](https://www.linkedin.com/feed/update/urn:li:activity:7494664353493979136/)
- Talk notes: [talks/2026-08-one-prompt-many-workers](talks/2026-08-one-prompt-many-workers/)

<h2><a name="3-the-treasurer-is-a-smart-contract"></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/talk-03-dark.svg"><img src="assets/headers/hub/talk-03-light.svg" alt="3. The Treasurer Is a Smart Contract" width="100%"></picture></h2>

**Rebuilding the stokvel with Solidity and Investec Programmable Banking**

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stacks/stokvel-dark.svg"><img src="assets/stacks/stokvel-light.svg" alt="Tech stack: Solidity, Foundry, OpenZeppelin, TypeScript, Next.js, Base Sepolia, Investec sandbox" width="100%"></picture></p>

| **Event** | Investec developer community, final event of Q4 2026 |
|---|---|
| **When** | 8 December 2026 |
| **Format** | 25 minutes plus 5 minutes of questions, eight live demos |

More than 11 million South Africans save through stokvels, and every one of those clubs depends on one person: the treasurer. In this talk six volunteers form a stokvel on stage with printed member cards. Sandbox money moves through Investec's API, and a Solidity contract holds the rules. Then we try to steal from it, count a payment twice and hijack a vote, and watch the contract refuse each time. The design in one line: Investec holds the rand, the blockchain holds the rulebook, and the relayer between them only carries messages.

Everything runs on the Investec sandbox and on test networks. There is no real money and no mainnet anywhere in it.

**Links**

- Code: [Nevvyboi/StokvelProgrammableBankingWithSolidity](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity)
- Slides (PDF): [dark edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pdf) · [light edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract-Light.pdf)
- Slides (PowerPoint): [dark edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pptx) · [light edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract-Light.pptx)
- Abstract: [`talk/ABSTRACT.md`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/talk/ABSTRACT.md) · Speaker script: [`talk/SPEECH.md`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/talk/SPEECH.md)
- Final talk files (last speech edits and the web slides): [`archive/final-talk-files` branch](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/tree/archive/final-talk-files)
- Talk notes: [talks/2026-q4-the-treasurer-is-a-smart-contract](talks/2026-q4-the-treasurer-is-a-smart-contract/)

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/layout-dark.svg"><img src="assets/headers/hub/layout-light.svg" alt="How this repo is laid out" width="100%"></picture></h2>

```
myTechTalks/
├── README.md                  this page
├── assets/                    the poster, tickets, section art and photos from the talks
└── talks/
    ├── 2026-03-sentivest/
    ├── 2026-08-one-prompt-many-workers/
    └── 2026-q4-the-treasurer-is-a-smart-contract/
```

Each folder under `talks/` holds the fuller abstract, the main takeaways and the links for one talk. The code and the decks stay in each talk's own repo, so there is one copy of everything and it does not go stale here.

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/get-in-touch-dark.svg"><img src="assets/headers/hub/get-in-touch-light.svg" alt="Get in touch" width="100%"></picture></h2>

If you run a meetup or a conference in South Africa and one of these topics fits, open an issue on this repo or find me on GitHub at [@Nevvyboi](https://github.com/Nevvyboi).
