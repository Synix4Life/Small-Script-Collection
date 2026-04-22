#!/bin/bash

# ---------- FUNCTIONS ---------- #

display_help() {
	echo
	echo "Usage: $(basename "$0") [options]"
	echo
	echo "Required:"
	echo "	username"
	echo "	host"
	echo 
	echo
	echo "Options:"
	echo "	--help			Show help"
	echo "	--v/ --version		Show version"
    echo "	-u username		SSH Username"
	echo "	-l host		        SSH server hostname or IP"
	echo "	-k key                  Path to private key (default: ~/.ssh/id_rsa"	
    echo "	-new			Generate a new SSH key-pair using ssh-keygen"
	echo
	exit 0
}

display_version() {
	echo "$(basename "$0") on version 3.0.0 (Unix- only)"
    echo "  MIT License: Copyright (c) 2024-2025 Synix"
	exit 0
}

# ---------- VARIABLES ---------- #

new=0
username=""
host=""
keyfile=""
key=0

# ---------- ARGUMENT PROCESSING ---------- #

while [[ $# -gt 0 ]]; do
	case "$1" in
	--help)
        	display_help
            	;;
        --v | --version)
		display_version
		;;
	-new)
		new=1
		;;
	-u)
		shift
		username="$1"
		;;
	-l)
		shift
		link="$1"
		;;
	-k)
        key=1
		shift
		keyfile="$1"
		;;
	*)
		echo "Unknown argument!"
		exit 1
	esac
    shift
done

# ---------- VALIDATION ---------- #

if [[ -z "$host" || -z "$username" ]]; then
	echo "Username and link required!"
	exit 1
fi

# Ensure openssh-client exists
if ! dpkg -s openssh-client > /dev/null 2>&1; then
    sudo apt-get install openssh-client
fi

# ---------- CONNECTION (No Key) ---------- #

if [ "$key" -eq 0 ]; then
	ssh "$username"@"$host"
    exit 0
fi

# ---------- NEW KEY GENERATION ---------- #

if [[ "$new" -eq 1 ]]; then
    echo "Generating new SSH key-pair..."
	ssh-keygen

	read -p "Enter path to newly generated key: " keyfile

	if [[ ! -f "$keyfile" ]]; then
		echo "Key not found: $keyfile"
		exit 1
	fi

	chmod 600 "$keyfile"
fi

# ---------- DETERMINE KEYFILE ---------- #

if [[ -z "$keyfile" ]]; then
	keyfile="$HOME/.ssh/id_rsa"
fi

if [[ ! -f "$keyfile" ]]; then
	echo "Error: key file does not exist: $keyfile"
	exit 1
fi

# ---------- SSH ---------- #

ssh -i "$keyfile" "$username@$host"

