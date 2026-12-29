<p align="center">
  <img src="assets/banner.svg" alt="myTechTalks by Nevin Tom: SentiVest (March 2026), One Prompt. Many Workers. (August 2026), The Treasurer Is a Smart Contract (Q4 2026)" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/talks%20given-3-2ec4b6?style=flat-square" alt="3 talks given">
  <img src="https://img.shields.io/badge/based%20in-South%20Africa-f5a524?style=flat-square" alt="Based in South Africa">
  <img src="https://img.shields.io/badge/every%20talk-ships%20with%20code-8b7cf6?style=flat-square" alt="Every talk ships with code">
</p>

Hi, I'm Nevin Tom. I'm a data engineer and an MSc AI student, and I speak at tech meetups in South Africa.

My talks are built around a live demo, and every one of them comes with a public repo you can clone and run. This page is the index: what I spoke about, where, and where to find the code, the slides and the write-up for each talk.

## The talks

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="talks/2026-03-sentivest/"><img src="https://raw.githubusercontent.com/Nevvyboi/SentiVest/main/docs/screenshots/01-command-center.png" alt="SentiVest command center"></a>
      <br><sub>MARCH 2026</sub><br>
      <b><a href="talks/2026-03-sentivest/">SentiVest</a></b><br>
      An AI banking agent that runs on a laptop, built on a personal financial knowledge graph.
    </td>
    <td width="33%" valign="top">
      <a href="talks/2026-08-one-prompt-many-workers/"><img src="https://raw.githubusercontent.com/Nevvyboi/OnePromptManyWorkers/main/assets/deck-title.png" alt="One Prompt. Many Workers. title slide"></a>
      <br><sub>AUGUST 2026</sub><br>
      <b><a href="talks/2026-08-one-prompt-many-workers/">One Prompt. Many Workers.</a></b><br>
      Multi-agent AI in Java, fully local, with the audience sending the prompts.
    </td>
    <td width="33%" valign="top">
      <a href="talks/2026-q4-the-treasurer-is-a-smart-contract/"><img src="https://raw.githubusercontent.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/main/assets/slides/dark/01.png" alt="The Treasurer Is a Smart Contract title slide"></a>
      <br><sub>DECEMBER 2026</sub><br>
      <b><a href="talks/2026-q4-the-treasurer-is-a-smart-contract/">The Treasurer Is a Smart Contract</a></b><br>
      A stokvel rebuilt with Solidity and Investec Programmable Banking, then attacked on stage.
    </td>
  </tr>
</table>

## On stage

<table>
  <tr>
    <td width="33%" valign="top"><img src="assets/photos/sentivest-1.jpg" alt="Nevin presenting SentiVest at the Investec developer meetup"><br><sub>SentiVest, Investec, March 2026</sub></td>
    <td width="33%" valign="top"><img src="assets/photos/jozijug-1-wide.jpg" alt="Nevin presenting One Prompt. Many Workers. at Jozi-JUG"><br><sub>One Prompt. Many Workers., Jozi-JUG, August 2026</sub></td>
    <td width="33%" valign="top"><img src="assets/photos/stokvel-1.jpg" alt="Nevin running the live stokvel on stage at the Investec Q4 meetup"><br><sub>The Treasurer Is a Smart Contract, Investec, December 2026</sub></td>
  </tr>
</table>

| # | Talk | Event | When | Links |
|:-:|---|---|---|---|
| 1 | [SentiVest](#1-sentivest) | Investec Developer Community meetup | 19 March 2026 | [Notes](talks/2026-03-sentivest/) · [Code](https://github.com/Nevvyboi/SentiVest) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7440645944376930305/) |
| 2 | [One Prompt. Many Workers.](#2-one-prompt-many-workers) | Jozi-JUG, Nedbank, Sandton | 12 August 2026 | [Notes](talks/2026-08-one-prompt-many-workers/) · [Code](https://github.com/Nevvyboi/OnePromptManyWorkers) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7494664353493979136/) |
| 3 | [The Treasurer Is a Smart Contract](#3-the-treasurer-is-a-smart-contract) | Investec developer community | 8 December 2026 | [Notes](talks/2026-q4-the-treasurer-is-a-smart-contract/) · [Code](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity) · [Slides (PDF)](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pdf) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7536173678355537921/) |

---

## 1. SentiVest

**An AI private banking agent with a personal financial knowledge graph**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-async-009688?style=flat-square&logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Qwen%202.5-000000?style=flat-square)
![Knowledge graph](https://img.shields.io/badge/knowledge%20graph-custom%2C%20in%20memory-2ec4b6?style=flat-square)
![D3.js](https://img.shields.io/badge/D3.js-graph%20view-F9A03C?style=flat-square&logo=d3dotjs&logoColor=white)
![WebSocket](https://img.shields.io/badge/WebSocket-real%20time-555555?style=flat-square)
![Investec Open API](https://img.shields.io/badge/Investec-Open%20API-1f2937?style=flat-square)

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

---

## 2. One Prompt. Many Workers.

**Building multi-agent AI systems in Java, where a single sentence commands a whole crew**

![Java](https://img.shields.io/badge/Java-17-b07219?style=flat-square)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.3-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![LangChain4j](https://img.shields.io/badge/LangChain4j-1.x-1C3C3C?style=flat-square)
![Ollama](https://img.shields.io/badge/Ollama-Qwen%202.5-000000?style=flat-square)
![Server-Sent Events](https://img.shields.io/badge/SSE-live%20to%20the%20projector-555555?style=flat-square)
![Local](https://img.shields.io/badge/runs-100%25%20local-F5A524?style=flat-square)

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

---

## 3. The Treasurer Is a Smart Contract

**Rebuilding the stokvel with Solidity and Investec Programmable Banking**

![Solidity](https://img.shields.io/badge/Solidity-0.8.24-363636?style=flat-square&logo=solidity&logoColor=white)
![Foundry](https://img.shields.io/badge/Foundry-forge%20%2B%20anvil-f5a524?style=flat-square)
![OpenZeppelin](https://img.shields.io/badge/OpenZeppelin-5.7-4e5ee4?style=flat-square)
![TypeScript](https://img.shields.io/badge/TypeScript-viem-3178c6?style=flat-square&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![Base Sepolia](https://img.shields.io/badge/chain-Base%20Sepolia-0052ff?style=flat-square)
![Investec sandbox](https://img.shields.io/badge/Investec-sandbox%20only-2ec4b6?style=flat-square)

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

---

## How this repo is laid out

```
myTechTalks/
├── README.md                  this page
├── assets/                    the banner and photos from the talks
└── talks/
    ├── 2026-03-sentivest/
    ├── 2026-08-one-prompt-many-workers/
    └── 2026-q4-the-treasurer-is-a-smart-contract/
```

Each folder under `talks/` holds the fuller abstract, the main takeaways and the links for one talk. The code and the decks stay in each talk's own repo, so there is one copy of everything and it does not go stale here.

## Get in touch

If you run a meetup or a conference in South Africa and one of these topics fits, open an issue on this repo or find me on GitHub at [@Nevvyboi](https://github.com/Nevvyboi).
