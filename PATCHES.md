# Changes from upstream

This is the Asciiverse packaging of
[Termagotchi](https://github.com/KakiGit/Termagotchi) by Kaki, a virtual pet
in Rust on the Termforge engine (MIT, `LICENSE`). Upstream is the `upstream`
remote; this build is `main` at 3e2506e (December 23, 2026), five commits
after v1.1.0: the Star Signs, the farewell and the wandering walks came in
there. The `asciiverse` branch carries the changes below, so that updates
merge easily. Rules, pets, drawings and texts are upstream's.

## Code

- **Text cells by default** (`src/main.rs`): the engine picks the GPU and
  Kitty graphics by itself where it finds them. Here the game starts with half
  blocks from the CPU, the same in every terminal, over ssh and in tmux. The
  engine's own variables (`TERMFORGE_GPU`, `TERMFORGE_RESOLUTION`,
  `TERMFORGE_GRAPHICS`) still choose the others.
- **State folder** (`src/store.rs`): the save, its backup, the shell style and
  the `models` folder are in `$XDG_STATE_HOME/termagotchi` (default
  `~/.local/state/termagotchi`; Windows `%LOCALAPPDATA%\termagotchi`) instead
  of the data folder. A pet in the old place moves over once, with
  everything beside it. `--save` and `TERMAGOTCHI_SAVE` work as before.
- **Session log** (`src/log.rs`, new; `src/app.rs`): `LOG_LEVEL=info
  termagotchi 2>termagotchi.log` has the game's messages and what the Journal
  hands out; `debug` adds keys.
- **Frame cap** (`src/app.rs`): `TERMAGOTCHI_FPS=10` sends fewer frames, for
  slow connections and for recordings.

- **Gentler words** (`src/game/mod.rs`, `src/game/journal.rs`, `src/ui/mod.rs`,
  `README.md`): small children play this. "Neglect" is "Needed care" and
  "care mistakes" are "missed care"; a pet that dies uncared for "needed more
  care, and has passed away". The rules and the save file are the same.

## Packaging

- Upstream's workflows are removed on this branch (its release workflow starts
  on tags like ours).
- `.github/workflows/asciiverse-release.yml` (new): av archives for Linux
  (static), macOS and Windows, on x86-64 and ARM64, plus SHA256SUMS, on a
  `*-av.*` tag.
- `.github/workflows/asciiverse-smoke.yml`, `asciiverse/smoke-local.py` (new):
  hub's smoke test against this repo's own release, for the time before the
  title is in the public catalog.
- `asciiverse/record-preview.sh`, `asciiverse/drive.py`,
  `asciiverse/castthin.py` (new): the catalog preview.
- `asciiverse/termagotchi.toml`, `.md`, `.cast` (new): the catalog manifest,
  store page and preview.
- `README.md`: the save's place and the defaults above.
- `CLAUDE.md`, `PATCHES.md`, `UPSTREAM.md` (new): notes.
