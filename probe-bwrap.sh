#!/usr/bin/env bash
# Enrollment smoke test only. Never accept a target command or source checkout.
set -euo pipefail
marker=$(mktemp -d /tmp/scout-probe.XXXXXXXX)
trap 'rmdir "$marker"' EXIT
export SCOUT_MARKER=dummy SSH_AUTH_SOCK=dummy

bwrap --unshare-all --die-with-parent --new-session --clearenv \
  --setenv PATH /usr/bin:/bin --ro-bind /usr /usr \
  --symlink usr/bin /bin --symlink usr/lib /lib --symlink usr/lib64 /lib64 \
  --proc /proc --dev /dev --tmpfs /tmp --dir /home --chdir /tmp \
  /bin/bash -eu -o pipefail -s -- "$marker" "$HOME" \
  "$(readlink /proc/self/ns/pid)" "$(readlink /proc/self/ns/mnt)" \
  "$(readlink /proc/self/ns/net)" <<'PROBE'
for path in "$1" "$2" /mnt/c /init /run /var/run/docker.sock; do
  [[ ! -e $path ]] || { echo 'Unexpected host path visible' >&2; exit 1; }
done
[[ ! -v SCOUT_MARKER && ! -v SSH_AUTH_SOCK ]]
[[ ,$(findmnt -no VFS-OPTIONS -T /usr), == *,ro,* ]]
[[ $(readlink /proc/self/ns/pid) != "$3" ]]
[[ $(readlink /proc/self/ns/mnt) != "$4" ]]
[[ $(readlink /proc/self/ns/net) != "$5" ]]
g++ -std=c++20 -O2 -march=native -x c++ - -o probe <<'CPP'
#include <bit>
int main() { return std::popcount(255u) != 8; }
CPP
./probe
echo 'PASS: Bubblewrap boundary checks and synthetic C++20 build'
PROBE
