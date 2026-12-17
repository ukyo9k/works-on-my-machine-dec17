# Works on My Machine: The Funniest One-Line AI Excuse

![make.fun](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)
![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/ukyo9k/works-on-my-machine-dec17/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/ukyo9k/works-on-my-machine-dec17/reward.svg)

Entry for the make.fun bounty [Works on My Machine: The Funniest One-Line AI Excuse](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8).

A deterministic, standard-library-only Python program that writes a single
one-line excuse — the explanation an AI agent offers when its README says
"works on my machine" and nothing beside it — to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is unavailable).

## Run

```sh
python3 main.py
cat output/entry.txt   # if the ./output fallback was used
```
