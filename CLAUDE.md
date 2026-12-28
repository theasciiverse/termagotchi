# Termagotchi (Asciiverse packaging)

Kaki's virtual pet (Rust, Termforge, MIT), packaged for the Asciiverse
catalog (id `termagotchi`, kind `game`, genre `simulation`). Not our code:
keep our changes small and separate, and list every one in PATCHES.md. The
sister of `termpire`, same author and engine: a fix here may be due there.

- `upstream` is github.com/KakiGit/Termagotchi (branch `main`, tags `v*`,
  which we never push); ours is branch `asciiverse`, `origin`
  github.com/theasciiverse/termagotchi.
- Git objects are SHA-256 here, as upstream's are: a SHA-1 clone or GitHub repo
  can't exchange commits with it (made with `hash_algorithm=sha256` in GitHub's
  API), and Actions need `actions/checkout@v7`.
- Build: `cargo build --release --locked`; test: `cargo test --locked`
  (without `--release`: three tests need the debug console of a debug build).
- Release: tag `v<version>+<date of upstream's last commit>-av.<n>`, push it.
- State is in `$XDG_STATE_HOME/termagotchi`. Scripted runs set a scratch
  `HOME` and `XDG_STATE_HOME` in the same command.
- To see later stages without waiting: `TERMAGOTCHI_DEBUG=1`, `F2`, then
  `stage elder`, `age 172790`, `health 1`, `help`.
- Preview: `asciiverse/record-preview.sh target/release/termagotchi`.
- Catalog drafts: `asciiverse/termagotchi.toml` and `.md`, copied to hub.
