# Xbox (`com.melodious.xbox`)

Xbox wake and status over LAN with discovery and pairing.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `console`
- Capabilities: `lan`, `discovery`, `pairing`, `vault`, `state`
- Package: `com.melodious.xbox.mpk` (`72671` bytes, SHA-256 `0ae2aa9fd970c62eb7c85c3f676d6ccd65932e14cdf70c037c859aa73298a5be`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/xbox_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/xbox_worker.c)
- [`payload/source/plugins/sdk/`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/plugins/sdk/)
- Manifest: [`payload/plugins/com.melodious.xbox/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.xbox/manifest.json)
- Build recipe: `tools/plugins/build_plugin.sh com.melodious.xbox payload/source/xbox_worker.c`

## License

MIT License. See [LICENSE](LICENSE).
