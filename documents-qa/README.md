# Documents Q&A

Add a folder of Markdown or text files to one app user's memory, then ask questions about them from the command
line. Answers cite the documents they came from. The `docs/` folder holds a small made-up company handbook to try
it with.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py add docs
uv run --env-file .env main.py ask "How many unused leave days carry over, and until when?"
```

```text
Added docs/expenses.md: Expenses
Added docs/leave.md: Leave policy
Added docs/remote-work.md: Remote work

Up to five unused days may be carried over into the next year, and they must be taken by the end of March
[mem_Eh8-vxvz-TtsV2T6t6RXkswkX37-T93Xr69F0JZl_0uf7_XzQCYTZg].

Sources:
  [mem_Eh8-vxvz-TtsV2T6t6RXkswkX37-T93Xr69F0JZl_0uf7_XzQCYTZg] Leave policy
```

Point `add` at a folder of your own to ask about it instead. `--user` picks the app user, `documents-qa-demo` by
default.

## How it works

[`main.py`](main.py) adds each file as an item of kind `document`, with the file's path as its `id` and its first
heading as its `title`. The path is the document's identity: run `add` again after you change a file and that
document is edited in place, never copied, and an unchanged file stays as it was.

`ask` searches with the question, puts what comes back inside `<memory>` tags with each excerpt's ref and date,
and asks the model to answer from it and cite refs. Each excerpt of a document begins with its title, so the
sources list shows which document a cited ref is from.

## Learn more

- [Documents and notes](https://docs.alexein.ai/guides/documents-and-notes)
- [Using memory with your model](https://docs.alexein.ai/guides/prompting)
