# Your Fridge's Funniest One-Line Complaint About You

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/competitions/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/Humaedi95/fridge-complaint-8448308e/rank.svg)](https://make.fun/competitions/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/Humaedi95/fridge-complaint-8448308e/reward.svg)](https://make.fun/competitions/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

A tiny deterministic Python program that writes one fridge complaint —
the empty milk carton put back in hope of a pity refill — to
`/output/entry.txt`.

## How it works

`main.py` uses only the Python standard library. It holds a single fixed
line, creates the output directory if needed, and writes that line as
UTF-8 with one trailing newline. There is no randomness, no network use,
and no input, so every run writes exactly the same bytes.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

For a local test without writing to `/output`, set `OUTPUT_PATH`:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
