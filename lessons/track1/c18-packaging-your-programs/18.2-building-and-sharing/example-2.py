import zipfile
from pathlib import Path

# A wheel is a ZIP file with a fixed layout; this builds a tiny one by hand to look inside.
wheel = Path("teatime-0.1.0-py3-none-any.whl")
with zipfile.ZipFile(wheel, "w") as z:
    z.writestr("teatime/__init__.py", "")
    z.writestr("teatime/cli.py", "def main(): print('brew!')\n")
    z.writestr("teatime-0.1.0.dist-info/METADATA", "Metadata-Version: 2.1\nName: teatime\nVersion: 0.1.0\n")
    z.writestr("teatime-0.1.0.dist-info/entry_points.txt", "[console_scripts]\nteatime = teatime.cli:main\n")

name, version, python_tag, abi, platform = wheel.stem.split("-")
print(f"name={name} version={version} python={python_tag} abi={abi} platform={platform}")
with zipfile.ZipFile(wheel) as z:
    for item in z.namelist():
        print(" ", item)
    print(z.read("teatime-0.1.0.dist-info/entry_points.txt").decode())