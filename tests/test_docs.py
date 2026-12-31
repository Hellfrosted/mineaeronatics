"""Docs fence for the public repository: links, anchors, tool coverage, examples."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LIVING = (
    "README.md",
    "SERVER-INSTALL.md",
    "BUILDING.md",
    "defaultconfigs/README.md",
    "side-overrides/README.md",
    "mineaero-core/README.md",
    "licenses/CREDITS-AND-TERMS.md",
    "licenses/OVERRIDE-NOTICES.md",
    "licenses/MagicLib-CORRESPONDING-SOURCE.md",
    "vendor/alternate-current/README.md",
    "vendor/magiclib/README.md",
    "vendor/tailcraft/README.md",
)
# The clean-clone build-tooling change has landed: BUILDING.md and every
# tracked build input are present, so no link target is tolerated while absent.
PENDING_BUILD_MERGE: frozenset[str] = frozenset()
# The committed URL list: every heading anchor and explicit id in living docs.
# A rename must add an <a id="old"> alias on the new heading, never just change this dict.
PINNED = {
    "README.md": [
        "license-and-credits",
        "mineaeronatics",
        "playtest-with-the-github-pre-release",
        "repository-and-checks",
        "requirements",
    ],
    "BUILDING.md": [
        "build-the-pair",
        "building-mineaeronatics-from-a-clean-clone",
        "checks-and-troubleshooting",
        "license",
        "modrinth-channel-projection-optional",
        "reproducibility",
        "requirements",
        "runnable-server-zip-boot-tests-only-not-a-release-asset",
        "what-pakkustage-public-inputspy-does",
    ],
    "SERVER-INSTALL.md": [
        "accept-the-minecraft-eula",
        "for-maintainers-building-the-pack-locally",
        "install-a-mineaeronatics-dedicated-server",
        "jvm-settings-and-cve-2026-114938-check",
        "serverproperties",
        "simple-voice-chat-port-optional",
        "status-and-scope",
        "step-1-install-neoforge",
        "step-2-get-the-packs-server-mrpack",
        "step-3-fetch-and-verify-the-referenced-server-mods",
        "step-4-apply-the-packs-overrides",
        "step-5-configure-the-server",
        "step-6-first-start-whitelist-and-clean-stop",
        "step-7-network-and-firewall",
        "step-8-backups-and-updates",
        "validation-and-limits",
        "what-not-to-do",
        "what-you-need",
    ],
    "defaultconfigs/README.md": [
        "pack-server-defaults",
    ],
    "side-overrides/README.md": [
        "side-specific-configuration-references",
    ],
    "mineaero-core/README.md": [
        "behavior",
        "mineaero-core",
        "shipping-and-pin",
    ],
}
TOOLS = frozenset(
    {
        "audit-pakku.py",
        "audit-versions.py",
        "build-pakku.sh",
        "build-server-zip.py",
        "check.py",
        "generate-dye-depot-assets.py",
        "perf-gate.py",
        "validate-pack.py",
    }
)
# Internal-only locations that must never be referenced from public docs.
FORBIDDEN = (
    "AGENTS.md",
    "research/",
    ".agents/",
    ".auto/",
    ".pi/",
    ".codex/",
    "/var/opencode" + "-tmp",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
TOOL_PATH_RE = re.compile(r"tools/[\w.-]+")


def text(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def slug(heading):
    return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower())).strip("-")


def anchors_of(content):
    found = set(re.findall(r'<a id="([^"]+)"', content))
    seen = {}
    for match in re.finditer(r"^#{1,6}\s+(.*)$", content, re.MULTILINE):
        base = slug(match.group(1))
        seen[base] = seen.get(base, -1) + 1
        found.add(base if seen[base] == 0 else f"{base}-{seen[base]}")
    return found


def pending(path):
    rel = path.relative_to(ROOT).as_posix()
    return rel in PENDING_BUILD_MERGE and not path.exists()


class DocsTest(unittest.TestCase):
    def test_internal_links_resolve(self):
        cache = {}
        broken = []
        for rel in LIVING:
            source = ROOT / rel
            if not source.exists() and pending(source):
                continue
            cleaned = COMMENT_RE.sub("", FENCE_RE.sub("", text(rel)))
            for target in LINK_RE.findall(cleaned):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                path_part, _, fragment = target.partition("#")
                dest = (
                    (source.parent / unquote(path_part)).resolve()
                    if path_part
                    else source.resolve()
                )
                if not dest.exists():
                    if dest.is_relative_to(ROOT) and pending(dest):
                        continue
                    broken.append(f"{rel}: {target} (missing file)")
                elif fragment and dest.suffix == ".md":
                    if dest not in cache:
                        cache[dest] = anchors_of(dest.read_text(encoding="utf-8"))
                    if fragment not in cache[dest]:
                        broken.append(f"{rel}: {target} (missing anchor)")
        self.assertEqual(broken, [])

    def test_url_list_is_pinned(self):
        actual = {rel: sorted(anchors_of(text(rel))) for rel in PINNED}
        self.assertEqual(
            actual, PINNED, 'anchor changed: add an <a id="old"> alias, do not just re-pin'
        )

    def test_tool_coverage(self):
        on_disk = {path.name for path in (ROOT / "tools").iterdir() if path.is_file()}
        self.assertEqual(on_disk, TOOLS)
        for rel in LIVING:
            if not (ROOT / rel).exists() and pending(ROOT / rel):
                continue
            for tool in TOOL_PATH_RE.findall(text(rel)):
                self.assertTrue((ROOT / tool).exists(), f"{rel}: {tool} does not exist")
        readme = text("README.md")
        for name in TOOLS:
            self.assertIn(f"tools/{name}", readme, f"README.md: missing tools/{name}")

    def test_examples_name_real_commands(self):
        blocks = [
            block.splitlines()
            for block in re.findall(r"```sh\n(.*?)```", text("README.md"), re.DOTALL)
        ]
        self.assertTrue(any("python3 tools/validate-pack.py" in b for b in blocks))
        self.assertTrue(
            any(
                b[-2:] == ["python3 tools/check.py --self-test", "python3 tools/check.py"]
                for b in blocks
            )
        )

    def test_no_internal_only_references(self):
        hits = []
        for rel in LIVING:
            if not (ROOT / rel).exists() and pending(ROOT / rel):
                continue
            content = text(rel)
            for marker in FORBIDDEN:
                if marker in content:
                    hits.append(f"{rel}: {marker}")
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
