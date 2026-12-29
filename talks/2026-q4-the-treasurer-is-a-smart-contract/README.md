# The Treasurer Is a Smart Contract

**Rebuilding the stokvel with Solidity and Investec Programmable Banking**

[Back to all talks](../../README.md)

<p align="center">
  <img src="https://raw.githubusercontent.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/main/assets/hero.png" alt="The Treasurer Is a Smart Contract" width="100%">
</p>

| **Event** | Investec developer community, final event of Q4 2026 |
|---|---|
| **When** | 8 December 2026 |
| **Format** | 25 minutes plus 5 minutes of questions, eight live demos |
| **Code** | [github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity) |
| **Slides** | [PDF, dark edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pdf) |
| **LinkedIn post** | [The write-up from the night](https://www.linkedin.com/feed/update/urn:li:activity:7536173678355537921/) |

### On the night

<p align="center"><img src="../../assets/photos/stokvel-1.jpg" alt="Nevin running the live stokvel on stage" width="85%"><br><sub>Round three of the live stokvel: R20,000 in the pot, the bank on the right, the chain on the left</sub></p>


![Solidity](https://img.shields.io/badge/Solidity-0.8.24-363636?style=flat-square&logo=solidity&logoColor=white)
![Foundry](https://img.shields.io/badge/Foundry-forge%20%2B%20anvil-f5a524?style=flat-square)
![OpenZeppelin](https://img.shields.io/badge/OpenZeppelin-5.7-4e5ee4?style=flat-square)
![TypeScript](https://img.shields.io/badge/TypeScript-viem-3178c6?style=flat-square&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![Base Sepolia](https://img.shields.io/badge/chain-Base%20Sepolia-0052ff?style=flat-square)
![Investec sandbox](https://img.shields.io/badge/Investec-sandbox%20only-2ec4b6?style=flat-square)

> Everything in this talk runs on the Investec sandbox and on test networks (local Anvil, Base Sepolia). No production API, no mainnet, no real money. The six members are fictional and the keys on the member cards are throwaway testnet keys.

## Abstract

A stokvel runs on trust: who paid, whose turn it is, and whether the money is still there. Today that trust lives in WhatsApp groups and one person's banking app. More than 11 million South Africans save this way, across about 810,000 stokvels and roughly R50bn a year (NASASA via [EWN, 14 August 2025](https://www.ewn.co.za/2025/08/14/more-than-11-million-south-africans-are-members-of-stokvels-nasasa)).

This talk combines Investec Programmable Banking with a Solidity contract so the rules enforce themselves. Investec holds the rand. The blockchain holds the rulebook. A relayer carries messages between the two and cannot make decisions. The contract never holds funds, so there is nothing on chain to steal.

On stage, six volunteers form a stokvel committee with printed member cards. Card round-ups flow on chain, the month-end payout goes out through the Investec transfers API, a proof-of-reserves check catches a dishonest treasurer, a fuzzer finds a real bug in seconds, and a "stolen" card is recovered by a members' vote. There are no wallets and no crypto to buy, and the audience can follow every step on their own phones.

## The eight demos

| # | Demo | What the room sees |
|:-:|---|---|
| 1 | The committee | Six volunteers get member cards and sign in |
| 2 | Swipe and round-up | R87 at the bakery becomes a R3 contribution with the reference `STK-03` |
| 3 | Month end | The contract closes the round and names the recipient, strictly in rotation |
| 4 | The treasurer steals | R1,000 leaves the bank account, the next attestation is short, payouts freeze |
| 5 | Double webhook | The same bank transaction is sent twice. The vulnerable V1 counts it twice, V2 refuses |
| 6 | The fuzzer | The invariant suite finds the V1 bug in seconds |
| 7 | Vote | Members sign a gasless vote with their cards, and a timelock holds the result |
| 8 | Stolen card | Social recovery moves a membership to a spare card |

## Key takeaways

1. **The hybrid pattern.** Money stays in the bank, rules live on chain, and the relayer is a messenger only. The design is about what each part cannot do: the bank cannot know the rules, the contract cannot hold money or see the bank, and the relayer cannot pick a recipient, invent a balance or repeat a payment.
2. **Security as code.** Idempotency, proof of reserves, invariants and timelocks, each one shown breaking and then holding. The contract has 76 tests, and four invariants hold through 10,000 random months on V2 while V1 breaks with a two-call reproduction.
3. **Better UX than "lose your key, lose everything".** Gasless signatures, approvals written as one English sentence, and social recovery when a card goes missing.
4. **Say the limits out loud.** The relayer is trusted to report what the bank did, and the attestor is trusted to sign the real balance. The code cannot enforce either, so the talk has an "honest limits" slide and the repo writes it down in [`docs/SECURITY.md`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/docs/SECURITY.md).

## Tech stack

| Part | Technology |
|---|---|
| Contracts | Solidity 0.8.24, Foundry (forge and anvil), OpenZeppelin 5.7 |
| Relayer | TypeScript with viem, plus a mock Investec server that mirrors the sandbox |
| Bank | Investec Programmable Banking, sandbox only (API and programmable card code) |
| Stage screens | Next.js 16, reading everything from the chain with no database |
| Chain | Local Anvil for the offline demo, Base Sepolia for the public one |
| Member cards | Python generator for printable cards with QR codes |

## Materials

- Slides (PDF): [dark edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pdf) and [light edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract-Light.pdf)
- Slides (PowerPoint): [dark edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract.pptx) and [light edition](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/slides/The-Treasurer-Is-a-Smart-Contract-Light.pptx)
- Slides (HTML, one file): [`deck/index.html`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/deck/index.html). Download it and open it in a browser. `N` shows notes, `F` goes fullscreen, `L` switches to the light theme.
- Abstract as submitted: [`talk/ABSTRACT.md`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/talk/ABSTRACT.md)
- Speaker script, timed slide by slide: [`talk/SPEECH.md`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/talk/SPEECH.md)
- Architecture: [`docs/ARCHITECTURE.md`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/docs/ARCHITECTURE.md) · Security model: [`docs/SECURITY.md`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/docs/SECURITY.md)
- The contract: [`contracts/src/Stokvel.sol`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/blob/main/contracts/src/Stokvel.sol)
- Final talk files: the [`archive/final-talk-files`](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/tree/archive/final-talk-files) branch has the last speech edits and the [web slides](https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity/tree/archive/final-talk-files/slides/web)

## Try it

The whole demo runs offline with one command. You need [Foundry](https://getfoundry.sh) and Node 20 or newer.

```bash
git clone --recurse-submodules https://github.com/Nevvyboi/StokvelProgrammableBankingWithSolidity
cd StokvelProgrammableBankingWithSolidity
./scripts/demo.sh --mock
```

## Credits

The card code builds on two Investec community tutorials by Peter Smythe: [invapi-dual-auth](https://github.com/petersmythe/invapi-dual-auth) and [investec-swipe-n-save](https://github.com/petersmythe/investec-swipe-n-save).
