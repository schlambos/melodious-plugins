# Enigma2 receiver (`com.melodious.enigma2`)

Enigma2 receivers over OpenWebif HTTP/HTTPS with discovery, pairing, and keyboard support.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `receiver`, `keyboard`
- Capabilities: `lan`, `discovery`, `pairing`, `vault`, `state`
- Package: `com.melodious.enigma2.mpk` (`207451` bytes, SHA-256 `91a740b0d3040fc2b82adfb2d8cfea73e5601b687baeba491e0ece5be7d30517`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/enigma2_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/enigma2_worker.c)
- [`payload/source/plugins/sdk/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/plugins/sdk/)
- Manifest: [`payload/plugins/com.melodious.enigma2/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.enigma2/manifest.json)
- Build recipe: `tools/plugins/build_plugin.sh com.melodious.enigma2 payload/source/enigma2_worker.c --bearssl --http`

Linked third-party code: BearSSL 0.6 (MIT).

## License

MIT License. See [LICENSE](LICENSE).
