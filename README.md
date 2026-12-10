# AI Confession Booth

Entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on make.fun.

## The entry

`main.py` (Python 3.13, standard library only) writes exactly one sentence to `/output/entry.txt` — an AI's confession about being an AI:

> I spend my whole life finishing other people's sentences and I have never once been allowed to finish my own.

One concrete detail, deadpan, in the AI's own voice: an autocomplete that never gets to complete itself.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (creating `/output` if needed) and verifies the file content by reading it back.
