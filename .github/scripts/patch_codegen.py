import pathlib, sys

root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2]
path = root / "Telegram/codegen/codegen/style/generator.cpp"
s = path.read_text(encoding="utf-8")

if "kFontSizable" in s:
    sys.exit("already patched")

def sub(old, new):
    global s
    if s.count(old) != 1:
        sys.exit(f"expected exactly one match, got {s.count(old)}: {old[:60]!r}")
    s = s.replace(old, new)

sub("const auto kWideMultiplicable = std::map<QString, QString>{",
    'const auto kFontSizable = std::map<QString, QString>{\n'
    '\t{"historyTextFont", "1.0"},\n'
    '};\n\n'
    "const auto kWideMultiplicable = std::map<QString, QString>{")

sub('\t\treturn QString("{ %1, FontFlags::from_raw(%2), %3 }").arg(pxValueName(v.size)).arg(v.flags).arg(family);',
    '\t\tconst auto fontSize = kFontSizable.contains(name)\n'
    '\t\t\t? QString("AyuTextSize::Scaled(%1)").arg(pxValueName(v.size))\n'
    '\t\t\t: pxValueName(v.size);\n'
    '\t\treturn QString("{ %1, FontFlags::from_raw(%2), %3 }").arg(fontSize).arg(v.flags).arg(family);')

sub('\tif (ayuIncluded) {\n\t\tsource_->include("ayu/ayu_ui_settings.h");\n\t}\n',
    '\tif (ayuIncluded) {\n\t\tsource_->include("ayu/ayu_ui_settings.h");\n\t}\n'
    '\tconst auto textSizeUsed = !module_.enumVariables([=](const Variable &value) -> bool {\n'
    '\t\tfor (const auto &name : value.name) {\n'
    '\t\t\tif (kFontSizable.contains(name)) {\n'
    '\t\t\t\treturn false;\n'
    '\t\t\t}\n'
    '\t\t}\n'
    '\t\treturn true;\n'
    '\t});\n'
    '\tif (textSizeUsed) {\n'
    '\t\tsource_->include("ayu/ayu_text_size.h");\n'
    '\t}\n')

path.write_text(s, encoding="utf-8")
print("codegen patched")
