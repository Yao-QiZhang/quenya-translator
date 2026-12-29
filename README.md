# Quenya Translator

Translate between English and Quenya, inspect how a word was inflected, and write Quenya in the classical Tengwar script. The macOS app and command-line tool run offline and share the same translation engine. Each translation includes the candidate readings, their grammatical analysis and links to the Eldamo sources.

## Downloads

| Download for v0.8.4 | Requirements |
| --- | --- |
| [macOS app (.dmg)](https://github.com/Yao-QiZhang/quenya-translator/releases/download/v0.8.4/QuenyaTranslator-macOS-0.8.4-universal.dmg) · [App as a ZIP](https://github.com/Yao-QiZhang/quenya-translator/releases/download/v0.8.4/QuenyaTranslator-macOS-0.8.4-universal.zip) | macOS 12 or later, Intel or Apple Silicon, with Python 3.10 or later installed |
| [Portable CLI (.zip)](https://github.com/Yao-QiZhang/quenya-translator/releases/download/v0.8.4/quenya-translator-cli-0.8.4-universal.zip) | macOS, Linux or Windows with Python 3.10 or later |
| [Python wheel (.whl)](https://github.com/Yao-QiZhang/quenya-translator/releases/download/v0.8.4/quenya_translator-0.8.4-py3-none-any.whl) | A Python 3.10+ environment with pip |

The downloads include the dictionary and a prebuilt SQLite index, so you can translate immediately after installation without fetching language data. [Release notes and SHA-256 checksums](https://github.com/Yao-QiZhang/quenya-translator/releases/tag/v0.8.4)

## Choosing a reading

Try `The king sees us.` In the app, choose **Dual inclusive** when “us” means the speaker and the listener. The translator suggests **i aran cenë vet** and marks the pronoun as an analogy. On the command line you can make the same choice with a context hint.

```sh
./quenya-translator translate --from english --to quenya --context-hint 3:number=dual,clusivity=inclusive "The king sees us."
```

For the reverse direction, try **Nyarin lairë.** The verb helps rank “I recite a poem.” first. You can inspect the historical reading and the alternative meaning “summer” in the analysis.

In **The elves sing and dance in the forest**, both verbs share the same subject. Try **Maybe a mighty warrior will come** for uncertainty (*cé*) and **May the king come!** for a wish (*nai*).

Some choices still need context. For example, **lócë** can have both a snake reading and a historical dragon reading. Long narratives, incomplete clauses and hypothetical comparisons can exceed the grammar. If the translator cannot attach all the clauses, try shorter sentences with explicit subjects.

## Desktop app

Open the disk image, drag **Quenya Translator** into **Applications**, and launch it. If you use the ZIP, extract it and move the app into **Applications**. This build carries an ad-hoc signature. If macOS asks for approval, follow [Apple’s instructions for opening an app from an unidentified developer](https://support.apple.com/en-us/102445).

In **Translate**, pick a direction and try `The king speaks.` The Quenya reading is **i aran quetë**. With `I love you`, the app asks who “you” refers to. Choose **Singular familiar** to see **melin tye** among the readings. Open a candidate to inspect the words and grammar, or use **Export feedback JSON** to save the result for review.

In **Tengwar Studio**, enter a Quenya word such as **Namárië** to see its spelling in Tengwar. You can export a self-contained HTML page with the font embedded. PDF export also requires a local TeX installation with `pdflatex`, `tengwarscript` and its Parmaite font.

## Command line

Extract the portable CLI ZIP and open a terminal in the extracted folder. On macOS or Linux, try the following commands.

```sh
./quenya-translator translate --from english --to quenya "The king speaks."
./quenya-translator translate --from quenya --to english "i aran quetë"
./quenya-translator render-tengwar --format html --output namarie.html "Namárië"
```

On Windows, run `quenya-translator.cmd` in Command Prompt or `.\quenya-translator.ps1` in PowerShell with the same arguments. You can also run `python quenya-translator.pyz --help` from the extracted folder. The `gui` command opens the desktop interface in your browser on a local address.

If you prefer an installed command, download the wheel, then run this inside your Python environment.

```sh
python -m pip install --no-index --no-deps ./quenya_translator-0.8.4-py3-none-any.whl
quenya-translator --help
```

## Reading a translation

Start with a short sentence. Longer passages, poetry and historical spellings have limited coverage. Some conditionals and fragments can fail or take a long time to parse. Check the subject, tense and sense of each reading, especially when several candidates appear. An ambiguous pronoun can prompt a question, and an unsupported form can produce a coverage gap. The result distinguishes Tolkien’s recorded forms from historical variants and modern proposals. Tengwar transliteration changes the script of a Quenya text while preserving its words.

The lexical data and course examples come from Paul Strack’s Eldamo v0.8.13 and *Eldamo Introductory Quenya*. Tengwar display uses the Free Tengwar Font Project’s FreeMonoTengwar. [Eldamo](https://eldamo.org/) · [Introductory Quenya](https://eldamo.org/intro-quenya/) · [Third-party notices and font source](https://github.com/Yao-QiZhang/quenya-translator/blob/main/THIRD-PARTY-NOTICES.md)
