# LG webOS TV (`com.melodious.webos`)

LG webOS TV control over SSAP with pairing and Wake-on-LAN.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `tv`
- Capabilities: `lan`, `pairing`, `wol`, `vault`, `state`, `compat`
- Package: `com.melodious.webos.mpk` (`197580` bytes, SHA-256 `0729039ffbd3ef31e7543ced18e327ce079768b67c42efa30110ab3754a1c6d3`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/webos_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/webos_worker.c)
- [`payload/source/plugins/sdk/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/plugins/sdk/)
- Manifest: [`payload/plugins/com.melodious.webos/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.webos/manifest.json)
- Build recipe: `tools/plugins/build_plugin.sh com.melodious.webos payload/source/webos_worker.c --bearssl`

Linked third-party code: BearSSL 0.6 (MIT).

## License

MIT License. See [LICENSE](LICENSE).
