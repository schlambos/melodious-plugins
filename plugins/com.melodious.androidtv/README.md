# Android TV / Google TV (`com.melodious.androidtv`)

Android TV and Google TV control over LAN with mDNS discovery, pairing, and Wake-on-LAN.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `tv`
- Capabilities: `lan`, `discovery`, `pairing`, `wol`, `mdns`, `vault`, `state`, `compat`
- Package: `com.melodious.androidtv.mpk` (`238601` bytes, SHA-256 `6e593b5ed069c24d217ac97ee5873715d69c51e4d5f4cb900e1e8795734b3e4d`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/androidtv_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/androidtv_worker.c)
- Manifest: [`payload/plugins/com.melodious.androidtv/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.androidtv/manifest.json)
- Build recipe: `tools/plugins/build_androidtv_plugin.sh`

Linked third-party code: BearSSL 0.6 (MIT).

## License

MIT License. See [LICENSE](LICENSE).
