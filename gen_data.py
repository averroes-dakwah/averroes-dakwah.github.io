# Builds data.js (titles from CAPTION.md, description = each episode's opening line, duration from the web encode).
import json, re, subprocess
SRC = [("Claude 101", r"G:\kodok-kelas-claude", "Kenalan dengan Claude dari nol: percakapan pertama, Projects, Artifacts, Skills, Connectors, Research, sampai contoh pemakaian per peran."),
       ("AI Fluency", r"G:\kodok-kelas-claude-2", "Cara bekerja bersama AI dengan baik lewat kerangka 4D: Delegation, Description, Discernment, Diligence."),
       ("Claude Code 101", r"G:\kodok-kelas-claude-3", "Claude yang bekerja di folder proyekmu: putaran agen, konteks, izin, CLAUDE.md, alur kerja, skill, subagen, MCP, dan hooks.")]
out = []
for si, (name, root, blurb) in enumerate(SRC, 1):
    titles = re.findall(r"^## E(\d+) — (.+)$", open(root + r"\CAPTION.md", encoding="utf-8").read(), re.M)
    eps = []
    for n, t in titles:
        line = json.load(open(rf"{root}\ep{n}\tools\script.json", encoding="utf-8"))[0]
        v = f"videos/s{si}/e{n}.mp4"
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]).decode().strip())
        eps.append({"t": t.strip(), "d": line, "src": v, "poster": f"videos/s{si}/e{n}.jpg", "dur": round(dur, 1)})
    out.append({"name": name, "blurb": blurb, "eps": eps})
open("data.js", "w", encoding="utf-8").write("const SEASONS = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
print([len(s["eps"]) for s in out])
