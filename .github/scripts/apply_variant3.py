import pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ART = ROOT / "Telegram/Resources/art"
SRC_ART = ROOT / ".github/variant3/art"

def sub(path, pairs):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            sys.exit(f"pattern not found in {path}: {old}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")

sub("Telegram/SourceFiles/core/version.h", [
    ("{F219AEB6-F9B4-48AA-B0B8-9878C2FD08DF}", "{D3A5BBCA-D135-4297-A4C9-A38D58BC312E}"),
    ('"AyuGram Desktop 2"', '"AyuGram Desktop 3"'),
    ('AppFile = "AyuGram2"', 'AppFile = "AyuGram3"'),
])
sub("Telegram/CMakeLists.txt", [('"AyuGram2"', '"AyuGram3"')])
sub("Telegram/SourceFiles/core/application.cpp", [('u"AyuGram2"_q', 'u"AyuGram3"_q')])
sub("Telegram/SourceFiles/platform/win/windows_app_user_model_id.cpp", [
    ('L"AyuGram.AyuGramDesktop2"', 'L"AyuGram.AyuGramDesktop3"')])
sub("Telegram/Resources/winrc/Telegram.rc", [('"AyuGram Desktop 2"', '"AyuGram Desktop 3"')])

n = 0
for f in SRC_ART.rglob("*"):
    if f.is_file():
        dst = ART / f.relative_to(SRC_ART)
        if not dst.exists() and f.name != "app.png":
            sys.exit(f"unexpected new asset {dst}")
        shutil.copyfile(f, dst)
        n += 1
print("variant 3 applied, icons replaced:", n)
