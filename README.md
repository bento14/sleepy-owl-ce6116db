# Brewed to Perfection: A Sleepy Owl Barista's First Latte Art

![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![make.fun](https://img.shields.io/badge/make.fun-bounty-orange)
![Image](https://img.shields.io/badge/entry-1024x1024-purple)

Entry for the make.fun bounty
`u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db`:
one picture of a tiny, sleepy owl barista pouring steamed milk into a
ceramic mug to reveal a hilariously crooked heart, judged head-to-head
on character charm, comedic timing and visual clarity.

## The picture

A tiny owl in a sage cafe apron, one eyelid half-shut, feathers ruffled,
leans its whole round body into the pour. The oversized terracotta mug
in the foreground shows flat foam latte art: a heart with one enormous
lobe, one shriveled lobe and a tilted point, a drip escaping over the
rim, and a question-mark curl of steam. Sunrise glows through a round
window behind; the background stays uncluttered so owl, pour and crooked
heart read at a glance.

Four variants were generated and compared head-to-head against the
judge's criteria (subject, charm, crooked-heart gag, clarity, craft):
a rich gouache version lost because its heart was too perfect to be
funny; a raised 3D foam heart lost because it was not latte art; the
first flat-heart edit lost on contrast. The shipped image is the
high-contrast lopsided-heart edit.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.png (1024x1024 JPEG, <= 1 MiB)
```

`main.py` verifies the gate contract (JPEG magic, 1024x1024 dimensions
from the SOF marker, 1 MiB cap) before writing the shipped asset
`owl-latte.jpg` to `/output/entry.png`.

## License

MIT — see `LICENSE`.
