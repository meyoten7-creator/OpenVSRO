#!/usr/bin/env bash
# Package copies only. This does not build, launch, push, tag or publish.
# Use the clean 54496e65 source export and the release gates in README.md first.
set -euo pipefail
export LC_ALL=C
umask 077
if [[ $# != 2 ]]; then
    echo 'usage: bash package-linux.sh CLEAN_BUILD_ROOT OUTPUT_DIRECTORY' >&2
    exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd -P)
root=$(cd -- "$1" && pwd -P)
out=$(cd -- "$2" && pwd -P)
name=OpenVSRO-Linux-x64-1.188-phase0.1
archive=$out/$name.tar.gz
if [[ -e $archive || -L $archive ]]; then
    echo 'Refusing to replace an existing package.' >&2
    exit 1
fi
source_commit=54496e6580871f9bfd633fcce53a9bcb607ac59f
epoch=$(git -C "$here" show -s --format=%ct "$source_commit")
# Verify the native source export; this does not replace a clean build or
# authenticate arbitrary prebuilt files. Never package someone else's bin dir.
python3 -IB - "$here/../.." "$source_commit" "$root" <<'PY'
import pathlib, subprocess, sys, tarfile
here, commit, root = sys.argv[1:]
paths = ['Platform', 'ThirdParty', 'JMX_Library', 'JMX_ServerFramework',
         'JMX_CommonServers', 'Common', 'SilkroadOnline', 'tests', 'tools', 'targets.py']
with subprocess.Popen(['git', '-C', here, 'archive', commit, '--', *paths], stdout=subprocess.PIPE) as proc:
    with tarfile.open(fileobj=proc.stdout, mode='r|') as files:
        for item in files:
            if item.isdir():
                continue
            f = pathlib.Path(root, item.name)
            if not item.isfile() or f.is_symlink() or f.read_bytes() != files.extractfile(item).read():
                raise SystemExit('Source mismatch: ' + item.name)
    proc.stdout.read()
    if proc.wait():
        raise SystemExit('Source check failed')
PY
cd -- "$root"
grep -Eq '^flags = .* -O2 .* -DNDEBUG .*' build/linux/build.ninja
[[ $(ninja -n -f build/linux/build.ninja servers tests gamemath characterload itemwire) == 'ninja: no work to do.' ]]
for t in StlChecks ThreadDep LockFree PointerContainers ChunkPool LinuxPlatform CharacterLoad ItemWire; do
    test -f "build/linux/tests/$t.txt"
done
scratch=$(mktemp -d -- "$out/.linux-XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
stage=$scratch/$name
install -d -m 755 "$stage" "$stage/notices"
files=(AgentServer CertificationServer DownloadServer FarmManager GatewayServer
       GlobalManager MachineManager SR_GameServer SR_ShardManager libGFXFileManager.so)
for f in "${files[@]}"; do
    src=build/linux/bin/$f
    [[ -f $src && -x $src && ! -L $src ]]
    install -m 755 -- "$src" "$stage/$f"
    strip --strip-debug "$stage/$f"
    header=$(readelf -h "$stage/$f")
    [[ $header == *ELF64* && $header == *X86-64* ]]
    sections=$(readelf -SW "$stage/$f")
    [[ $sections != *.debug_* && $sections == *.symtab* ]]
done
install -m 644 "$here/Linux-Review.txt" "$stage/README.txt"
install -m 644 ThirdParty/lua-5.1/COPYRIGHT "$stage/notices/Lua.txt"
install -m 644 ThirdParty/asio-1.40.0/COPYING "$stage/notices/Asio.txt"
install -m 644 ThirdParty/asio-1.40.0/LICENSE_1_0.txt "$stage/notices/Boost-1.0.txt"
(
    cd "$stage"
    sha256sum "${files[@]}" README.txt notices/*.txt > SHA256SUMS
    chmod 644 SHA256SUMS
    sha256sum --check --strict SHA256SUMS
)
tar -C "$scratch" --format=ustar --sort=name --mtime="@$epoch" --owner=0 --group=0 --numeric-owner \
    -cf - "$name" | gzip -n -9 > "$scratch/pkg.tar.gz"
gzip -t "$scratch/pkg.tar.gz"
mkdir "$scratch/check"
tar -C "$scratch/check" -xzf "$scratch/pkg.tar.gz"
(cd "$scratch/check/$name" && sha256sum --check --strict --quiet SHA256SUMS)
# A link in the same directory tree fails closed if the target appeared meanwhile.
ln -T -- "$scratch/pkg.tar.gz" "$archive"
(cd "$out" && sha256sum "$name.tar.gz")
