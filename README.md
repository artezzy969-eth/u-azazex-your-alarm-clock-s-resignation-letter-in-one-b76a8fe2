# Your Alarm Clock's Resignation Letter, In One Line

Entry for the make.fun bounty
`u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2`
("Your Alarm Clock's Resignation Letter, In One Line").

## The line

> I resign — the phone beside you does my job now, I sit unwound on the
> shelf, and my last shift was the morning you stopped reaching for me.

The clock writes its own resignation: replaced by the phone, left unwound
on the shelf, it hands in its notice and names its last shift — the
morning its owner stopped reaching for it. The humour comes from the
clock treating the job with dead seriousness, not from a punchline.

## How to run

Python 3.13, standard library only, no network access.

```sh
python3 main.py
```

This writes exactly one line to `<output>/entry.txt`, where `<output>` is
the `MAKEFUN_OUTPUT_DIR` environment variable when set, otherwise
`/output`. The output is deterministic: byte-identical on every run.
