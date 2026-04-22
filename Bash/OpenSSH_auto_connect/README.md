# SSH- Server connection automation

![Version](https://img.shields.io/badge/Version-3.0.0-black?style=for-the-badge)
![Language](https://img.shields.io/badge/Shell_Script_(Bash)-black?style=for-the-badge&logo=gnu-bash&logoColor=white)

---

## Explanation

This is a shell- script for linux, which was created to automate the process of connecting to an SSH- Server.

In Version 3.0.0, it was modified to be Unix-only!

---

## How to use

### General

To use this implementation, just run the script. However, you need to provide youre username and the Hostname with the corresponding flags.

```shell
./openssh_autoconnect.sh -u username -l hostname
```

If a key is needed as well, you need to use the -k flag. By default, it will then take `~/.ssh/id_rsa` as key-location.

```shell
./openssh_autoconnect.sh -k -u username -l hostname
```

You can, however, also tell this script the key location.

```shell
./openssh_autoconnect.sh -k keypath -u username -l hostname
```

### General Options

If you need a new key-pair, just use the `-new` flag. `-k` flag is still needed thought.

Other options are the --help and --v/ --version flags to show the corresponding man- page from the program.

---

### Can't run script?

If you can't run the script, try  

```shell
chmod +x openssh_autoconnect.sh
```

---

## Further Information

If you have any questions or ideas to improve the script, feel free to change them or contact me about it


### Changelog

- $\textsf{\color{darkkhaki}Version 1.0.0}$:
  - Initial Upload
      - $\textsf{\color{darkkhaki}Version 1.0.1}$:
	    - Improved README.md
	  - $\textsf{\color{darkkhaki}Version 1.0.2}$:
		- Added --help and --v/ --version
- $\textsf{\color{darkkhaki}Version 2.0.0}$:
  - Enhanced flag- support, to improve the automation
  - Added Explanations in the README.md file
  - File named changed from init_ARM_openssh_connection.sh to openssh_autoconnect.sh
    - $\textsf{\color{darkkhaki}Version 2.0.1}$:
	  - Fixed incorrect spacing
	  - Added Versions.txt
  - $\textsf{\color{darkkhaki}Version 2.1.0}$:
    - Added Windows flag, Linux/ Mac only
    - Changed from "echo" -> "read" to "read -p" in the program
  - $\textsf{\color{darkkhaki}Version 2.2.0.}$:
    - Added keygen and changed the overall structure a bit
	- Small fixes
    - $\textsf{\color{darkkhaki}Version 2.2.1}$:
	    - Added ~/.ssh/id_rsa as default key for unix- only
    - $\textsf{\color{darkkhaki}Version 2.2.2}$:
	    - Moved Changelog to README
- $\textsf{\color{darkkhaki}Version 3.0.0}$:
  - Unix-only implemented

**Moved to SmallScripts-Collection at Version 3.0.0**
