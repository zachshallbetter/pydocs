# Refresh the PYDocs extraction diagram

The [projection](../../../.github/projections/extraction-flow/projection.json) illustrates the documented flow in [Architecture](../../architecture.md). The Python API can return records directly, while the CLI writes JSON and `extract_json` returns a string. If the flow changes, update the projection alongside the architecture docs.

Render from the repository root with [GitHub Next Projections](https://github.com/githubnext/projections) 0.8.0. Review the local extractor before running it with `--trust`.

```sh
scratch=$(mktemp -d)
projections show -p extraction-flow --trust --theme dark --fit --max-width 680 --max-height 460 --png "$scratch/flow-dark.png"
mv "$scratch/flow-dark.png" docs/diagrams/extraction-flow/flow-dark.png
rmdir "$scratch"
```
