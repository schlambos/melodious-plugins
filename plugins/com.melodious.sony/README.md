# Sony Bravia TV (`com.melodious.sony`)

Sony Bravia TV control over LAN with discovery, pairing, and Wake-on-LAN.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `tv`
- Capabilities: `lan`, `discovery`, `pairing`, `wol`, `vault`, `state`
- Package: `com.melodious.sony.mpk` (`104307` bytes, SHA-256 `7e45773c14e550b0848b866cde4dcb3b0c5f8ae652f4113bcf22a9aabcdba283`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/sony_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/sony_worker.c)
- [`payload/source/plugins/sdk/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/plugins/sdk/)
- Manifest: [`payload/plugins/com.melodious.sony/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.sony/manifest.json)
- Build recipe: `tools/plugins/build_plugin.sh com.melodious.sony payload/source/sony_worker.c --http --ssdp`

## License

MIT License. See [LICENSE](LICENSE).
