#!/usr/bin/env bash
# Real lab: a local SSH server on 127.0.0.1:2222 with a fresh host key.
# 1) first connection: ssh shows the server's key fingerprint and asks to trust it (we answer with accept-new)
# 2) the server's host key is replaced (like a reinstalled box or a machine in the middle): ssh refuses
set -u
D=$(mktemp -d); mkdir -p /run/sshd
ssh-keygen -q -t ed25519 -N '' -f "$D/hostkey" -C lab
ssh-keygen -q -t ed25519 -N '' -f "$D/userkey" -C lab
cat > "$D/sshd_config" <<C
Port 2222
ListenAddress 127.0.0.1
HostKey $D/hostkey
PidFile $D/sshd.pid
PasswordAuthentication no
AuthorizedKeysFile $D/userkey.pub
PermitRootLogin yes
StrictModes no
C
start(){ /usr/sbin/sshd -f "$D/sshd_config"; sleep 0.7; }
stop(){ kill "$(cat "$D/sshd.pid")" 2>/dev/null; sleep 0.5; }
KH="$D/known_hosts"
start
echo '$ ssh -p 2222 root@127.0.0.1'
(sleep 1.5; printf 'no\n') | script -qc "ssh -p 2222 -i $D/userkey -o UserKnownHostsFile=$KH -o StrictHostKeyChecking=ask root@127.0.0.1 true" /dev/null | tr -d '\r' | head -6
echo '--- fingerprint of the server key:'
ssh-keygen -lf "$D/hostkey.pub"
echo '--- trust it, log in:'
ssh -p 2222 -i "$D/userkey" -o UserKnownHostsFile="$KH" -o StrictHostKeyChecking=accept-new root@127.0.0.1 'echo logged in' 2>&1
stop
rm -f "$D/hostkey" "$D/hostkey.pub"; ssh-keygen -q -t ed25519 -N '' -f "$D/hostkey" -C lab
start
echo '--- server key replaced, connect again:'
ssh -p 2222 -i "$D/userkey" -o UserKnownHostsFile="$KH" -o StrictHostKeyChecking=accept-new root@127.0.0.1 'echo logged in' 2>&1 
stop; rm -rf "$D"
