# Samsung Tizen TV (`com.melodious.samsung`)

Samsung Tizen TV control over LAN with pairing and Wake-on-LAN.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `tv`
- Capabilities: `lan`, `pairing`, `wol`, `vault`, `state`
- Package: `com.melodious.samsung.mpk` (`238999` bytes, SHA-256 `5d71f6bd88fad9c5694880392bceaaafeda834cac15742523b79750033e6d085`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/samsung_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/samsung_worker.c)
- Manifest: [`payload/plugins/com.melodious.samsung/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.samsung/manifest.json)
- Build recipe: `tools/plugins/build_samsung_plugin.sh`

Linked third-party code: BearSSL 0.6 (MIT).

## License

MIT License. See [LICENSE](LICENSE).
