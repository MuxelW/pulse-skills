#!/usr/bin/env python3
"""Baut je Skill ein ZIP (für den Upload in Claude Desktop/Web) und ein Gesamtpaket .plugin nach dist/."""
import pathlib, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
dist = root / "dist"
dist.mkdir(exist_ok=True)

for skill in sorted((root / "skills").iterdir()):
    if not (skill / "SKILL.md").exists():
        continue
    with zipfile.ZipFile(dist / f"{skill.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in skill.rglob("*"):
            if f.is_file():
                z.write(f, pathlib.Path(skill.name) / f.relative_to(skill))
    print("Skill:", skill.name)

with zipfile.ZipFile(dist / "pulse-skills.plugin", "w", zipfile.ZIP_DEFLATED) as z:
    for f in root.rglob("*"):
        rel = f.relative_to(root)
        if f.is_file() and rel.parts[0] not in {"dist", ".git"}:
            z.write(f, rel)
print("Plugin: dist/pulse-skills.plugin")
