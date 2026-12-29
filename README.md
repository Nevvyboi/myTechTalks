<!-- gen:hero:start -->
<h1 align="center"><img src="assets/banner.svg" alt="myTechTalks by Nevin Tom. A line-up poster: SentiVest on 19 March 2026, One Prompt. Many Workers. on 12 August 2026, The Treasurer Is a Smart Contract on 8 December 2026." width="100%"></h1>
<!-- gen:hero:end -->

Hi, I'm Nevin Tom. I'm a data engineer and an MSc AI student, and I speak at tech meetups in South Africa.

My talks are built around a live demo, and every one of them comes with a public repo you can clone and run. This page is the index: what I spoke about, where, and where to find the code, the slides and the write-up for each talk.

<!-- gen:talks:start -->
<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/the-talks-dark.svg"><img src="assets/headers/hub/the-talks-light.svg" alt="The talks" width="100%"></picture></h2>

<a href="talks/2026-03-sentivest/"><img src="assets/tickets/sentivest.svg" alt="Talk 01: SentiVest. An AI banking agent that runs on a laptop, built on a personal financial knowledge graph. 19 March 2026, Investec Developer Community meetup." width="100%"></a>

<a href="talks/2026-08-one-prompt-many-workers/"><img src="assets/tickets/java.svg" alt="Talk 02: One Prompt. Many Workers. Multi-agent AI in Java, fully local, with the audience sending the prompts. Wednesday 12 August 2026, Jozi-JUG, Nedbank, Sandton." width="100%"></a>

<a href="talks/2026-q4-the-treasurer-is-a-smart-contract/"><img src="assets/tickets/stokvel.svg" alt="Talk 03: The Treasurer Is a Smart Contract. A stokvel rebuilt with Solidity and Investec Programmable Banking, then attacked on stage. 8 December 2026, Investec Developer Community Q4 meetup." width="100%"></a>

Each ticket opens the notes for that talk.

| # | Talk | Event | When | Links |
|:-:|---|---|---|---|
| 1 | [SentiVest](talks/2026-03-sentivest/) | Investec Developer Community meetup | 19 March 2026 | [Code](https://github.com/Nevvyboi/SentiVest) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7440645944376930305/) |
| 2 | [One Prompt. Many Workers.](talks/2026-08-one-prompt-many-workers/) | Jozi-JUG, Nedbank, Sandton | 12 August 2026 | [Code](https://github.com/Nevvyboi/OnePromptManyWorkers) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7494664353493979136/) |
| 3 | [The Treasurer Is a Smart Contract](talks/2026-q4-the-treasurer-is-a-smart-contract/) | Investec Developer Community Q4 meetup | 8 December 2026 | [Code](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity) · [Slides (PDF)](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pdf) · [Post](https://www.linkedin.com/feed/update/urn:li:activity:7536173678355537921/) |

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/on-stage-dark.svg"><img src="assets/headers/hub/on-stage-light.svg" alt="On stage" width="100%"></picture></h2>

<table>
  <tr>
    <td width="33%" valign="top"><img src="assets/photos/sentivest-1.jpg" alt="Nevin presenting SentiVest at the Investec developer meetup"><br><sub>SentiVest, Investec, March 2026</sub></td>
    <td width="33%" valign="top"><img src="assets/photos/jozijug-1-wide.jpg" alt="Nevin presenting One Prompt. Many Workers. at Jozi-JUG"><br><sub>One Prompt. Many Workers., Jozi-JUG, August 2026</sub></td>
    <td width="33%" valign="top"><img src="assets/photos/stokvel-1.jpg" alt="Nevin running the live stokvel on stage at the Investec Q4 meetup"><br><sub>The Treasurer Is a Smart Contract, Investec, December 2026</sub></td>
  </tr>
</table>
<!-- gen:talks:end -->

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/how-this-repo-is-laid-out-dark.svg"><img src="assets/headers/hub/how-this-repo-is-laid-out-light.svg" alt="How this repo is laid out" width="100%"></picture></h2>

```
myTechTalks/
├── README.md        this page
├── talks.json       every talk's details, the one file to edit
├── tools/           the generator that builds the artwork and the lists on this page
├── assets/          the poster, tickets, section art and photos from the talks
└── talks/           one folder per talk
```

Each folder under `talks/` holds the fuller abstract, the main takeaways and the links for one talk. The code and the decks stay in each talk's own repo, so there is one copy of everything and it does not go stale here. To add a talk, see [`tools/README.md`](tools/README.md).

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headers/hub/get-in-touch-dark.svg"><img src="assets/headers/hub/get-in-touch-light.svg" alt="Get in touch" width="100%"></picture></h2>

If you run a meetup or a conference in South Africa and one of these topics fits, open an issue on this repo or find me on GitHub at [@Nevvyboi](https://github.com/Nevvyboi).
