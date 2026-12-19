# Sonos (`com.melodious.sonos`)

Sonos speaker control over UPnP with SSDP discovery and pairing.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `speaker`
- Capabilities: `lan`, `discovery`, `pairing`, `vault`, `state`
- Package: `com.melodious.sonos.mpk` (`109575` bytes, SHA-256 `bdbd90d89a894e209848572eba728207df4ac851c1c16c7189a1866a8e601515`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/sonos_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/sonos_worker.c)
- [`payload/source/plugins/sdk/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/plugins/sdk/)
- Manifest: [`payload/plugins/com.melodious.sonos/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.sonos/manifest.json)
- Build recipe: `tools/plugins/build_plugin.sh com.melodious.sonos payload/source/sonos_worker.c --http --ssdp`

## License

MIT License. See [LICENSE](LICENSE).
