# Archivo del discurso

A searchable archive of what the five main candidates said in public before Spain's general election of 29 November 2026. Every quote links to the second it was said.

[Open the archive](https://gerritsxd.com/discurso/) (in Spanish) | [README en español](README.es.md)

![The home page of the archive, with a search box and links to search, ask, analyse and play](docs/home.jpg)

## Why

Political speech mostly reaches people as a 20-second clip or a headline. Hardly anyone transcribes the rallies, the radio interviews at eight in the morning or the whole press conference. This archive keeps the full text, so anyone can check what was said.

## What you can do with it

It holds 215 recordings from 1 September to 9 November 2026. That is about 140 hours of audio, and in 47 of them a candidate is speaking. The candidates are Santiago Abascal, Ada Colau, Alberto Núñez Feijóo, Irene Montero and Pedro Sánchez.

- Search every word and see who said it, when, and the question that came before it.
- Read whole transcripts with the name of each speaker.
- List each candidate's promises, figures, attacks and positions, each with its quote and source.
- Ask a question and get a short answer made only from quotes in the archive.
- Guess who said five real sentences a day.
- Use the data. There is one JSON file per recording in [`data/items`](data/items), and a read-only API.

## How it works

1. A server looks for new recordings on the channels of the parties and the government, public television, radio stations and parliament.
2. My PC downloads the audio. Whisper large-v3 writes down the words, and pyannote marks where each voice starts and stops.
3. The program compares each voice with voiceprints of the candidates. It adds a name only when the match is clear. Everyone else is an "unidentified speaker".
4. The text goes into SQLite with full-text search, a static website and a small API.
5. A language model (DeepSeek) picks out promises, figures, attacks and positions. The code throws away any statement whose quote isn't in the transcript word for word. It kept 9,864 statements and threw away 80.

All the language model work so far cost $3.75.

## How good it is

**The words.** I compared one government statement with its official text, and 11.4% of the words differ. The official text is edited, so the real error is lower. One recording is a small test.

**The names.** Claude checked a random sample of 102 turns by reading each one in context. 95 were right, 5 were right but had a few words from another voice at one end, and 2 couldn't be decided. None had the wrong person. Nobody has checked them by listening yet. The method and its limits are in [eval/ATTRIBUTION.md](eval/ATTRIBUTION.md).

The first version accepted a match from 0.55 similarity, and it gave two other voices at rallies Ada Colau's name. The limit is now 0.65, and the best match has to beat the second best by 0.10.

**The coverage.** From 5 to 26 October the archive has 80 of the 86 appearances I know about. From 27 October to 9 November it has at most 39 of 76. It ends there, so the last weeks of the campaign and the debates are missing.

## Rules

- The archive publishes text, times and links to the source. It never publishes audio or video.
- Every candidate gets the same treatment, in alphabetical order and without party colours.
- The website has no cookies and no analytics.
- Voiceprints are biometric data, so they stay private.

## Run it

[docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) explains how to run each part, and [ARCHITECTURE.md](ARCHITECTURE.md) explains why it is built this way. You need a PC with an NVIDIA card for the transcription.

I built this with Claude Code.

## Licence

The code is [MIT](LICENSE). The transcripts and the data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The recordings belong to the people who made them.
