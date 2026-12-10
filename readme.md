# copilot-open-source-week-helper

A tiny, dependency-free Python CLI written with **GitHub Copilot** (Copilot Free) for the MLH **Global Hack Week: Open Source Week** (Dec 4–10, 2026) challenge *"Use GitHub Copilot to complete any of this week's challenges"*.

Copilot chat conversation (code generated in one prompt, copied as-is): https://github.com/copilot/c/797841c8-ce0d-4e78-8c25-5eba23b9fa27

## What it does

`oss_helper.py` uses only the Python standard library (`argparse`):

| Command | Output |
| --- | --- |
| `python3 oss_helper.py steps` | Checklist for making a first open-source contribution |
| `python3 oss_helper.py branch <slug>` | Git commands to sync a fork and create a feature branch |
| `python3 oss_helper.py pr-title <summary>` | A Conventional Commits style pull-request title |

## Example

```bash
$ python3 oss_helper.py branch copilot-helper
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
git checkout -b feature/copilot-helper

$ python3 oss_helper.py pr-title add a helper cli for first contributions
feat: add a helper cli for first contributions
```

## How Copilot was used

1. Asked GitHub Copilot on github.com for a single-file, stdlib-only CLI with the three subcommands above.
2. Copilot returned the whole `oss_helper.py` file; it was added to this repository unchanged.
3. Ran the three subcommands to check the output and fixed nothing — the generated code worked as written.

Built for MLH Global Hack Week: Open Source Week — see the "Build a Mini App / share your build" discussion in this repository's Discussions tab.
