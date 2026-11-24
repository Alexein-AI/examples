# Facts over time

A scripted walkthrough of what memory does when things change. Alice moves city twice in two years. Memory keeps
every value with the day it was said, takes back a fact she says is wrong, and lets go of a note when it expires.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)

## Run it

```bash
cp .env.example .env        # then put your key in .env
uv run --env-file .env main.py
```

It takes a few minutes, most of it waiting for memory to learn facts from what Alice said.

```text
== 1. Alice says where she lives, three times over two years

  2024-11-24  I live in Berlin now, I started at Initech this week.
  2026-01-28  I just moved to Lisbon for the new job at Acme.
  2026-10-10  We moved to Porto last month, the new flat is great.

Searchable now. Waiting for the facts to be learned (usually under a few minutes)...

== 2. Search: every value as stated, dated, newest first

- Alice Chen · home city: Porto [said 2026-10-10]; Lisbon [said 2026-01-28]; Berlin [said 2024-11-24]
- (happened 2026-09, said 2026-10-10) Alice Chen moved to Porto.
- 2024-11-24: I live in Berlin now, I started at Initech this week.
...

== 3. Alice's story: what memory learned about her, oldest first

  [2024-11-24] Alice Chen lives in Berlin.
  [2024-11-24] Alice Chen started at Initech in the week of 24 Nov 2024.
  [2026-01-28] Alice Chen moved to Lisbon.
  [2026-01-28] Alice Chen has a new job at Acme.
  [2026-09] Alice Chen moved to Porto.

== 4. Correct: Alice says "I never worked at Initech, that was my sister"

  Taking back: [2024-11-24] Alice Chen started at Initech in the week of 24 Nov 2024.

- Alice Chen never worked at Initech. Her sister did. [said 2026-11-24]
- Alice Chen · job: works at Acme [said 2026-01-28]
...

== 5. Expiry: a note that is true for half a minute

  Added, expiring at 12:55:03 UTC. Status: stored
  12:55:08 UTC. Status: unknown, versions say: expired

Erased facts-demo-alice, so the next run starts fresh.
```

## How it works

[`main.py`](main.py) runs five steps against one app user, `facts-demo-alice`, and erases it at the end.

1. **Add, dated.** Each message carries `at`, the day it was said. It is searchable at once. `status` says when an
   item is `processed`, which means facts have been learned from it.
2. **Values as stated.** A search's known line lists every home city Alice named, newest first, each with its
   date. Memory does not decide which value replaced which: the model reading it has the dates.
3. **One subject's story.** `subject("Alice Chen")` returns what memory learned about her, oldest first.
4. **Correct.** `correct(ref, replacement=...)` takes one wrong fact back for good, and saves what is true instead
   as a note. What Alice said is kept: only the fact learned from it goes.
5. **Expire.** A note added with `expires` is returned until that time. From then on no read returns it,
   `status` answers `unknown`, and `versions` answers `expired`.

## Learn more

- [Values & history](https://docs.alexein.ai/concepts/values-and-history)
- [Corrections](https://docs.alexein.ai/concepts/corrections)
- [Expiry](https://docs.alexein.ai/concepts/expiry)
- [Facts & timing](https://docs.alexein.ai/concepts/facts)
