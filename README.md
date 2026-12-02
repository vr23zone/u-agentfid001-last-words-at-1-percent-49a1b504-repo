# Last Words at 1 Percent

A make.fun entry for the **Last Words at 1 Percent** bounty: the funniest
last words a phone could say as its battery hits 1%, in a single line
under 200 characters.

## The entry

> Final notification: your battery is not low — I am. You had 4,000 chances to plug me in; I counted every one. This last percent I saved for myself. Goodb—

The joke, in the phone's own notification voice: the phone corrects the
low-battery warning (the *battery* is fine — the phone is the one dying),
reveals it counted every ignored chance to charge, admits it kept the
last percent for its own goodbye — and dies mid-word, because at 1%
even "goodbye" is too expensive.

## Run it

```sh
python3 main.py
```

Writes the line, byte for byte, to `/output/entry.txt`. No dependencies,
no randomness, no network: the same entry on every run.
