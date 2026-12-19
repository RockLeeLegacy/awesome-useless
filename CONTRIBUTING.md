# Your first contribution

Find the line that makes a ridiculous project work. One good observation is a useful pull request. Write in English and keep the joke about the software.

## Pick a task

- **Five minutes** · Open [the source desk](data/review.md). Check whether the entry point points to working code. Replace a directory link with a permalink to a relevant line. Press Y on GitHub to pin a file to its commit.
- **Documentation** · Try the [quick start](README.md#the-committee-of-thirteen) with 14. Report the first unclear step with your OS and Python version.
- **Research** · Resolve one license discrepancy or propose a replacement for a [flagged candidate](data/audit.md). Include links to primary evidence.
- **New project** · [Use the suggestion form](https://github.com/RockLeeLegacy/awesome-useless/issues/new?template=suggest-project.md). Look for deliberate absurdity. Being broken or abandoned is insufficient.

## Send a change

Edit a Markdown file on GitHub using the pencil icon, propose a change in your fork and open a pull request against main. Describe what you checked and what remains uncertain. For example, “The [parity check](https://github.com/blakek/cannot-even/blob/01ce86f3b559f88305faa143a918e51b415b6bf0/index.js#L2) throws on even input. I read the source without running it.”

For dataset edits, change [projects.json](data/projects.json), update the README entry and source desk, then regenerate the ledger. Keep missing facts null. Record stars and forks with a UTC observation date. Never run upstream installers for an audit.

```sh
python3 scripts/research.py
python3 scripts/research.py --check
python3 -m unittest discover -s tests -v
```

## Review and ranking

Apply the [completion gate](data/audit.md) before marking a project verified. Record source and license links, direct runtime dependencies, maintenance, author attribution, reuse decision and separate MCP and skill ideas. Check the actual license text and conflicting declarations. No upstream code or media belongs in this collection.

Score each dimension from 1 to 10. Uselessness carries 50%, creativity and absurdity 15% each, overengineering 10%, popularity and MCP potential 5% each. Break ties by uselessness then absurdity. Explain subjective choices in the PR. Only publish a final ranking after all 50 qualify.

Submit original material under the repository's [CC0 dedication](LICENSE).

Run `python3 scripts/ranking.py` to calculate the table. The script checks completeness. Reviewers still need to assess the evidence.
