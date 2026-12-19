# melodious-plugins

Plugin repository for Melodious (Harmony Hub firmware).

- `index.json` lists every published plugin (schema 1).
- `plugins/<id>/` holds each plugin's `manifest.json`, `README.md` (with source pointers), and `LICENSE`.
- Each `.mpk` package is published as a GitHub release asset under tag `<id>-<version>` as `<id>.mpk`.
- All 13 packages are built from `schlambos/harmony-hub-control` commit [`fca4a3b0`](https://github.com/schlambos/harmony-hub-control/commit/fca4a3b0c716b7039fdba8556eb38d5a0e00304b) (`fca4a3b0c716b7039fdba8556eb38d5a0e00304b`).
- Target: Melodious 3.0.0+ on Linux kernel `6.18` (`mips-linux-musleabi`).

## Plugins

| ID | Name | Version | Size (bytes) | SHA-256 |
| --- | --- | --- | ---: | --- |
| `com.melodious.androidtv` | Android TV / Google TV | `1.0.0` | `238601` | `6e593b5ed069...` |
| `com.melodious.appletv` | Apple TV | `1.0.0` | `172239` | `b6f01f4a6878...` |
| `com.melodious.denon` | Denon and Marantz | `1.0.0` | `120764` | `b3c1abd2d1b4...` |
| `com.melodious.enigma2` | Enigma2 receiver | `1.0.0` | `207451` | `91a740b0d304...` |
| `com.melodious.firetv` | Amazon Fire TV | `1.0.0` | `117511` | `d1545c70800a...` |
| `com.melodious.http` | Generic HTTP | `1.0.0` | `85975` | `2a1f15046f58...` |
| `com.melodious.roku` | Roku | `1.0.0` | `96039` | `2f4b56e31495...` |
| `com.melodious.samsung` | Samsung Tizen TV | `1.0.0` | `238999` | `5d71f6bd88fa...` |
| `com.melodious.sonos` | Sonos | `1.0.0` | `109575` | `bdbd90d89a89...` |
| `com.melodious.sony` | Sony Bravia TV | `1.0.0` | `104307` | `7e45773c14e5...` |
| `com.melodious.webos` | LG webOS TV | `1.0.0` | `197580` | `0729039ffbd3...` |
| `com.melodious.wii` | Nintendo Wii | `1.0.0` | `97153` | `55f1ed501be6...` |
| `com.melodious.xbox` | Xbox | `1.0.0` | `72671` | `0ae2aa9fd970...` |

## Validation

Run `python3 tools/validate.py` to check `index.json`, manifests, directory layout, and URL policy. Pass `--assets DIR` to also verify `.mpk` headers, sizes, SHA-256 digests, and MIPS ELF metadata, and `--prev-index FILE` to reject version regressions.

## License

MIT License. See [LICENSE](LICENSE).
