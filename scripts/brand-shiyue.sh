#!/usr/bin/env bash
# 一次性品牌化：applicationId -> com.shiyue.reader，应用名 -> 拾阅，Google Services 包名对齐。
# 幂等：已改过的文件不会再次改动；有改动时提交回 main（不触发 bootstrap.yml，本脚不在其 paths 内）。
set -euo pipefail

python3 - <<'PY'
import json, re, pathlib

changed = []

# 1. applicationId
p = pathlib.Path("app/build.gradle.kts")
s = p.read_text(encoding="utf-8")
s2 = s.replace('applicationId = "io.legato.kazusa"', 'applicationId = "com.shiyue.reader"')
if s2 != s:
    p.write_text(s2, encoding="utf-8")
    changed.append(str(p))

# 2. 应用名（四个 locale 的 app_name）
for f in ["app/src/main/res/values/strings.xml",
          "app/src/main/res/values-zh-rCN/strings.xml",
          "app/src/main/res/values-zh-rHK/strings.xml",
          "app/src/main/res/values-zh-rTW/strings.xml"]:
    q = pathlib.Path(f)
    if not q.is_file():
        continue
    t = q.read_text(encoding="utf-8")
    t2 = re.sub(r'(<string name="app_name"[^>]*>)[^<]*(</string>)', r'\1拾阅\2', t)
    if t2 != t:
        q.write_text(t2, encoding="utf-8")
        changed.append(f)

# 3. Google Services 包名
q = pathlib.Path("app/google-services.json")
if q.is_file():
    data = json.loads(q.read_text(encoding="utf-8"))
    dirty = False
    for c in data.get("client", []):
        info = c.get("client_info", {}).get("android_client_info", {})
        pkg = info.get("package_name", "")
        if pkg.startswith("io.legato.kazusa"):
            info["package_name"] = "com.shiyue.reader" + pkg[len("io.legato.kazusa"):]
            dirty = True
    if dirty:
        q.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        changed.append(str(q))

print("branded:" if changed else "already-branded:", *changed)
PY

if git diff --quiet; then
  echo "no change, skip commit"
  exit 0
fi

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add -A
git commit -m "brand: 拾阅（applicationId com.shiyue.reader，应用名拾阅）"
git pull --rebase origin main || true
git push origin HEAD:main || true
