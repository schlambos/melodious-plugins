# Denon and Marantz (`com.melodious.denon`)

Denon and Marantz AV receivers and HEOS players over LAN with discovery, pairing, and Wake-on-LAN.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `avr`, `heos`
- Capabilities: `lan`, `discovery`, `pairing`, `wol`, `vault`, `state`
- Package: `com.melodious.denon.mpk` (`120764` bytes, SHA-256 `b3c1abd2d1b4f354c502aaa2cd42f4b1c74cd293e262bb656dfcc90dd0e68ea3`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/denon_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/denon_worker.c)
- [`payload/source/plugins/sdk/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/plugins/sdk/)
- Manifest: [`payload/plugins/com.melodious.denon/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.denon/manifest.json)
- Build recipe: `tools/plugins/build_plugin.sh com.melodious.denon payload/source/denon_worker.c --http --ssdp`

## License

MIT License. See [LICENSE](LICENSE).
