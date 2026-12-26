"""Build a static Kodi repository from reviewed, versioned ZIPs. Python 3.9+."""
import hashlib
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
EXPECTED = {RID, EMBY, ROON, HUD, RELINK}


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
    if aid == EMBY:
        localized(m, "summary", ["Unofficial Emby NextGen for CoreELEC and LibreELEC",
            "Emby NextGen 非官方 CE／LE 版本","Emby NextGen 非官方 CE／LE 版本"])
        if a.get("version") == "12.5.5.1":
            texts = ["Candidate based on 12.5.5 beta. Background library covers, ClearLogo fallback and episode source selection on LibreELEC. CoreELEC validation pending.",
                     "基於 12.5.5 Beta 的候選版。改進背景分庫封面同步、透明標誌回退及 LE 劇集選源。CE 尚待驗收。",
                     "基于 12.5.5 Beta 的候选版。改进后台分库封面同步、透明标志回退及 LE 剧集选源。CE 尚待验收。"]
            localized(m, "description", texts)
            localized(m, "news", texts)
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
            valid(aid in EXPECTED and aid not in seen and re.fullmatch(r"[0-9]+(?:\.[0-9]+){2,3}", v),src)
            valid(src.name == f"{aid}-{v}.zip",src)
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
    valid(seen==EXPECTED,seen)
    put(out/"addons.xml",ET.tostring(index, encoding="utf-8", xml_declaration=True))
    digest(out/"addons.xml")
    page=(ROOT/"index.template.html").read_text(encoding="utf-8").replace("@INSTALLER@",installer)
    put(out/"index.html",page.encode())
    print("Verified and indexed",sorted(seen))


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"_site")
