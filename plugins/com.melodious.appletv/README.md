# Apple TV (`com.melodious.appletv`)

Apple TV control over AirPlay and Media Remote Protocol with mDNS discovery and pairing.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `tv`
- Capabilities: `lan`, `discovery`, `pairing`, `mdns`, `vault`, `state`
- Package: `com.melodious.appletv.mpk` (`172239` bytes, SHA-256 `b6f01f4a6878e211a17c8595530c1814ba46d951f62904a0cf6f2e9f373009db`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/appletv_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/appletv_worker.c)
- [`payload/source/appletv/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/appletv/)
- Manifest: [`payload/plugins/com.melodious.appletv/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.appletv/manifest.json)
- Build recipe: `tools/plugins/build_appletv_plugin.sh`

Linked third-party code: BearSSL 0.6 (MIT), Monocypher Ed25519 (BSD-2-Clause / CC0).

## License

MIT License. See [LICENSE](LICENSE).
