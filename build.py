"""Build a static Kodi repository from reviewed, versioned ZIPs. Python 3.9+."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
BASE = "https://jk0666.github.io/repository.jk0666/"
RID = "repository.jk0666"
LANGS = ["en_GB", "zh_TW", "zh_CN"]
EMBY = "plugin.service.emby-next-gen"
ROON = "plugin.audio.roon"
HUD = "service.le.monitor"
RELINK = "service.elec.hdmirelink"
VIDEO = "plugin.video.emby-next-gen"
RK = "script.elec.bootanimation.rk"
EXPECTED = {RID, EMBY, VIDEO, ROON, HUD, RELINK, RK, "script.elec.bootanimation"}
RETIRED = {EMBY: {"12.5.5.1", "12.5.5.2", "12.5.5.3", "12.5.5.4", "12.5.5.5"}, HUD: {"1.5.0", "1.4.3.2", "1.4.0", "1.4.3", "1.4.3.1"}}


def valid(ok, msg):
    if not ok:
        raise ValueError(msg)


def safe(name):
    valid(name and not name.startswith("/") and "\\" not in name and
          ".." not in PurePosixPath(name).parts and ":" not in name, name)
    return name


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def digest(path):
    put(Path(str(path)+".sha256"), (hashlib.sha256(path.read_bytes()).hexdigest()+"\n").encode())


def localized(meta, tag, texts):
    for lang, text in zip(LANGS, texts):
        if meta.find(f"{tag}[@lang='{lang}']") is None:
            ET.SubElement(meta, tag, lang=lang).text = text


def metadata(a, out):
    aid = a.get("id")
    m = a.find("extension[@point='xbmc.addon.metadata']")
    valid(m is not None, aid)
    if aid == RELINK and a.get("version") == "1.0.2":
        a.set("name", "ELEC HDMI Relink (Beta)")
        labels = {"en_GB": "Beta", "zh_TW": "測試版", "zh_CN": "测试版"}
        for item in m:
            lang = item.get("lang")
            if lang in labels and item.tag in ("summary", "description"):
                item.text = labels[lang] + " · " + (item.text or "")
        localized(m, "news", [
            "Beta for Intel LibreELEC. Read-only checks on NUC11 Hades. Run the compatibility check before use.",
            "Intel LibreELEC 測試版。NUC11 Hades 已通過只讀檢查，請自行執行兼容性檢查。實際黑屏恢復仍待驗證。",
            "Intel LibreELEC 测试版。NUC11 Hades 已通过只读检查，请自行运行兼容性检查。实际黑屏恢复仍待验证。"])
    if aid == VIDEO:
        localized(m, "summary", ["Video Helper for Emby dynamic libraries", "Emby 動態分庫助手", "Emby 动态分库助手"])
        localized(m, "description", ["Install Emby NextGen first.", "請先安裝 Emby NextGen。", "请先安装 Emby NextGen。"])
    if aid == EMBY:
        # Use the package's own localized release status and notes.
        for lang in LANGS:
            for field in ("summary", "description", "news"):
                valid(m.findtext(f"{field}[@lang='{lang}']"), (aid, field, lang))
    updates = {
        HUD: [a.findtext(f".//news[@lang='{lang}']") for lang in ("en_GB", "zh_TW", "zh_CN")],
        "script.elec.bootanimation": ["CE static splash and single playback. Reapply older CE animations after upgrading.",
            "CE 靜態過場後單次播放，舊版動畫升級後需重新套用。", "CE 静态过场后单次播放，旧版动画升级后需重新应用。"],
        RK: ["One boot on LibreELEC R2011 only. Other RK3588/S devices get diagnostics only.",
             "只限 LibreELEC R2011 單次試播，其他 RK3588／S 僅供檢測。", "仅限 LibreELEC R2011 单次试播，其他 RK3588／S 仅供检测。"]
    }
    if aid in updates:
        labels = ["Release","正式版","正式版"]
        localized(m, "description", ["", "", ""])
        localized(m, "news", updates[aid])
        for lang, label, note in zip(LANGS, labels, updates[aid]):
            desc = m.find(f"description[@lang='{lang}']")
            body = desc.text or ""
            if aid == HUD and a.get("version") in {"1.5.2", "1.6.0", "1.6.2", "1.6.3"}:
                # Keep history in the news field and show the current description once.
                desc.text = (label + " · " + body).strip()
                continue
            desc.text = (label + " · " + note + "\n" + body).strip()
            summary = m.find(f"summary[@lang='{lang}']")
            if summary is not None:
                summary.text = label + " · " + (summary.text or "")
    if aid == ROON and a.get("version") == "0.2.2":
        notes = ["Set the Roon Server LAN IPv4 address first. Requires Python 3.10+ on LibreELEC. Improved 4K interface, playlists and optional Harmony volume control.",
                 "請先設定 Roon Server 內網 IPv4 位址。適用於 LibreELEC，需 Python 3.10+。改進 4K 介面、播放清單及選用的 Harmony 音量控制。",
                 "请先设置 Roon Server 内网 IPv4 地址。适用于 LibreELEC，需 Python 3.10+。改进 4K 界面、播放列表及可选的 Harmony 音量控制。"]
        localized(m, "news", notes)
        for lang, note in zip(LANGS, notes):
            desc = m.find(f"description[@lang='{lang}']")
            desc.text = note+"\n\n"+desc.text
    for img in sorted((ROOT/"previews"/aid).glob("*.png")):
        path = "previews/"+img.name
        put(out/aid/path, img.read_bytes())
        ET.SubElement(m.find("assets"),"screenshot").text = path


def localize_page(html):
    catalog = json.loads((ROOT / "translations.json").read_text(encoding="utf-8"))
    messages = {k: v for k, v in catalog.items() if k in html or k == "已複製源地址"}
    css = (ROOT / "language.css").read_text(encoding="utf-8")
    js = (ROOT / "language.js").read_text(encoding="utf-8")
    picker = (
        '<div class="languages" role="group" aria-label="語言">'
        '<button lang="zh-Hant">繁中</button><button lang="zh-Hans">简中</button>'
        '<button lang="en">EN</button></div>'
    )
    payload = json.dumps(messages, ensure_ascii=False).replace("<", r"\u003c")
    scripts = f'<script type="application/json" id="messages">{payload}</script><script>{js}</script>'
    html = html.replace("</style>", css + "</style><body>" + picker, 1)
    return html.replace("</html>", scripts + "</body></html>").encode("utf-8")


def build(out):
    out.mkdir(parents=True, exist_ok=False)
    index = ET.Element("addons")
    seen = set()
    for src in sorted((ROOT/"packages").glob("*.zip")):
        with ZipFile(src) as z:
            names = z.namelist()
            valid(len(names)==len(set(names)) and z.testzip() is None,src)
            [manifest] = [n for n in names if n.endswith("/addon.xml") and n.count("/")==1]
            a = ET.fromstring(z.read(manifest))
            aid, v = a.attrib["id"], a.attrib["version"]
            valid(aid in EXPECTED and aid not in seen and v not in RETIRED.get(aid, set()), src)
            canonical = f"{aid}-{v}.zip"
            # Preserve the upstream Next Gen release number and its extra patch component.
            version_pattern = r"[0-9]+(?:\.[0-9]+){2,4}" if aid == EMBY else r"[0-9]+(?:\.[0-9]+){2,3}"
            valid(re.fullmatch(version_pattern, v) and src.name == canonical, src)
            seen.add(aid)
            for entry in z.infolist():
                valid(safe(entry.filename).startswith(aid+"/") and (entry.external_attr>>28)!=10,entry.filename)
            for ext in a.findall("extension"):
                if ext.get("library"):
                    valid(aid+"/"+safe(ext.get("library")) in names, ext.get("library"))
            target = out/aid/src.name
            put(target, src.read_bytes())
            digest(target)
            for art in a.findall(".//assets/*"):
                path = safe(art.text)
                put(out/aid/path, z.read(aid+"/"+path))
            if aid == RID:
                valid(a.findtext(".//datadir")==BASE, "Unexpected repository URL")
                put(out/src.name,src.read_bytes())
                digest(out/src.name)
                installer = src.name
            metadata(a, out)
            index.append(a)
    # Offer selected downloads separately from the Kodi update index.
    for aid, version in ((HUD, "1.6.2"), (HUD, "1.6.0"), (EMBY, "12.5.5.8.1"), (HUD, "1.5.2"), (EMBY, "12.5.5.8"), (HUD, "1.5.1"), (HUD, "1.5.0"), (HUD, "1.4.3.2"), (EMBY, "12.5.5.2"), (EMBY, "12.5.5.7~rc5.1")):
        previous = f"{aid}-{version}.zip"
        source = ROOT / "archive" / previous
        with ZipFile(source) as z:
            old = ET.fromstring(z.read(f"{aid}/addon.xml"))
            valid(z.testzip() is None and old.get("id") == aid and
                  old.get("version") == version, source)
        put(out/aid/previous, source.read_bytes())
        digest(out/aid/previous)
    # The historical RC5 link distributed RC5.2. Preserve both exact URLs.
    archive = ROOT / "archive" / f"{EMBY}-12.5.5.7~rc5.zip"
    with ZipFile(archive) as z:
        meta = ET.fromstring(z.read(f"{EMBY}/addon.xml"))
        valid(z.testzip() is None and meta.get("id") == EMBY and
              meta.get("version") == "12.5.5.7~rc5.2", archive)
    for alias in (archive.name, f"{EMBY}-12.5.5.7~rc5.2.zip"):
        put(out/EMBY/alias, archive.read_bytes())
        digest(out/EMBY/alias)
    valid(seen==EXPECTED,seen)
    put(out/"addons.xml",ET.tostring(index, encoding="utf-8", xml_declaration=True))
    digest(out/"addons.xml")
    page=(ROOT/"index.template.html").read_text(encoding="utf-8").replace("@INSTALLER@",installer)
    put(out/"index.html",localize_page(page))
    for detail in sorted((ROOT / "pages").glob("*.html")):
        put(out / detail.name, localize_page(detail.read_text(encoding="utf-8")))
    for clip in sorted((ROOT / "animations").glob("*.MP4")):
        put(out / "animations" / clip.name, clip.read_bytes())
    print("Verified and indexed",sorted(seen))


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"_site")
