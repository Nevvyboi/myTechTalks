<!-- gen:top:start -->
<h1 align="center"><img src="../../assets/tickets/java.svg" alt="Talk 02: One Prompt. Many Workers., Wednesday 12 August 2026, Jozi-JUG, Nedbank, Sandton" width="100%"></h1>

**Building multi-agent AI systems in Java, where a single sentence commands a whole crew**

[Back to all talks](../../README.md)
<!-- gen:top:end -->

The talk climbs from a single prompt, to an agent (a model, tools and a loop), to a crew of agents that split one job between them. Then it does it for real: people in the room scan a QR code and send an idea from their phones, and a crew of local agents turns each idea into a landing page on the projector while everyone watches the handoffs happen. Everything runs on one laptop through Ollama, with Spring Boot and LangChain4j doing the orchestration. The line I wanted people to leave with: you do not program an agent, you constrain it.

<p align="center">
  <img src="https://raw.githubusercontent.com/Nevvyboi/OnePromptManyWorkers/main/assets/live-stage.png" alt="The Live Build stage: a crew of agents building a landing page" width="100%">
</p>

| **Event** | Jozi-JUG |
|---|---|
| **When** | Wednesday 12 August 2026 |
| **Where** | Nedbank, Sandton, Johannesburg |
| **Format** | About 30 minutes, with a live build driven by the audience |
| **Code** | [github.com/Nevvyboi/OnePromptManyWorkers](https://github.com/Nevvyboi/OnePromptManyWorkers) |
| **Event page** | [Jozi-JUG Monthly Java/JVM Meetup](https://www.meetup.com/jozi-jug/events/315967362/) |
| **LinkedIn post** | [The write-up from the night](https://www.linkedin.com/feed/update/urn:li:activity:7494664353493979136/) |

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/java/on-the-night-dark.svg"><img src="../../assets/headers/java/on-the-night-light.svg" alt="On the night" width="100%"></picture></h2>

<table>
  <tr>
    <td width="40%" valign="top"><img src="../../assets/photos/jozijug-1.jpg" alt="Nevin presenting at Jozi-JUG"></td>
    <td width="60%" valign="top"><img src="../../assets/photos/jozijug-2.jpg" alt="The Jozi-JUG audience at Nedbank Sandton"><br><sub>The room at Nedbank Sandton</sub></td>
  </tr>
</table>

<!-- gen:stack:start -->
<p><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/stacks/java-dark.svg"><img src="../../assets/stacks/java-light.svg" alt="Tech stack: Java 17, Spring Boot 3.3, LangChain4j 1.x, Ollama Qwen 2.5, SSE live to the projector, runs 100% local" width="100%"></picture></p>
<!-- gen:stack:end -->

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/java/abstract-dark.svg"><img src="../../assets/headers/java/abstract-light.svg" alt="Abstract" width="100%"></picture></h2>

The talk is built in five acts, and each one adds a layer.

It starts with the prompt: a function that guesses. A very good guesser, but a guesser, and it hits a ceiling quickly. The second act turns it into an agent, which is a model plus the tools it is allowed to call, wrapped in a loop. The third is about infrastructure and why Java is a perfectly good place to do this: LangChain4j and Spring Boot let you add agents to the systems you already run without rewriting them, and a local model through Ollama means no cloud and no API key. The fourth act is control, the six levers you have for steering an agent (prompt, tools, schema, guardrails, memory, orchestration). The fifth is the title: one prompt goes to a planner, the planner invents a crew, the workers run, and a synthesizer merges what they made.

Then the room takes over. People scan a QR code and send one line from their phones. On the projector, a crew of agents (Namer, Copywriter, Designer, Illustrator, Builder, Reviewer, Skeptic) builds a real landing page for that idea. The agents run in parallel, the one that finishes first hands its work to another, and critiques loop back so the copy gets rewritten live. Every idea sent during the talk is also built quietly in the background, and the talk closes on a gallery of all of them, each credited to the person who sent it.

Every token runs on one laptop. Nothing leaves the room.

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/java/key-takeaways-dark.svg"><img src="../../assets/headers/java/key-takeaways-light.svg" alt="Key takeaways" width="100%"></picture></h2>

1. **You do not program an agent, you constrain it.** The prompt says what, the tools say how far, the schema says what shape, and the orchestration says who. Good agent design is good constraint design.
2. **An agent is a model, tools and a loop.** Once you see it that way it stops being mysterious, and it becomes ordinary engineering.
3. **Only one of the six levers is the prompt.** You can barely touch the prompt and still change the behaviour completely by changing the other five.
4. **Nobody hardcoded the roles.** The planner returns a typed crew as structured output. Every worker is the same local model wearing a different hat.
5. **The model was the easy part, the harness is the work.** Calling the model is a few lines. What makes it safe to run in front of a room is everything around it: timing every agent, checking output mechanically before it reaches the screen, and a mock mode as the safety net on stage.
6. **Local is fast enough to do live.** Measured on an M-series Mac with 32GB, a full build on `qwen2.5:7b` takes 11.6 to 14 seconds, and a background build on `qwen2.5:3b` takes about 5 seconds.

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/java/tech-stack-dark.svg"><img src="../../assets/headers/java/tech-stack-light.svg" alt="Tech stack" width="100%"></picture></h2>

| Layer | Technology |
|---|---|
| Language and server | Java 17, Spring Boot 3.3 (web and Server-Sent Events) |
| Agents | LangChain4j 1.x (AI Services, tools, structured output) |
| Model | Qwen 2.5 through Ollama, fully local |
| Join QR | ZXing |
| Front ends | Plain HTML, CSS and JavaScript, no build step |
| Decks | A single-file HTML deck, and PowerPoint generated with pptxgenjs |

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/java/materials-dark.svg"><img src="../../assets/headers/java/materials-light.svg" alt="Materials" width="100%"></picture></h2>

- Slides (PowerPoint): [light edition](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/slides/One-Prompt-Many-Workers-Light.pptx) and [dark edition](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/slides/One-Prompt-Many-Workers.pptx)
- Slides (HTML): [`deck/index.html`](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/deck/index.html). Download it and open it in a browser. `F` goes fullscreen, `N` shows the presenter notes.
- The live build: [`live-build/`](https://github.com/Nevvyboi/OnePromptManyWorkers/tree/main/live-build), with its own [README](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/live-build/README.md) covering setup, the hotspot, limits and the fallback plan
- The minimal version of the pattern: [`demo-cli/`](https://github.com/Nevvyboi/OnePromptManyWorkers/tree/main/demo-cli)
- Speaker script: [`talk/SPEECH.md`](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/talk/SPEECH.md)
- Rehearsal guide: [`REHEARSAL.md`](https://github.com/Nevvyboi/OnePromptManyWorkers/blob/main/REHEARSAL.md)

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/headers/java/try-it-dark.svg"><img src="../../assets/headers/java/try-it-light.svg" alt="Try it" width="100%"></picture></h2>

The repo has a mock mode that needs no model, so you can see the whole experience in a minute:

```bash
git clone https://github.com/Nevvyboi/OnePromptManyWorkers
cd OnePromptManyWorkers/live-build
mvn spring-boot:run -Dspring-boot.run.arguments=--live.mock=true
```

For the real thing, `ollama pull qwen2.5:3b` and run it without the mock flag.
