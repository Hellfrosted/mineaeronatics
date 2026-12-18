"""Perfect-docs fence for living docs: links, URL list, tool coverage, cross-links, examples."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LIVING = (
    "AGENTS.md",
    "README.md",
    "CHANGELOG.md",
    "docs/release-snapshot.md",
    "docs/work-order.md",
    "research/README.md",
    "defaultconfigs/README.md",
    "side-overrides/README.md",
    "server-baseline/README.md",
    "mineaero-core/README.md",
)
# The committed URL list: every heading anchor and explicit id in living docs.
# A rename must add an <a id="old"> alias on the new heading, never just change this dict.
PINNED = {
    "AGENTS.md": [
        "audit-pakku.py",
        "balance-tuning-loop",
        "build-and-install-a-private-snapshot",
        "build-pakku.sh",
        "build-server-zip.py",
        "check.py",
        "compare-pack-archives.py",
        "configuration",
        "contributing",
        "contributing-verification-and-evidence",
        "data-warnings-at-startup",
        "distribution-gate",
        "distribution-release-gate",
        "evidence-and-docs-map",
        "heavy-jvm.py",
        "java-runtimes",
        "known-issues",
        "learn-the-pack",
        "network-exposure",
        "not-public-surface",
        "openwiki",
        "operating-a-private-server",
        "pack-catalog-and-work-orders",
        "pack-direction",
        "pack-direction-and-priorities",
        "pakku-pipeline",
        "past-thread-mistake-rules",
        "playtest-status",
        "private-snapshot",
        "receipt.py",
        "record-evidence",
        "reference",
        "run-the-fence",
        "runtime-and-server-safety",
        "sides-and-overrides",
        "snapshots-and-the-pipeline",
        "tool-reference",
        "upstream-issue-research",
        "validate-pack.py",
        "verification-and-evidence",
        "work-order",
        "work-orders-known-issues-and-configuration",
        "workstation-boundary",
        "worlds-and-rollback",
    ],
    "README.md": ["mineaeronatics"],
    "CHANGELOG.md": ["changelog"],
    "docs/release-snapshot.md": ["first-frozen-010", "private-archive-receipts"],
    "docs/work-order.md": [
        "canonical-work-order-checklist",
        "p0-owner-workstation-decisions-and-playtests",
        "p1-pack-correctness-gameplay-risks-runtime",
        "p2-audits-warnings-config-and-log-follow-ups",
        "p3-distribution-release-gate-blocked",
        "p4-deferred-productcandidate-items",
    ],
    "research/README.md": ["research-and-test-evidence"],
}
PUBLIC_TOOLS = frozenset(
    {
        "build-pakku.sh",
        "build-server-zip.py",
        "check.py",
        "audit-pakku.py",
        "validate-pack.py",
        "receipt.py",
        "compare-pack-archives.py",
        "heavy-jvm.py",
    }
)
INTERNAL_TOOLS = frozenset(
    {
        "audit-versions.py",
        "compat-generate.py",
        "validate-csvs.py",
    }
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
OPENWIKI = (
    tuple(str(path.relative_to(ROOT)) for path in sorted((ROOT / "openwiki").rglob("*.md")))
    if (ROOT / "openwiki").is_dir()
    else ()
)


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


class DocsTest(unittest.TestCase):
    def test_internal_links_resolve(self):
        cache = {}
        broken = []
        for rel in LIVING + OPENWIKI:
            source = ROOT / rel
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

    def test_tool_coverage_both_ways(self):
        on_disk = {path.name for path in (ROOT / "tools").iterdir() if path.is_file()}
        self.assertEqual(on_disk, PUBLIC_TOOLS | INTERNAL_TOOLS)
        reference = text("AGENTS.md")
        self.assertTrue(PUBLIC_TOOLS <= set(re.findall(r'<a id="([^"]+)"', reference)))
        for name in INTERNAL_TOOLS:
            self.assertIn(name, reference)

    def test_every_reference_entry_links_to_learn(self):
        sections = re.split(r'<a id="([^"]+)"></a>', text("AGENTS.md"))
        entries = {sections[i]: sections[i + 1] for i in range(1, len(sections), 2)}
        for name in PUBLIC_TOOLS:
            self.assertRegex(
                entries[name],
                r"\]\(#(?:learn-the-pack|snapshots-and-the-pipeline|verification-and-evidence|sides-and-overrides|distribution-gate|runtime-and-server-safety)\)",
                name,
            )

    def test_tool_mentions_link_to_reference(self):
        for rel in LIVING:
            if rel == "AGENTS.md":
                continue
            cleaned = LINK_RE.sub("", FENCE_RE.sub("", text(rel)))
            for name in PUBLIC_TOOLS:
                self.assertNotIn(name, cleaned, f"{rel}: unlinked mention of {name}")

    def test_examples_name_real_commands(self):
        blocks = [
            block.splitlines()
            for block in re.findall(r"```sh\n(.*?)```", text("AGENTS.md"), re.DOTALL)
        ]
        self.assertIn(["python3 tools/check.py --self-test", "python3 tools/check.py"], blocks)
        self.assertTrue(
            any(line.startswith("python3 tools/receipt.py --label") for b in blocks for line in b)
        )
        for tool in re.findall(r"tools/[\w.-]+", text("AGENTS.md")):
            self.assertTrue((ROOT / tool).exists(), f"AGENTS.md: {tool} does not exist")


if __name__ == "__main__":
    unittest.main()
