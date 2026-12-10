import pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ART = ROOT / "Telegram/Resources/art"
N = sys.argv[1] if len(sys.argv) > 1 else sys.exit("usage: apply_variant.py 1|3")
GUIDS = {"1": "{8499156E-570D-4087-AF67-BD0C1D7BDE08}", "3": "{D3A5BBCA-D135-4297-A4C9-A38D58BC312E}"}
if N not in GUIDS:
    sys.exit("variant must be 1 or 3")
SRC_ART = ROOT / f".github/variant{N}/art"

def sub(path, pairs):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            sys.exit(f"pattern not found in {path}: {old}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")

sub("Telegram/SourceFiles/core/version.h", [
    ("{F219AEB6-F9B4-48AA-B0B8-9878C2FD08DF}", GUIDS[N]),
    ('"AyuGram Desktop 2"', f'"AyuGram Desktop {N}"'),
    ('AppFile = "AyuGram2"', f'AppFile = "AyuGram{N}"'),
])
sub("Telegram/CMakeLists.txt", [('"AyuGram2"', f'"AyuGram{N}"')])
sub("Telegram/SourceFiles/core/application.cpp", [('u"AyuGram2"_q', f'u"AyuGram{N}"_q')])
sub("Telegram/SourceFiles/platform/win/windows_app_user_model_id.cpp", [
    ('L"AyuGram.AyuGramDesktop2"', f'L"AyuGram.AyuGramDesktop{N}"')])
sub("Telegram/Resources/winrc/Telegram.rc", [('"AyuGram Desktop 2"', f'"AyuGram Desktop {N}"')])

n = 0
for f in SRC_ART.rglob("*"):
    if f.is_file():
        dst = ART / f.relative_to(SRC_ART)
        if not dst.exists() and f.name != "app.png":
            sys.exit(f"unexpected new asset {dst}")
        shutil.copyfile(f, dst)
        n += 1
print(f"variant {N} applied, icons replaced:", n)
