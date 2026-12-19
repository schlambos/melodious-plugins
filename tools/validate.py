#!/usr/bin/env python3
"""Validate melodious-plugins index.json, plugin directories, and MPK assets.

Checks:
- index.json schema 1 shape, unique sorted IDs, version format, URL host/path
  strictly inside schlambos/melodious-plugins releases, size cap (256 KiB),
  SHA-256 format, kernels, minHubVersion, arch, protocol, deviceTypes
- plugins/<id>/manifest.json against the Melodious v1 plugin contract, plus
  exact match with index.json metadata
- plugins/<id>/README.md and plugins/<id>/LICENSE present
- optional --assets DIR: every .mpk matches magic MPK1, 16 KiB manifest /
  256 KiB total limits, compact manifest bytes, index size and sha256, and
  static MIPS32 big-endian o32 soft-float ELF header
- optional --prev-index FILE: no version regression for existing plugin IDs
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
REPO_SLUG = "schlambos/melodious-plugins"
URL_PREFIX = f"https://github.com/{REPO_SLUG}/releases/download/"
TARGET = "mips-linux-musleabi"
PACKAGE_MAX = 256 * 1024
MANIFEST_MAX = 16 * 1024
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,47}$")
PLUGIN_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,47}$")
SEMVER_RE = re.compile(r"^([0-9]+)\.([0-9]+)\.([0-9]+)$")
SEGMENT_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,95}$")
CAPABILITIES = {"lan", "discovery", "pairing", "wol", "mdns", "vault", "state", "compat", "radio"}
FIELD_KINDS = {"text", "ip", "mac", "number", "boolean", "enum", "secret", "code", "rows", "readOnly", "action"}
REQUIRED_ENTRY_KEYS = {
    "id", "name", "publisher", "version", "minHubVersion", "kernels",
    "arch", "protocol", "deviceTypes", "description", "size", "sha256", "url",
}
ELF_EM_MIPS = 8
EF_MIPS_ARCH_MASK = 0xF0000000
EF_MIPS_ARCH_32 = 0x50000000
EF_MIPS_ARCH_32R2 = 0x70000000
EF_MIPS_ABI_MASK = 0x0000F000
EF_MIPS_ABI_O32 = 0x00001000
EF_MIPS_ABI2 = 0x00000020
EF_MIPS_NAN2008 = 0x00000400
PT_LOAD = 1
PT_DYNAMIC = 2
PT_INTERP = 3


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def valid_plugin_id(pid: object) -> bool:
    if not isinstance(pid, str) or not PLUGIN_ID_RE.match(pid) or "." not in pid:
        return False
    return all(part and part[0].isalnum() for part in pid.split("."))


def valid_id(val: object) -> bool:
    return isinstance(val, str) and bool(ID_RE.match(val))


def parse_semver(ver: object) -> tuple[int, int, int] | None:
    if not isinstance(ver, str):
        return None
    m = SEMVER_RE.match(ver)
    if not m:
        return None
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)))


def validate_manifest(m: object, expected_id: str, errors: list[str]) -> None:
    where = f"manifest({expected_id})"
    if not isinstance(m, dict):
        fail(errors, f"{where}: must be a JSON object")
        return
    if m.get("id") != expected_id:
        fail(errors, f"{where}: id {m.get('id')!r} != {expected_id!r}")
    if not valid_plugin_id(m.get("id")):
        fail(errors, f"{where}: invalid plugin id")
    for key in ("name", "publisher", "version"):
        if not isinstance(m.get(key), str) or not m[key].strip():
            fail(errors, f"{where}: missing or invalid {key}")
    if parse_semver(m.get("version")) is None:
        fail(errors, f"{where}: version {m.get('version')!r} is not X.Y.Z")
    if m.get("target") != TARGET:
        fail(errors, f"{where}: target must be {TARGET!r}")
    proto = m.get("protocol")
    if (not isinstance(proto, dict) or proto.get("major") != 1 or
            not isinstance(proto.get("minMinor"), int) or not isinstance(proto.get("maxMinor"), int) or
            not (0 <= proto["minMinor"] <= proto["maxMinor"] <= 2)):
        fail(errors, f"{where}: invalid protocol {proto!r}")
    caps = m.get("capabilities")
    if not isinstance(caps, list) or not all(isinstance(c, str) and c in CAPABILITIES for c in caps):
        fail(errors, f"{where}: invalid capabilities {caps!r}")
    types = m.get("types")
    if not isinstance(types, list) or not (1 <= len(types) <= 4):
        fail(errors, f"{where}: types must have 1..4 entries")
        return
    seen_types: set[str] = set()
    for t in types:
        if not isinstance(t, dict) or not valid_id(t.get("id")) or t["id"] in seen_types:
            fail(errors, f"{where}: invalid or duplicate type id {t!r}")
            continue
        seen_types.add(t["id"])
        twhere = f"{where}.type({t['id']})"
        if not isinstance(t.get("label"), str) or not t["label"]:
            fail(errors, f"{twhere}: missing label")
        cmds = t.get("commands")
        if not isinstance(cmds, list) or len(cmds) > 64:
            fail(errors, f"{twhere}: commands must be an array of at most 64 entries")
            continue
        cmd_ids: dict[str, dict] = {}
        for c in cmds:
            if not isinstance(c, dict) or not valid_id(c.get("id")) or c["id"] in cmd_ids:
                fail(errors, f"{twhere}: invalid or duplicate command {c!r}")
                continue
            if c.get("mode") not in ("once", "repeatStep", "phased"):
                fail(errors, f"{twhere}: invalid command mode {c.get('mode')!r}")
            cmd_ids[c["id"]] = c
        inputs = t.get("inputs")
        if not isinstance(inputs, list) or len(inputs) > 32:
            fail(errors, f"{twhere}: inputs must be an array of at most 32 entries")
        else:
            for inp in inputs:
                if (not isinstance(inp, dict) or not valid_id(inp.get("id")) or
                        inp.get("commandId") not in cmd_ids):
                    fail(errors, f"{twhere}: invalid input {inp!r}")
        power = t.get("power")
        if not isinstance(power, dict) or power.get("mode") not in ("none", "wakeOnly", "discrete", "toggle"):
            fail(errors, f"{twhere}: invalid power descriptor {power!r}")
        else:
            pm = power["mode"]
            if pm in ("wakeOnly", "discrete") and power.get("on") not in cmd_ids:
                fail(errors, f"{twhere}: power.on missing or undeclared")
            if pm == "discrete" and power.get("off") not in cmd_ids:
                fail(errors, f"{twhere}: power.off missing or undeclared")
            if pm == "toggle" and power.get("toggle") not in cmd_ids:
                fail(errors, f"{twhere}: power.toggle missing or undeclared")
        for list_key in ("state", "settings"):
            fields = t.get(list_key)
            if not isinstance(fields, list) or len(fields) > 32:
                fail(errors, f"{twhere}: {list_key} must be an array of at most 32 entries")
            else:
                for f in fields:
                    if not isinstance(f, dict) or not valid_id(f.get("id")) or f.get("kind") not in FIELD_KINDS:
                        fail(errors, f"{twhere}: invalid {list_key} field {f!r}")


def validate_mips_elf(elf: bytes, where: str, errors: list[str]) -> None:
    if len(elf) < 52 or elf[:4] != b"\x7fELF":
        fail(errors, f"{where}: not an ELF file")
        return
    if elf[4] != 1 or elf[5] != 2 or elf[6] != 1:
        fail(errors, f"{where}: expected ELF32 big-endian v1")
        return
    e_type, e_machine, e_version, _e_entry, e_phoff, _e_shoff, e_flags, _e_ehsize, e_phentsize, e_phnum = struct.unpack(
        ">HHIIIIIHHH", elf[16:46]
    )
    if e_type != 2 or e_machine != ELF_EM_MIPS or e_version != 1:
        fail(errors, f"{where}: expected static MIPS ET_EXEC ELF")
        return
    arch = e_flags & EF_MIPS_ARCH_MASK
    if arch not in (EF_MIPS_ARCH_32, EF_MIPS_ARCH_32R2):
        fail(errors, f"{where}: unexpected MIPS arch flags 0x{e_flags:08x}")
    if (e_flags & EF_MIPS_ABI_MASK) != EF_MIPS_ABI_O32 or (e_flags & (EF_MIPS_ABI2 | EF_MIPS_NAN2008)):
        fail(errors, f"{where}: expected MIPS o32 ABI flags (got 0x{e_flags:08x})")
    if e_phentsize < 32 or e_phoff + e_phentsize * e_phnum > len(elf):
        fail(errors, f"{where}: truncated program headers")
        return
    loads = 0
    for i in range(e_phnum):
        p_type = struct.unpack(">I", elf[e_phoff + i * e_phentsize:e_phoff + i * e_phentsize + 4])[0]
        if p_type in (PT_DYNAMIC, PT_INTERP):
            fail(errors, f"{where}: dynamic ELF is not allowed")
        if p_type == PT_LOAD:
            loads += 1
    if loads == 0:
        fail(errors, f"{where}: no PT_LOAD segment")


def validate_mpk(mpk_path: Path, entry: dict, manifest: dict, errors: list[str]) -> None:
    where = f"mpk({entry['id']})"
    if not mpk_path.is_file():
        fail(errors, f"{where}: missing asset file {mpk_path}")
        return
    data = mpk_path.read_bytes()
    if len(data) != entry["size"]:
        fail(errors, f"{where}: size {len(data)} != index {entry['size']}")
    if len(data) > PACKAGE_MAX:
        fail(errors, f"{where}: size {len(data)} exceeds {PACKAGE_MAX}")
    sha = hashlib.sha256(data).hexdigest()
    if sha != entry["sha256"]:
        fail(errors, f"{where}: sha256 {sha} != index {entry['sha256']}")
    if len(data) < 8 or data[:4] != b"MPK1":
        fail(errors, f"{where}: bad MPK1 magic")
        return
    mlen = struct.unpack(">I", data[4:8])[0]
    if mlen == 0 or mlen > MANIFEST_MAX or 8 + mlen >= len(data):
        fail(errors, f"{where}: invalid manifest length {mlen}")
        return
    embedded = data[8:8 + mlen]
    expected = json.dumps(manifest, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    if embedded != expected:
        fail(errors, f"{where}: embedded manifest does not match plugins/{entry['id']}/manifest.json")
    validate_mips_elf(data[8 + mlen:], where, errors)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    parser.add_argument("--assets", type=Path, help="directory containing <id>.mpk files to verify")
    parser.add_argument("--prev-index", type=Path, help="previous index.json to check for version regressions")
    args = parser.parse_args()

    errors: list[str] = []
    root = args.root
    index_path = root / "index.json"
    if not index_path.is_file():
        print(f"FAIL: missing {index_path}", file=sys.stderr)
        return 1
    try:
        index = json.loads(index_path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: cannot parse index.json: {exc}", file=sys.stderr)
        return 1

    if not isinstance(index, dict) or index.get("schema") != 1:
        fail(errors, "index.json: schema must be 1")
    if not isinstance(index.get("generated"), str) or not index["generated"]:
        fail(errors, "index.json: missing generated timestamp")
    plugins = index.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail(errors, "index.json: plugins must be a nonempty list")
        plugins = []

    seen_ids: set[str] = set()
    ids_in_order: list[str] = []
    versions: dict[str, tuple[int, int, int]] = {}
    for entry in plugins:
        if not isinstance(entry, dict):
            fail(errors, "index.json: entry must be an object")
            continue
        pid = entry.get("id")
        where = f"index({pid!r})"
        missing = REQUIRED_ENTRY_KEYS - set(entry.keys())
        if missing:
            fail(errors, f"{where}: missing keys {sorted(missing)}")
            continue
        if not valid_plugin_id(pid):
            fail(errors, f"{where}: invalid plugin id")
            continue
        if pid in seen_ids:
            fail(errors, f"{where}: duplicate plugin id")
            continue
        seen_ids.add(pid)
        ids_in_order.append(pid)

        ver = parse_semver(entry["version"])
        if ver is None:
            fail(errors, f"{where}: invalid version {entry['version']!r}")
        else:
            versions[pid] = ver
        if parse_semver(entry["minHubVersion"]) is None:
            fail(errors, f"{where}: invalid minHubVersion {entry['minHubVersion']!r}")
        if not isinstance(entry["kernels"], list) or not entry["kernels"] or not all(isinstance(k, str) and k for k in entry["kernels"]):
            fail(errors, f"{where}: invalid kernels {entry['kernels']!r}")
        if entry["arch"] != TARGET:
            fail(errors, f"{where}: arch must be {TARGET!r}")
        if not isinstance(entry["description"], str) or not entry["description"].strip():
            fail(errors, f"{where}: missing description")
        if not isinstance(entry["size"], int) or not (8 <= entry["size"] <= PACKAGE_MAX):
            fail(errors, f"{where}: size {entry['size']!r} out of range 8..{PACKAGE_MAX}")
        if not isinstance(entry["sha256"], str) or not SHA256_RE.match(entry["sha256"]):
            fail(errors, f"{where}: invalid sha256 {entry['sha256']!r}")

        expected_url = f"{URL_PREFIX}{pid}-{entry['version']}/{pid}.mpk"
        if entry["url"] != expected_url:
            fail(errors, f"{where}: url {entry['url']!r} != {expected_url!r}")
        if not SEGMENT_RE.match(f"{pid}-{entry['version']}") or ".." in entry["url"] or "?" in entry["url"]:
            fail(errors, f"{where}: url contains disallowed segment or characters")

        pdir = root / "plugins" / pid
        for req_file in ("manifest.json", "README.md", "LICENSE"):
            if not (pdir / req_file).is_file():
                fail(errors, f"{where}: missing plugins/{pid}/{req_file}")
        manifest_path = pdir / "manifest.json"
        if not manifest_path.is_file():
            continue
        raw_manifest = manifest_path.read_bytes()
        if len(raw_manifest) > MANIFEST_MAX:
            fail(errors, f"{where}: manifest.json exceeds {MANIFEST_MAX} bytes")
        try:
            manifest = json.loads(raw_manifest.decode("utf-8"))
        except Exception as exc:
            fail(errors, f"{where}: invalid manifest.json: {exc}")
            continue
        validate_manifest(manifest, pid, errors)
        if isinstance(manifest, dict):
            for key in ("name", "publisher", "version", "protocol"):
                if entry.get(key) != manifest.get(key):
                    fail(errors, f"{where}: {key} {entry.get(key)!r} != manifest {manifest.get(key)!r}")
            if entry.get("arch") != manifest.get("target"):
                fail(errors, f"{where}: arch != manifest target")
            mtypes = [t["id"] for t in manifest.get("types", []) if isinstance(t, dict) and "id" in t]
            if entry.get("deviceTypes") != mtypes:
                fail(errors, f"{where}: deviceTypes {entry.get('deviceTypes')!r} != manifest {mtypes!r}")
        if args.assets:
            validate_mpk(args.assets / f"{pid}.mpk", entry, manifest, errors)

    if ids_in_order != sorted(ids_in_order):
        fail(errors, "index.json: plugins must be sorted by id")

    # Every directory under plugins/ must be listed in index.json.
    plugins_dir = root / "plugins"
    if plugins_dir.is_dir():
        on_disk = sorted(p.name for p in plugins_dir.iterdir() if p.is_dir())
        extra = set(on_disk) - seen_ids
        if extra:
            fail(errors, f"plugins/ has unlisted directories: {sorted(extra)}")

    if args.prev_index and args.prev_index.is_file():
        prev = json.loads(args.prev_index.read_text(encoding="utf-8"))
        for pentry in prev.get("plugins", []):
            pid = pentry.get("id")
            pver = parse_semver(pentry.get("version"))
            if pid in versions and pver is not None and versions[pid] < pver:
                fail(errors, f"version regression for {pid}: {pentry['version']} -> {'.'.join(map(str, versions[pid]))}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"ok: validated {len(seen_ids)} plugins in {index_path.name}" + (" and MPK assets" if args.assets else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
