#!/usr/bin/env python3
"""pacemaker-practice/index.html にテスト用レイヤを足して pacemaker-test/index.html を作る。

総合演習を更新したら、このスクリプトをもう一度走らせるとテスト側にも反映される。
    python3 tools/build-pacemaker-test.py
"""
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "pacemaker-practice" / "index.html").read_text(encoding="utf-8")
layer = (root / "tools" / "pacemaker-test-layer.html").read_text(encoding="utf-8")
# デバイス認定士 想定問題の問題集は別ファイルに置き、レイヤの目印の場所に差し込む
mark = "/*@CERT_QUESTIONS@*/"
if layer.count(mark) != 1:
    raise SystemExit("レイヤに想定問題の差し込み位置が見つかりません")
layer = layer.replace(mark, (root / "tools" / "cert-questions.js").read_text(encoding="utf-8"))

tail = "</body></html>"
at = src.rfind(tail)
if at < 0:
    raise SystemExit("pacemaker-practice/index.html の末尾が想定と違います")
if "window.PMSIM=" not in src:
    raise SystemExit("総合演習に window.PMSIM が見つかりません")
out = src[:at] + layer + "\n" + src[at:]
out = out.replace("<title>ペースメーカ総合演習</title>", "<title>ペースメーカ理解度テスト</title>", 1)

dst = root / "pacemaker-test" / "index.html"
dst.parent.mkdir(exist_ok=True)
dst.write_text(out, encoding="utf-8")
print(f"{dst.relative_to(root)}: {len(out.encode('utf-8')):,} bytes")
