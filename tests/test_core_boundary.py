"""Keep the shared distribution independent of target-specific data."""
import hashlib
import re
import subprocess
import unicodedata
import unittest

from adapters.codex.install import EXTENSIONS_ROOT, ROOT, list_builtin_extensions, load_catalog, load_extension


# Reviewed regressions grouped by normalized length. Do not embed original
# project names or domain examples in a source file, including this test.
FINGERPRINTS = {
    2: {
        "3d5436ea23d2e9a2", "5d3ba34cc66cea45", "f1c91e1d205cdacd", "68f34aa50ba7c59c",
        "fb1c448c5346a905", "251d9be11de05a50", "7454c5ad54ac397e", "ffc624300de8f2e1",
        "e00ae0bc9434a02b", "847c5f681ce955a0", "81b430b696435180", "ff534801b8fd798d",
        "991e63fe292063b6", "1433b0e66934d788", "f3c647c321ac08b8"
    },
    3: {"ab1054f53c1f017f"},
    4: {"a26477279ed9e33b", "830e4796cae31634", "8426be893b6a6a2f"},
    6: {"2a82e52f9257715a"},
    7: {"f60ed56a9c827589"},
    8: {"4c8dcd1dc8a3fdf3", "05aa91d178aac2aa"},
    9: {"c6d70720ff0e5acb"},
    11: {"623f721c5c57dd5d"},
    12: {"877bb73d7036f3a7"},
    14: {"9b7b22ad9e1c7407"},
    15: {"f18e127a32632a98", "2831fb6e82fe184e"},
    19: {"99e7d15898fd0d16"},
    22: {"4edc34397dbea70f"},
    25: {"58b413545f8e50eb"},
    26: {"89a65b787c74ebce"},
}
REPOSITORY = re.compile(
    r"((?:[\w.-]+\.)?(?:github\.com|gitlab\.com|bitbucket\.org))[:/]([\w.-]+/[\w.-]+)", re.I
)
PRIVATE_HOME = re.compile(r"(?:[a-z]:[/\\]+users[/\\]+|/(?:users|home)/)[\w.-]+", re.I)


def normalize(text):
    return unicodedata.normalize("NFKC", text).casefold()


def fingerprint(text):
    return hashlib.sha256(normalize(text).encode("utf-8")).hexdigest()[:16]


def violation(line, blocked=FINGERPRINTS):
    text = normalize(line)
    if PRIVATE_HOME.search(text):
        return "absolute user path"
    for match in REPOSITORY.finditer(text):
        if match[1] != "github.com" or match[2].removesuffix(".git") != "yangjiantao/engineering-agents":
            return "external repository"
    for length, hashes in blocked.items():
        for start in range(len(text) - length + 1):
            if fingerprint(text[start:start + length]) in hashes:
                return "known project or domain marker"
    return None


def path_violation(path, entries):
    parts = path.relative_to(ROOT).parts
    if parts[0].casefold() in {"extensions", "projects"}:
        return "external content directory"
    if path.name.casefold() == "skill.md" and path.parent not in entries:
        return "unregistered entry"
    if parts[0].casefold() in {"roles", "skills"} and ROOT.joinpath(*parts[:2]) not in entries:
        return "unregistered entry directory"
    return None


def extension_path_violation(path, extension_entries):
    relative = path.relative_to(EXTENSIONS_ROOT)
    parts = relative.parts
    if len(parts) == 1 and parts[0].casefold() == "readme.md":
        return None
    if len(parts) < 2 or parts[0] not in extension_entries:
        return "unregistered extension directory"
    if path.suffix.casefold() == ".zip":
        return "binary archive in extension"
    entries = extension_entries[parts[0]]
    package_root = EXTENSIONS_ROOT / parts[0]
    if path.name.casefold() == "skill.md" and path.parent not in entries:
        return "unregistered extension entry"
    if parts[1].casefold() in {"roles", "skills"} and len(parts) >= 3:
        if package_root.joinpath(*parts[1:3]) not in entries:
            return "unregistered extension entry directory"
    return None


class CoreBoundaryTests(unittest.TestCase):
    def test_distribution(self):
        # Use the tracked inventory so generated environments stay out of scope.
        files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        entries = {entry.source for entry in load_catalog()[1]}
        extension_entries = {
            package.name: {entry.source for entry in load_extension(package)[1]}
            for package in list_builtin_extensions()
        }
        for name in files.decode("utf-8").split("\0"):
            if not name:
                continue
            path = ROOT / name
            with self.subTest(file=name):
                self.assertTrue(path.is_file() and path.resolve() == path)
                if path.is_relative_to(EXTENSIONS_ROOT):
                    self.assertIsNone(extension_path_violation(path, extension_entries))
                    for n, line in enumerate([name, *path.read_text(encoding="utf-8").splitlines()]):
                        self.assertIsNone(PRIVATE_HOME.search(normalize(line)), f"{name}:{n} absolute user path")
                else:
                    self.assertIsNone(path_violation(path, entries))
                    for n, line in enumerate([name, *path.read_text(encoding="utf-8").splitlines()]):
                        problem = violation(line)
                        self.assertIsNone(problem, f"{name}:{n} {problem}")

    def test_detection(self):
        marker = "example"
        rule = {len(marker): {fingerprint(marker)}}
        self.assertTrue(violation("prefix/ＥxAmPle.txt", rule))
        self.assertIsNone(violation("general instructions", rule))
        self.assertTrue(violation("https://github.com/" + "example/demo"))
        self.assertTrue(violation("/home/" + "example/tmp"))
        self.assertTrue(violation("C:\\Users\\" + "example\\tmp"))

    def test_private_paths_and_repository_hosts(self):
        self.assertTrue(violation("C:\\Users\\" + "Demo User\\tmp"))
        self.assertTrue(violation("/home/" + "example"))
        repository = "yangjiantao/engineering-agents"
        self.assertTrue(violation("https://gitlab.com/" + repository))
        self.assertTrue(violation("git@bitbucket.org:" + repository + ".git"))
        self.assertIsNone(violation("https://github.com/" + repository + "/tree/main"))

    def test_skill_files_must_be_directly_registered(self):
        registered = ROOT / "skills" / "example"
        self.assertIsNone(path_violation(registered / "SKILL.md", {registered}))
        for relative in (".agents/skills/extra/SKILL.md", "skills/example/extra/SKILL.md",
                         "docs/extra/skill.md"):
            with self.subTest(path=relative):
                self.assertTrue(path_violation(ROOT / relative, {registered}))
