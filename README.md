# 易 · Changes v1.0 — AI I Ching Divination Model

> *The essential of the essence is the key to the understanding of all mysteries.*
> 玄之又玄，众妙之门。 — *Tao Te Ching*, Laozi

**Changes v1.0** is an AI I Ching divination model built on ChatGPT-4o. It casts and interprets hexagrams using **Plum Blossom Numerology Divination (PBND, 梅花易数)**. The model is the "mind" of the art installation *"Changes" v1.0 AI Robot*, which is part of the art project **"Changes: Is AI the Truth of Fate or the Joke?"** by artist Bai Liu.

The project was Bai Liu's graduation project for the **MA Graphic Design degree at the University of Edinburgh (Edinburgh College of Art), 2024**.

📌 **First published at:** https://www.2024.graduateshow.eca.ed.ac.uk/portfolio/bai-boyce-liu

---

## Concept

Liu's project draws on Philip K. Dick's *Do Androids Dream of Electric Sheep?* and on ancient Chinese arithmancy. It pairs the ancient practice of I Ching divination with the predictive power of AI. Visitors make wishes to an "AI god" and receive a divination. Through this ritual they are invited to reflect on how absurd it is to hand human destiny over to machines, and where that might lead.

The project asks whether human destiny is a chaotic system that collapses into a fixed outcome once it is observed. As AI becomes better at simulating and predicting human behaviour, could it become a modern oracle?

## Why the I Ching and AI?

- **Both rest on binary logic.** A yin (broken) line is 0 and a yang (unbroken) line is 1. Six lines form one of 64 hexagrams, which matches a 6-bit binary number (0–63).
- **Experimental check.** Liu wrote a Java program that encodes binary data as hexagrams (in the same way as Base64; yang = 1, yin = 0, most significant bit at the top; Unicode U+4DC0–U+4DFF). It shows that hexagrams and binary data convert into each other directly.
- **User research.** From June to July 2024 Liu ran two rounds of questionnaires in China and the UK and held in-depth interviews with 20 participants. About 55% of respondents had some experience with divination.

## Choosing a Divination Method

Liu wrote a probability simulator for each of the three main ways to cast a hexagram and compared them over 220 runs each:

| Method | Simulation result | Verdict |
| --- | --- | --- |
| Coin tossing (three coins) | Some hexagrams appear in clusters; pseudo-random | ✗ Not fair enough |
| Yarrow stalks (50 stalks) | Yang lines are clearly more likely than yin lines | ✗ Asymmetric |
| **Plum Blossom Numerology (PBND)** | "Lucky / Ordinary / Unlucky" close to 1 : 1 : 1 | ✓ **Selected** |

## How the Model Was Built

1. Liu chose ChatGPT-4o as the base model and PBND as the divination school it would learn.
2. Liu uploaded a Python PBND program so the model could learn how hexagrams are cast, the rules for forming them, and how to read the results.
3. Liu wrote role prompts that set the model up as the I Ching master "Changes v1.0".
4. Liu uploaded a large body of documents, materials and books on PBND for interpreting hexagrams.
5. By July 2024 the model had studied more than 9,800 classic texts on East Asian I Ching divination and related occult and religious writings, in several languages including Chinese, English, Japanese, Korean and Thai.

**v1.0 training ended on 10 August 2024.**

## Project Outcomes

- "Changes" v1.0 AI Robot art installation × 1
- Accordion-folded brochure (installation manual and project introduction) × 1
- Illustrations × 2, posters × 6, commemorative / wishing coins × 2
- Questionnaire and data visualisation × 1

## Video Demo and More

For a video demo of the Changes v1.0 core AI divination model, and more detail on the project's design and development, read the full article here:
👉 https://www.behance.net/gallery/259338587/Changes-Is-AI-the-Truth-of-Fate-or-the-Joke

## Disclaimer

This is an art and speculative-design project. Its divinations are for entertainment and reflection only and are not a basis for life, medical, legal or financial decisions.

## License

This project is fully open source and released under the [MIT License](LICENSE).

© 2024 Bai Liu
