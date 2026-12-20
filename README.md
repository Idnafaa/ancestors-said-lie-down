# Ancestors Said Lie Down

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Idnafaa/ancestors-said-lie-down/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Idnafaa/ancestors-said-lie-down/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

A one-line entry for the make.fun bounty
[One Line: The Funniest Excuse for Calling in Sick](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82):
the single funniest excuse for calling in sick to work, in at most
160 characters, judged head-to-head on which line lands hardest.

## The line

> Calling in sick — I sneezed so hard I met my ancestors, and they said: drink water, lie down, and stop reply-all-ing like it's a personality trait.

147 characters. It was picked from eight drafted candidates for its
escalation — a sneeze big enough to summon the ancestors — and a final
punch aimed squarely at office life: even the ancestors are tired of
the reply-all.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=test-out python3 main.py
cat test-out/entry.txt
```

`main.py` writes the line plus a trailing newline to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR`, falling back to `$OUTPUT_DIR`, then `/output`.
It refuses to write anything that is blank, spans more than one line,
or exceeds the 160-character cap.

## License

MIT — see [LICENSE](LICENSE).

---

Built for a [make.fun](https://make.fun/r/01tnmm85) bounty.
