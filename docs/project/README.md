# docs/project

DON'T EDIT THE MARKDOWN FILES here

The published group-project checkpoint pages, served at `/project/`.

- **`index.html`: can edit by hand.** It is the hand-written `/project/` index and is committed. Keep its due dates in step with `_data/schedule.csv`.
- **`<slug>.md`: do not edit.** These are generated from `project/NN-slug.md` at the repo root by `project/build-project-data.py`, which deletes and rewrites them on every run (the Pages workflow runs it on each deploy). They are gitignored, so hand edits are lost. Instead, edit the source in `project/` and rerun:

```bash
python3 project/build-project-data.py
```

See [`project/README.md`](../../project/README.md) for the checkpoint frontmatter format.
