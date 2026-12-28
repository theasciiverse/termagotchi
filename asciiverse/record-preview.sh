#!/bin/sh
# Records the 100x30 catalog preview, asciiverse/termagotchi.cast
# (hub/RECORDING.md): an egg hatches, eats, plays Catch the Stars, dresses up
# and goes to sleep, all played by asciiverse/drive.py. asciinema records a
# tmux pane (own socket, no status line, no user config) that drive.py reads
# and plays into. The frame cap and castthin.py keep the file small. Needs
# asciinema 3 and tmux.
#   asciiverse/record-preview.sh target/release/termagotchi [out.cast]
set -eu
binary=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
out=${2:-$here/termagotchi.cast}
home=$(mktemp -d)
sock=avrec$$
trap 'tmux -L $sock kill-server 2>/dev/null; rm -rf "$home"' EXIT
mkdir "$home/bin" && cp "$binary" "$home/bin/termagotchi"
cd "$home"  # nothing in the recording names a local path
export HOME="$home" XDG_STATE_HOME="$home/state" PATH="$home/bin:$PATH" \
  USER=player LOGNAME=player TERM=xterm-256color COLORTERM=truecolor LANG=C.UTF-8
start() {
  tmux -L "$sock" -f /dev/null new-session -d -s rec -x 100 -y 30 "termagotchi" \
    \; set -g status off \; set -g escape-time 0 \; set -ga terminal-overrides ",*:Tc"
}
TERMAGOTCHI_DEBUG=1 start
python3 -I "$here/drive.py" "$sock" rec setup
tmux -L "$sock" kill-server 2>/dev/null || true
sleep 0.5
TERMAGOTCHI_FPS=12 start
sleep 1
(sleep 1
 python3 -I "$here/drive.py" "$sock" rec play
 tmux -L "$sock" kill-server) &
drive=$!
asciinema rec --headless --overwrite -q --window-size 100x30 --idle-time-limit 2 \
  --capture-env "TERM,COLORTERM,LANG" --title "Termagotchi" \
  --command "tmux -L $sock attach -t rec" "$home/raw.cast" || true
wait "$drive" || true
python3 -I "$here/castthin.py" "$home/raw.cast" "$out"
