# Nintendo Wii (`com.melodious.wii`)

Nintendo Wii power control over Bluetooth.

- Version: `1.0.0`
- Minimum hub version: `3.0.0`
- Kernels: `6.18`
- Architecture: `mips-linux-musleabi`
- Protocol: `major 1, minor 1..1`
- Device types: `wii`
- Capabilities: `radio`, `pairing`, `vault`, `state`
- Package: `com.melodious.wii.mpk` (`97153` bytes, SHA-256 `55f1ed501be61ca3f598dc35a69fa3742f84cb1ab00396ff59d2fa872d981781`)

## Source

Built from `schlambos/harmony-hub-control` at commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b):

- [`payload/source/wii_worker.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_worker.c)
- [`payload/source/wii_radio.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_radio.c)
- [`payload/source/wii_radio.h`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_radio.h)
- [`payload/source/wii_radio_internal.h`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_radio_internal.h)
- [`payload/source/wii_linux.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_linux.c)
- [`payload/source/wii_tables.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_tables.c)
- [`payload/source/wii_tables.h`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_tables.h)
- [`payload/source/wii_store.c`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_store.c)
- [`payload/source/wii_store.h`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/source/wii_store.h)
- Manifest: [`payload/plugins/com.melodious.wii/manifest.json`](https://github.com/schlambos/harmony-hub-control/blob/fca4a3b0c716b7039fdba8556eb38d5a0e00304b/payload/plugins/com.melodious.wii/manifest.json)
- Build recipe: `tools/plugins/build_wii_plugin.sh`

## License

MIT License. See [LICENSE](LICENSE).
