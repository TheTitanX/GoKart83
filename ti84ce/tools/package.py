"""Package the primary GoKart CE build and its plain-text player guide."""
from hashlib import sha256
from zipfile import ZipFile, ZipInfo

import ce

ROOT = ce.ROOT
REPO = ROOT.parent


def package():
    binary = ROOT / "build/GOKARTCE.8xp"
    source = ROOT / "src/GOKARTCE.tibasic"
    guide = ROOT / "readme.txt"
    ce.verify(binary.read_bytes(), "GOKARTCE", source.read_text(encoding="utf-8"))
    target = REPO / "release/gokartce.zip"
    target.parent.mkdir(exist_ok=True)
    # Fixed metadata and stored entries make repeat builds byte-identical.
    with ZipFile(target, "w") as archive:
        for file in (binary, guide):
            entry = ZipInfo(file.name, (2026, 12, 13, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, file.read_bytes())
    with ZipFile(target) as archive:
        if archive.testzip() or archive.namelist() != [binary.name, guide.name]:
            raise ValueError("Invalid GoKart CE distribution")
        for file in (binary, guide):
            if archive.read(file.name) != file.read_bytes():
                raise ValueError(f"Archive mismatch for {file.name}")
    files = [target, binary, source, guide, *ROOT.glob("*.md"),
             *ROOT.glob("compat/GOKARTCE.*"), *ROOT.glob("tools/*.py")]
    lines = [f"{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(REPO).as_posix()}\n"
             for p in sorted(files)]
    (ROOT / "SHA256SUMS.txt").write_bytes("".join(lines).encode("ascii"))
    print("Verified", target.relative_to(REPO))


if __name__ == "__main__":
    package()
