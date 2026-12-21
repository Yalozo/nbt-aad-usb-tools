# NBT-AAD USB Tools

[Русский](README.md)

Install, update, and remove [NBT-AAD](https://github.com/Sq00ky/Supra-iDrive6-Android-Auto) on QNX-based NBT Evo ID5/ID6. Installer **0.4.6** finds the flash drive and forwards from `hu-jacinto` to `hu-omap` when needed. For SSH installs, the script installs and checks PF rules when the release provides the utility.

**CarPlay is not required.** Current NBT-AAD builds can use **Use WiFi Direct Network** or **Android Auto over USB (beta)** in the head unit's Android Auto settings, followed by **Restart**. Wi-Fi Direct needs working Wi-Fi/Miracast and the coding below. USB needs a data cable. [Clarification from the NBT-AAD author](https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/discussions/376#discussioncomment-19984939)

**Head unit coding before installation.** The author's current list specifies `aktiv` for the following settings.

| Head unit section | Settings |
| --- | --- |
| `3000 HMI`, plugin loading | `REMOTE_HMI`, `A4A`, `A4A_REMOTE_APPS` / `A4A_REMOTE_APS` |
| `3002 AUDIO_TUNER_TRAFFIC`, Bluetooth | `A4A_ANDROID` |
| `3003 TELEFON_TELEMATIK_ONLINE`, wireless connection | `A4A_WIRELESS_ANDROID` |
| `3000 HMI`, additionally for Wi-Fi Direct | `ENT_MIRACAST`, `ENT_MC_WLAN_STREAM_DMP`, `ENT_MIRACAST_DISPLAY_SETTINGS`, `WLAN_WIFI_DIRECT`, `WLAN_STATUS`, `WLAN_AP` |

For Wi-Fi Direct, also enable **Vehicle WiFi** under **Manage Mobile Devices → Settings** on the head unit.

The author's coding list uses `A4A_REMOTE_APS`, while the HMI loader documentation uses `A4A_REMOTE_APPS`. Check the available name against your head unit's CAFD. HMI plugin loading itself needs one of `A4A`, `A4A_REMOTE_APPS`, `REMOTE_HMI` or `TOUCH_COMMAND`; the table gives the author's full recommended configuration for Android Auto. Apply the coding separately with E-Sys, BimmerCode, BimmerUtility, ProTool or another compatible tool. [Current NBT-AAD coding requirements](https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/blob/main/coding-requirements.md)

## Desktop installer for Windows and macOS

[Download NBT-AAD PC for Windows x64, Mac Apple Silicon, or Mac Intel](https://github.com/Yalozo/nbt-aad-usb-tools/releases/latest)

Connect the ENET cable and turn on the ignition. Choose **English** or **Русский** in the app, then click **Install / Update**. The app opens SSH automatically if needed, verifies the selected package, and uses a downloaded copy when available. A stable internet connection is required to open closed SSH. Offline installation requires open SSH and a cached package.

[Windows guide](windows/README.en.md) · [macOS guide](macos/README.en.md) · [MINI F55 installation on Drive2](https://www.drive2.ru/l/747198416496362487/)

## Android installer

[Download APK](https://github.com/Yalozo/nbt-aad-usb-tools/releases/latest) · [Android guide](android-prototype/README.md) · [Android build](https://github.com/Yalozo/nbt-aad-usb-tools/actions/workflows/android.yml)

The app supports USB–Ethernet/ENET and Wi-Fi LAN connections, NBT-AAD installation and removal, editing `nbt-aad.env`, and diagnostic head-unit restart. It shares the installation script with Windows and macOS.

## USB installation requirements

The manual USB procedure starts from a root SSH session. It also requires access to the head unit via Ethernet/OABR. On compatible NBT-AAD builds without active CarPlay, enable **Use WiFi Direct Network** or **Android Auto over USB (beta)** in the head unit’s Android Auto settings and select **Restart** in its menu. Wi-Fi Direct needs working Wi-Fi and Miracast on the head unit. For USB, use a data cable. The USB script can work offline once SSH is available and the package is on the drive. This project is provided for research use under the terms of the [MIT license](LICENSE).

## Prepare a flash drive

1. Use a FAT32 or exFAT flash drive. Back up its contents first if you need to format it.
2. Download `nbt-aad` and the plugin archive, such as `release.zip` or `Releases.zip`, from the same [upstream release](https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/releases).
3. Put `nbt-aad` and this repository's `nbt-aad.sh` in the drive root. Extract the plugin archive to `release/`.
4. If the release provides `pf_aa`, place it in the drive root next to `nbt-aad`. [Optional pf_aa utility](docs/PF-AA.en.md)

```text
USB/
├── nbt-aad.sh
├── nbt-aad
├── kombi-player      # required since v1.9.131 or when supplied
├── pf_aa             # optional, if supplied by this release
└── release/
    ├── libNbtAad.so
    ├── NbtAad.manifest
    ├── NbtAad.xml
    ├── NbtAad_ALL_Texts.zip
    └── NbtAad_ALL_Images.zip
```

Keep the inner text and image ZIPs intact. The script accepts `release` or `releases` in any case, or the five plugin files at the drive root. Use a single matching package and flash drive. The installer copies the daemon, five plugin files, and `kombi-player` and `pf_aa` when supplied. For v1.9.131 and newer, place `kombi-player` next to `nbt-aad`. USB installation leaves filter configuration untouched unless explicitly requested.

## Connect and check without installing

Insert the drive into the vehicle and log in as root over SSH. Run these commands **in the head unit's SSH shell**. The script forwards itself to `hu-omap` using `on -f` if needed and preserves its arguments.

```sh
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh install --dry-run
```

The script checks the node, required tools, package files, and ELF and ZIP headers. It creates and removes a small temporary header-check directory on the writable source. The dry run leaves installed files, filesystem mounts, and processes as they were. Header validation does not confirm compatibility with a particular firmware.

If the glob matches multiple scripts, leave one drive connected or use an exact path. If logged in directly to `hu-omap` and its `/net/hu-omap` path is unavailable, use `/bin/sh /mnt/umass*/nbt-aad.sh install --dry-run`.

## Install or update

Close the Android Auto menu and use **Force Stop** in iDrive if possible. If `nbt-aad` is still running, the script sends SIGTERM to the matching processes and waits up to 20 seconds before replacing any files.

```sh
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh install
```

The script checks the source, remounts `/fs/sda0` read-write, stages and verifies copies with `diff`, stops the daemon, moves the old folders to backup, and renames the staged folders into place. It calls `sync` when available and saves the operation log. Settings in `/opt/aa` and `/var/opt/aa`, including `nbt-aad.env`, autostart, and pairing, are kept. The old plugin is stored outside the live Plugins directory.

Restart the head unit after success or use `--restart-hmi`. Open **Media/Radio → Android Auto**, enable **Save logs to USB**, and start the connection. Pair the phone for calls and Bluetooth audio. If needed, remove the pairing on both devices and pair again.

## Remove NBT-AAD

For removal, the flash drive only needs `nbt-aad.sh`.

```sh
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh uninstall --dry-run
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh uninstall
```

The default USB removal archives `/opt/aa`, the plugin at `/opt/hmi/ID5/data/ro/Plugins/NbtAad`, and persistent settings in `/var/opt/aa` after stopping the daemon. Restart after removal. If those paths are already absent, another ordinary removal makes no changes. The next installation uses default settings unless you restore the old configuration.

### Keep settings or perform full cleanup

```sh
# Keep NBT-AAD configuration and installer backups.
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh uninstall --keep-config --restart-hmi

# Review the cleanup plan before removing anything.
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh uninstall --purge --dry-run
# Remove NBT-AAD, settings, backups, temporary uploads, and known RAM files.
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh uninstall --purge --restart-hmi
```

The desktop app's ordinary **Uninstall** keeps settings. Full cleanup deletes both backup folders after the file transaction, including when the program is already absent. Deleted backups cannot be restored. If deletion fails, review the output and retry `uninstall --purge` after addressing the error. Full cleanup logs to the terminal or PC.

Cleanup is limited to standard NBT-AAD paths, `/var/opt/nbt-aad-pc-<32 hex>` uploads, and known RAM logs and state. It preserves files on the PC and USB drive, shared HMI caches, system logs, CarPlay, SSH, coding, and Bluetooth pairings. Inspect any custom paths separately. The loaded plugin may recreate RAM state until the head unit restarts. Full cleanup removes the rules generated by `pf_aa` and validates the PF configuration before deleting NBT-AAD files. [PF setup and recovery](docs/PF-AA.en.md)

## Other commands

```sh
# Read component paths and running processes.
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh status

# Specify an exact USB path when several drives are connected.
/bin/sh /net/hu-omap/mnt/umass00100t12/nbt-aad.sh install --usb /mnt/umass00100t12

# Restart automatically after a successful install.
/bin/sh /net/hu-omap/mnt/umass*/nbt-aad.sh install --restart-hmi
```

`--restart-hmi` runs `OnOffDSICommander appreset` after the file operation, logging, lock release, and final `sync` when available. It skips restarts after errors and in dry runs. A restart may close temporary SSH. Installed Android Auto does not require ongoing SSH access.

The script checks root with `pidin` and headers with `dd`, `diff`, `wc`, and shell `echo`. It supports stock tool sets missing `id`, `printf`, `awk`, `cmp`, `od`, `rmdir`, or `sync`. It uses the source filesystem for header checks and `/var/opt` for locks and desktop uploads because QNX `/dev/shmem` does not support subdirectories. The script leaves read-write remount handling to the normal restart procedure. It leaves CarPlay activation, SSH, FSC, and coding unchanged.

## Backups, logs, and recovery

```text
/opt/nbt-aad-usb-tools-backups/<ID>/
├── action
├── operation.log
├── COMMITTED             # present after the file operation commits
├── aa/                   # previous /opt/aa, if present
├── plugin/               # previous plugin, if present
└── var-backup-path       # path to saved settings after archived removal

/var/opt/nbt-aad-usb-tools-backups/<ID>/aa/
```

The installer tries to restore old folders after an error or caught signal. The daemon remains stopped after rollback. If it reports `ROLLBACK INCOMPLETE`, check the log and backups before retrying. Power loss, a kernel hang, and SIGKILL can interrupt recovery. [Manual recovery](docs/RECOVERY.en.md)

A USB copy of the log is written as `nbt-aad-tools-<ID>.log` when the drive is available. Backups accumulate until removed explicitly. The lock at `/var/opt/nbt-aad-usb-tools.lock` prevents concurrent operations. If it remains after an interruption, check the log, PID in its `pid` file, and backup directories. Keep the lock in place while the installer is running.

Exit status `0` means success, `1` or `2` means failure or ambiguous input, and `3` means the file operation succeeded but the requested restart failed.

## Test the USB script

```sh
sh -n nbt-aad.sh
python3 -m unittest discover -s tests -v
```

The tests use isolated directories with real file operations and simulated QNX commands. They cover forwarding, argument handling, rollback, and restart order.

The procedure is based on the upstream [installation guide](https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/blob/main/install.md) and [update guide](https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/blob/main/updating.md). The installer is MIT-licensed. NBT-AAD is distributed separately by its authors under PolyForm Noncommercial 1.0.0.
