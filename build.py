"""Draws card-dark.svg and card-light.svg. Edit ROWS, then run: python3 build.py"""
from html import escape

THEMES = {
    "dark": dict(bg="#0d1117", bar="#161b22", line="#30363d", fg="#c9d1d9", dim="#8b949e",
                 add="#3fb950", chg="#d29922", rem="#f85149", bug="#a371f7", hi="#58a6ff"),
    "light": dict(bg="#ffffff", bar="#f6f8fa", line="#d0d7de", fg="#1f2328", dim="#656d76",
                  add="#1a7f37", chg="#9a6700", rem="#cf222e", bug="#8250df", hi="#0969da"),
}

# (color key, text). "" = blank line.
ROWS = [
    ("dim", "~ $ cat PATCH_NOTES.md"),
    "",
    ("hi", "johnny v2026.12"),
    ("dim", "info sci @ umd '27  ·  ex-intern @ ibm"),
    "",
    ("add", "+ ADDED"),
    ("fg", "  + roblox games where you run over your friends"),
    ("fg", "  + ai coding agents named friday, jarvis and ultron"),
    ("fg", "  + a raspberry pi that hunts marketplace deals while i sleep"),
    ("fg", "  + prediction-market research (read-only. i never trade.)"),
    "",
    ("chg", "~ CHANGED"),
    ("fg", "  ~ stack: python · luau · swift · typescript · go"),
    ("fg", "  ~ infra: sqlite · supabase · azure · one (1) raspberry pi"),
    ("fg", "  ~ copilots: claude code · local qwen on ollama"),
    "",
    ("rem", "- REMOVED"),
    ("fg", "  - todo apps, tutorial clones, the wall of badges"),
    "",
    ("bug", "! KNOWN ISSUES"),
    ("fg", "  ! found a trading edge once. it was look-ahead bias."),
    ("fg", "  ! bio still says \"struggling programmer\" (wontfix)"),
]

W, PAD, TOP, LH = 840, 28, 74, 23
H = TOP + LH * len(ROWS) + 34

for name, c in THEMES.items():
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Johnny\'s patch notes">',
        "<style>text{font:14px ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;white-space:pre}"
        ".b{font-weight:700}.cur{animation:k 1.1s steps(1) infinite}@keyframes k{50%{opacity:0}}</style>",
        f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{c["bg"]}" stroke="{c["line"]}"/>',
        f'<path d="M.5 38V10.5a10 10 0 0 1 10-10h{W-21}a10 10 0 0 1 10 10V38z" fill="{c["bar"]}" stroke="{c["line"]}"/>',
        '<circle cx="22" cy="19" r="6" fill="#ff5f57"/><circle cx="42" cy="19" r="6" fill="#febc2e"/><circle cx="62" cy="19" r="6" fill="#28c840"/>',
        f'<text x="{W/2}" y="24" text-anchor="middle" fill="{c["dim"]}">johnny@umd: ~/life</text>',
    ]
    y = TOP - LH
    for row in ROWS:
        y += LH
        if not row:
            continue
        key, text = row
        bold = ' class="b"' if key != "fg" and key != "dim" else ""
        if key == "fg":  # color the leading marker like its section
            mark = text.strip()[0]
            mc = {"+": "add", "~": "chg", "-": "rem", "!": "bug"}[mark]
            head, tail = text[:3], text[3:]
            out.append(f'<text x="{PAD}" y="{y}" xml:space="preserve"><tspan fill="{c[mc]}">{escape(head)}</tspan><tspan fill="{c["fg"]}">{escape(tail)}</tspan></text>')
        else:
            out.append(f'<text x="{PAD}" y="{y}" xml:space="preserve"{bold} fill="{c[key]}">{escape(text)}</text>')
    out.append(f'<rect class="cur" x="{PAD}" y="{y+9}" width="9" height="17" fill="{c["fg"]}"/>')
    out.append("</svg>")
    open(f"card-{name}.svg", "w").write("\n".join(out))
