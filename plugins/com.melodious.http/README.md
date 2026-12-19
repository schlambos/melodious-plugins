# Generic HTTP (`com.melodious.http`)

Generic private-LAN HTTP devices with discrete power and up to 30 custom commands.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 2..2`
- Device types: `httpdevice`
- Capabilities: `lan`, `state`
- Package: `com.melodious.http.mpk` (`85975` bytes, SHA-256 `2a1f15046f58c3a6df2e39d7710e9109bbb5e4f01f03baf2096fd46ca06281ec`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/http_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/http_worker.c)
- Manifest: [`payload/plugins/com.melodious.http/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.http/manifest.json)
- Build recipe: `tools/plugins/build_http_plugin.sh`

## License

MIT License. See [LICENSE](LICENSE).
