# Amazon Fire TV (`com.melodious.firetv`)

Amazon Fire TV control over LAN with discovery, pairing, and Wake-on-LAN.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `tv`
- Capabilities: `lan`, `discovery`, `pairing`, `wol`, `vault`, `state`
- Package: `com.melodious.firetv.mpk` (`117511` bytes, SHA-256 `d1545c70800a09780ddcb808f6fbc71eb443224a6382751b1cc489f41e3c2790`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/firetv_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/firetv_worker.c)
- Manifest: [`payload/plugins/com.melodious.firetv/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.firetv/manifest.json)
- Build recipe: `tools/plugins/build_firetv_plugin.sh`

Linked third-party code: BearSSL 0.6 (MIT).

## License

MIT License. See [LICENSE](LICENSE).
