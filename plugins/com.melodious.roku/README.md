# Roku (`com.melodious.roku`)

Roku TV and streaming player control over ECP with discovery, pairing, and Wake-on-LAN.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `tv`
- Capabilities: `lan`, `discovery`, `pairing`, `wol`, `vault`, `state`
- Package: `com.melodious.roku.mpk` (`96039` bytes, SHA-256 `2f4b56e31495fff53f30c532140a1aa4d355a3f42ca23794cc19a021f31715ca`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/roku_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/roku_worker.c)
- [`payload/source/plugins/sdk/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/plugins/sdk/)
- Manifest: [`payload/plugins/com.melodious.roku/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.roku/manifest.json)
- Build recipe: `tools/plugins/build_plugin.sh com.melodious.roku payload/source/roku_worker.c --http --ssdp`

## License

MIT License. See [LICENSE](LICENSE).
