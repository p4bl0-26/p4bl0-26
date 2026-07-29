# -*- coding: utf-8 -*-
"""Builds dark.svg and light.svg GitHub profile hero banners (pure SVG + SMIL)."""

W, H = 1180, 610

MONO = "ui-monospace,SFMono-Regular,SF Mono,Menlo,Consolas,Liberation Mono,DejaVu Sans Mono,monospace"
SANS = "ui-sans-serif,-apple-system,BlinkMacSystemFont,Segoe UI,Inter,Helvetica Neue,Arial,sans-serif"

# ---------------------------------------------------------------- content
# ==== EDIT EVERYTHING IN THIS BLOCK, THEN RUN:  python3 build.py  ====
NAME   = "Himank Garg"
HANDLE = "p4bl0-26"

ROLES = [                                  # cycled with a typewriter effect
    "Founding Engineer @ BuildBazaarX",
    "Full Stack Developer",
    "Flutter App Developer",
    "AI & Agentic Systems",
    "Open Source Contributor",
]

INFO = [                                   # label, value  (keep labels short)
    ("location",  "Jaipur, Rajasthan, India"),
    ("education", "B.Tech CSE \u00b7 LNMIIT Jaipur \u00b7 2029"),
    ("focus",     "AI interiors marketplace \u00b7 Flutter \u00b7 React"),
    ("portfolio", "portfolio-himank-garg.vercel.app"),
    ("email",     "himankgarg2604@gmail.com"),
]

SKILLS = ["React", "Next.js", "TypeScript", "Node.js", "Tailwind", "Flutter",
          "Dart", "Python", "Supabase", "PostgreSQL", "Docker", "Git", "Figma", "AWS"]

SOCIALS = [("gh", "p4bl0-26"), ("in", "himank-garg"), ("x", "g_himank_26"), ("web", "portfolio")]

CAPTION = "./hello_world"                  # command shown under the portrait
# ==== END EDITABLE BLOCK ====


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


ROLE_LEN = [len(r) for r in ROLES]
ROLES    = [esc(r) for r in ROLES]
INFO     = [(esc(k), esc(v)) for k, v in INFO]

import json
ART   = json.load(open("art.json", encoding="utf-8"))
AROWS, ACOLS = ART["h"], ART["w"]

# ---------------------------------------------------------------- geometry
CARD = (10, 10, 1160, 590, 24)
LP_X, LP_W = 28, 428                      # left panel
RP_X, RP_W = 476, 676                     # right panel
P_Y, P_H   = 28, 554

AF   = 14.0                                # ascii font size
ACW  = AF * 0.6                            # ascii char width
ALH  = 17.0                                # ascii line height
AX   = LP_X + 20
ATOP = P_Y + 64                            # baseline of first ascii row

RX   = RP_X + 30                           # right panel content left edge
RW   = RP_W - 60                           # right panel content width

PAL = {
    "dark": dict(
        bg="#030712", panel="#0F172A", panel2="#0B1220",
        border="rgba(255,255,255,.08)", borderS="#FFFFFF", borderO=".10",
        text="#F8FAFC", muted="#94A3B8", dim="#64748B",
        a1="#7C3AED", a2="#22D3EE", a3="#10B981",
        ascii1="#34D399", ascii2="#22D3EE", ascii3="#4ADE80",
        fieldO=".085", tierO=(".26", ".55", "1"),
        nameEnd="#22D3EE", asciiFx="glow", asciiOp=".95", cardO=".55", panelO=".6",
        glowA="#22D3EE", glowB="#7C3AED", glowC="#10B981", glowO=".26",
        noise="#FFFFFF", noiseO=".05",
        sheen="#FFFFFF", sheenO=".055",
        dotR="#F87171", dotY="#FBBF24", dotG="#34D399",
        chip="#FFFFFF", chipO=".04", chipS="#FFFFFF", chipSO=".10",
        scan="#22D3EE", scanO=".14", part="#7DD3FC", partO=".55",
    ),
    "light": dict(
        bg="#FFFFFF", panel="#F1F5F9", panel2="#FFFFFF",
        border="rgba(15,23,42,.08)", borderS="#0F172A", borderO=".10",
        text="#0F172A", muted="#475569", dim="#64748B",
        a1="#2563EB", a2="#06B6D4", a3="#10B981",
        ascii1="#047857", ascii2="#0369A1", ascii3="#0E7490",
        fieldO=".10", tierO=(".24", ".52", "1"),
        nameEnd="#2563EB", asciiFx="tinyglow", asciiOp="1", cardO=".9", panelO=".85",
        glowA="#2563EB", glowB="#06B6D4", glowC="#10B981", glowO=".14",
        noise="#0F172A", noiseO=".035",
        sheen="#FFFFFF", sheenO=".35",
        dotR="#EF4444", dotY="#F59E0B", dotG="#10B981",
        chip="#0F172A", chipO=".035", chipS="#0F172A", chipSO=".10",
        scan="#2563EB", scanO=".10", part="#2563EB", partO=".35",
    ),
}


def wrap_pills(items, fs, padx, gap, maxw):
    cw = fs * 0.6
    rows, cur, cw_used = [], [], 0.0
    for s in items:
        w = len(s) * cw + padx * 2
        add = w if not cur else w + gap
        if cw_used + add > maxw and cur:
            rows.append(cur); cur, cw_used = [(s, w)], w
        else:
            cur.append((s, w)); cw_used += add
    if cur:
        rows.append(cur)
    return rows


def type_anim(attr, char_w, n, slot, total, dur_type, hold, target="width"):
    """discrete char-by-char reveal inside one slot of a looping timeline"""
    t0 = slot
    steps = [round(i * char_w, 2) for i in range(n + 1)]
    times = [0.0]
    vals = ["0"]
    for i, v in enumerate(steps):
        times.append((t0 + dur_type * i / n) / total)
        vals.append(str(v))
    times.append((t0 + dur_type + hold) / total)
    vals.append(str(steps[-1]))
    times.append((t0 + dur_type + hold + 0.28) / total)
    vals.append("0")
    times.append(1.0)
    vals.append("0")
    kt = ";".join(f"{t:.5f}" for t in times)
    return kt, ";".join(vals)


def build(theme):
    c = PAL[theme]
    o = []
    A = o.append

    A(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
      f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" '
      f'aria-label="{NAME} &#8212; developer profile banner">')
    A(f'<title>{NAME} &#183; {HANDLE}</title>')

    # ============================================================ defs
    A("<defs>")
    A(f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
      f'<stop offset="0" stop-color="{c["a1"]}"/><stop offset=".5" stop-color="{c["a2"]}"/>'
      f'<stop offset="1" stop-color="{c["a3"]}"/></linearGradient>')

    # animated ascii gradient (shifts continuously)
    A(f'<linearGradient id="asciiG" gradientUnits="userSpaceOnUse" '
      f'x1="{AX}" y1="{ATOP-20}" x2="{AX+400}" y2="{ATOP+430}">'
      f'<stop offset="0" stop-color="{c["ascii2"]}">'
      f'<animate attributeName="stop-color" values="{c["ascii2"]};{c["ascii1"]};{c["ascii3"]};{c["ascii2"]}" dur="9s" repeatCount="indefinite"/></stop>'
      f'<stop offset=".45" stop-color="{c["ascii1"]}">'
      f'<animate attributeName="stop-color" values="{c["ascii1"]};{c["ascii3"]};{c["ascii2"]};{c["ascii1"]}" dur="9s" repeatCount="indefinite"/></stop>'
      f'<stop offset="1" stop-color="{c["ascii3"]}">'
      f'<animate attributeName="stop-color" values="{c["ascii3"]};{c["ascii2"]};{c["ascii1"]};{c["ascii3"]}" dur="9s" repeatCount="indefinite"/></stop>'
      f'<animateTransform attributeName="gradientTransform" type="translate" '
      f'values="0 0;40 -30;0 0;-40 30;0 0" dur="14s" repeatCount="indefinite"/>'
      f'</linearGradient>')

    A(f'<linearGradient id="nameG" gradientUnits="userSpaceOnUse" x1="{RX}" y1="110" x2="{RX+340}" y2="155">'
      f'<stop offset="0" stop-color="{c["text"]}"/><stop offset=".55" stop-color="{c["text"]}"/>'
      f'<stop offset="1" stop-color="{c["nameEnd"]}"/>'
      f'<animateTransform attributeName="gradientTransform" type="translate" values="-160 0;160 0;-160 0" dur="10s" repeatCount="indefinite"/>'
      f'</linearGradient>')

    A(f'<linearGradient id="shimmer" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="420" y2="180">'
      f'<stop offset="0" stop-color="{c["borderS"]}" stop-opacity="0"/>'
      f'<stop offset=".42" stop-color="{c["borderS"]}" stop-opacity="{c["borderO"]}"/>'
      f'<stop offset=".5" stop-color="{c["a2"]}" stop-opacity=".55"/>'
      f'<stop offset=".58" stop-color="{c["borderS"]}" stop-opacity="{c["borderO"]}"/>'
      f'<stop offset="1" stop-color="{c["borderS"]}" stop-opacity="0"/>'
      f'<animateTransform attributeName="gradientTransform" type="translate" values="-620 -260;1300 560" dur="7s" repeatCount="indefinite"/>'
      f'</linearGradient>')

    A(f'<linearGradient id="glassTop" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="{c["sheen"]}" stop-opacity="{c["sheenO"]}"/>'
      f'<stop offset="1" stop-color="{c["sheen"]}" stop-opacity="0"/></linearGradient>')

    A(f'<linearGradient id="sheen" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="260" y2="0">'
      f'<stop offset="0" stop-color="{c["sheen"]}" stop-opacity="0"/>'
      f'<stop offset=".5" stop-color="{c["sheen"]}" stop-opacity="{c["sheenO"]}"/>'
      f'<stop offset="1" stop-color="{c["sheen"]}" stop-opacity="0"/></linearGradient>')

    A(f'<linearGradient id="scanG" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="{c["scan"]}" stop-opacity="0"/>'
      f'<stop offset=".5" stop-color="{c["scan"]}" stop-opacity="{c["scanO"]}"/>'
      f'<stop offset="1" stop-color="{c["scan"]}" stop-opacity="0"/></linearGradient>')

    A(f'<linearGradient id="pillSweep" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="150" y2="0">'
      f'<stop offset="0" stop-color="{c["a2"]}" stop-opacity="0"/>'
      f'<stop offset=".5" stop-color="{c["a2"]}" stop-opacity=".30"/>'
      f'<stop offset="1" stop-color="{c["a2"]}" stop-opacity="0"/></linearGradient>')

    A(f'<linearGradient id="hair" x1="0" y1="0" x2="1" y2="0">'
      f'<stop offset="0" stop-color="{c["borderS"]}" stop-opacity="0"/>'
      f'<stop offset=".18" stop-color="{c["borderS"]}" stop-opacity="{c["borderO"]}"/>'
      f'<stop offset="1" stop-color="{c["borderS"]}" stop-opacity="0"/></linearGradient>')

    for gid, col in (("gA", c["glowA"]), ("gB", c["glowB"]), ("gC", c["glowC"])):
        A(f'<radialGradient id="{gid}"><stop offset="0" stop-color="{col}" stop-opacity="{c["glowO"]}"/>'
          f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')

    A('<filter id="soft" x="-60%" y="-60%" width="220%" height="220%">'
      '<feGaussianBlur stdDeviation="9"/></filter>')
    A('<filter id="glow" x="-40%" y="-40%" width="180%" height="180%">'
      '<feGaussianBlur stdDeviation="3.4" result="b"/>'
      '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    A('<filter id="tinyglow" x="-70%" y="-70%" width="240%" height="240%">'
      '<feGaussianBlur stdDeviation="1.6" result="b"/>'
      '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')

    # tiled noise (cheap: one small filtered tile repeated)
    A('<filter id="grain" x="0" y="0" width="100%" height="100%">'
      '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" stitchTiles="stitch"/>'
      '<feColorMatrix type="saturate" values="0"/></filter>')
    A(f'<pattern id="noise" width="140" height="140" patternUnits="userSpaceOnUse">'
      f'<rect width="140" height="140" filter="url(#grain)" opacity="{c["noiseO"]}"/></pattern>')

    A(f'<clipPath id="rootClip"><rect width="{W}" height="{H}" rx="26"/></clipPath>')
    A(f'<clipPath id="cardClip"><rect x="{CARD[0]}" y="{CARD[1]}" width="{CARD[2]}" height="{CARD[3]}" rx="{CARD[4]}"/></clipPath>')
    A(f'<clipPath id="lpClip"><rect x="{LP_X}" y="{P_Y}" width="{LP_W}" height="{P_H}" rx="16"/></clipPath>')

    # ascii typewriter mask: one white rect per line, width animates
    A('<mask id="asciiMask">')
    for i in range(AROWS):
        lw = ACOLS * ACW
        y = ATOP + i * ALH - AF
        f_ = 1.0 if i < 19 else max(0.10, 1.0 - (i - 18) / 7.5)
        g_ = format(int(255 * f_), "02x") * 3
        A(f'<rect x="{AX-1}" y="{y:.1f}" height="{ALH+2:.1f}" width="0" fill="#{g_}">'
          f'<animate attributeName="width" from="0" to="{lw:.1f}" begin="{0.25+i*0.055:.2f}s" dur="0.42s" fill="freeze"/></rect>')
    A('</mask>')

    # ---- skills pills geometry (needed for mask + sweep)
    PF, PPX, PGAP, PH = 13.0, 13.0, 8.0, 30.0
    rows = wrap_pills(SKILLS, PF, PPX, PGAP, RW)
    SK_TOP = 432.0
    pills = []
    for r, row in enumerate(rows):
        x = RX
        for s, w in row:
            pills.append((s, x, SK_TOP + r * (PH + 8), w))
            x += w + PGAP

    A('<mask id="pillMask">')
    for s, px, py, pw in pills:
        A(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{PH}" rx="{PH/2}" fill="#fff"/>')
    A('</mask>')
    A("</defs>")

    # ============================================================ background
    A(f'<rect width="{W}" height="{H}" rx="26" fill="{c["bg"]}"/>')
    A('<g clip-path="url(#rootClip)">')
    A('<g>')
    A(f'<ellipse cx="200" cy="120" rx="420" ry="300" fill="url(#gB)">'
      f'<animate attributeName="cx" values="200;300;180;200" dur="22s" repeatCount="indefinite"/>'
      f'<animate attributeName="cy" values="120;190;90;120" dur="19s" repeatCount="indefinite"/></ellipse>')
    A(f'<ellipse cx="980" cy="520" rx="460" ry="320" fill="url(#gA)">'
      f'<animate attributeName="cx" values="980;880;1030;980" dur="26s" repeatCount="indefinite"/>'
      f'<animate attributeName="cy" values="520;440;560;520" dur="21s" repeatCount="indefinite"/></ellipse>')
    A(f'<ellipse cx="700" cy="60" rx="360" ry="240" fill="url(#gC)" opacity=".7">'
      f'<animate attributeName="cy" values="60;140;40;60" dur="24s" repeatCount="indefinite"/></ellipse>')
    A('</g>')
    A(f'<rect width="{W}" height="{H}" rx="26" fill="url(#noise)"/>')

    # ============================================================ card
    A('<g clip-path="url(#cardClip)">')
    A(f'<rect x="{CARD[0]}" y="{CARD[1]}" width="{CARD[2]}" height="{CARD[3]}" rx="{CARD[4]}" '
      f'fill="{c["panel"]}" fill-opacity="{c["cardO"]}"/>')
    A(f'<rect x="{CARD[0]}" y="{CARD[1]}" width="{CARD[2]}" height="200" fill="url(#glassTop)"/>')
    # travelling glass sheen
    A(f'<g opacity=".8"><rect x="-300" y="{CARD[1]}" width="260" height="{CARD[3]}" fill="url(#sheen)" transform="skewX(-18)">'
      f'<animate attributeName="x" values="-320;1320" dur="9s" repeatCount="indefinite"/></rect></g>')
    A('</g>')
    A(f'<rect x="{CARD[0]}.5" y="{CARD[1]}.5" width="{CARD[2]-1}" height="{CARD[3]-1}" rx="{CARD[4]}" '
      f'fill="none" stroke="{c["borderS"]}" stroke-opacity="{c["borderO"]}"/>')
    A(f'<rect x="{CARD[0]}.5" y="{CARD[1]}.5" width="{CARD[2]-1}" height="{CARD[3]-1}" rx="{CARD[4]}" '
      f'fill="none" stroke="url(#shimmer)" stroke-width="1.4"/>')

    # ============================================================ LEFT PANEL
    A(f'<rect x="{LP_X}" y="{P_Y}" width="{LP_W}" height="{P_H}" rx="16" fill="{c["panel2"]}" '
      f'fill-opacity="{c["panelO"]}" stroke="{c["borderS"]}" stroke-opacity="{c["borderO"]}"/>')
    A(f'<text x="{LP_X+20}" y="{P_Y+28}" font-family="{MONO}" font-size="11" letter-spacing="2.4" '
      f'fill="{c["dim"]}">PORTRAIT.BIN</text>')
    A(f'<circle cx="{LP_X+LP_W-24}" cy="{P_Y+24}" r="3.2" fill="{c["a2"]}" filter="url(#tinyglow)">'
      f'<animate attributeName="opacity" values="1;.25;1" dur="2.2s" repeatCount="indefinite"/></circle>')

    A('<g clip-path="url(#lpClip)">')
    # halo behind portrait
    A(f'<ellipse cx="{LP_X+LP_W/2}" cy="{P_Y+300}" rx="190" ry="210" fill="url(#gA)" filter="url(#soft)">'
      f'<animate attributeName="opacity" values=".55;1;.55" dur="6s" repeatCount="indefinite"/></ellipse>')
    # floating + masked ascii
    A('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0;0 4;0 0" dur="11s" repeatCount="indefinite"/>')
    A(f'<g mask="url(#asciiMask)" font-family="{MONO}" font-size="{AF}" xml:space="preserve">')
    # faint field of drifting binary behind the figure
    A(f'<g fill="{c["ascii1"]}" opacity="{c["fieldO"]}">')
    for i, line in enumerate(ART["bg"]):
        if line.strip():
            A(f'<text x="{AX}" y="{ATOP + i*ALH:.1f}">{line}</text>')
    A('</g>')
    # the figure itself, in three brightness tiers
    for key, op, fx in (("t0", c["tierO"][0], None),
                        ("t1", c["tierO"][1], None),
                        ("t2", c["tierO"][2], c["asciiFx"])):
        A(f'<g fill="url(#asciiG)" opacity="{op}"' + (f' filter="url(#{fx})"' if fx else "") + '>')
        for i, line in enumerate(ART[key]):
            if line.strip():
                A(f'<text x="{AX}" y="{ATOP + i*ALH:.1f}">{line}</text>')
        A('</g>')
    A('</g></g>')
    # scanline sweep
    A(f'<rect x="{LP_X}" y="{P_Y}" width="{LP_W}" height="74" fill="url(#scanG)">'
      f'<animate attributeName="y" values="{P_Y-74};{P_Y+P_H}" dur="4.6s" repeatCount="indefinite"/></rect>')
    # faint horizontal crt lines
    for yy in range(P_Y + 6, P_Y + P_H, 4):
        A(f'<rect x="{LP_X}" y="{yy}" width="{LP_W}" height="1" fill="{c["borderS"]}" opacity=".025"/>')
    A('</g>')

    cap = f"{HANDLE}@github:~$ {CAPTION}"
    A(f'<text x="{AX}" y="{P_Y+P_H-22}" font-family="{MONO}" font-size="12.5" fill="{c["dim"]}" opacity="0">'
      f'<animate attributeName="opacity" values="0;1" begin="2.1s" dur=".5s" fill="freeze"/>'
      f'{HANDLE}@github:~$ <tspan fill="{c["a2"]}">{esc(CAPTION)}</tspan></text>')
    A(f'<rect x="{AX + len(cap)*7.5 + 4:.1f}" y="{P_Y+P_H-33}" width="8" height="14" fill="{c["a2"]}" opacity="0">'
      f'<animate attributeName="opacity" values="0;1;1;0;0;1" keyTimes="0;.35;.5;.5;.75;1" begin="2.3s" dur="1.1s" repeatCount="indefinite"/></rect>')

    # ============================================================ RIGHT PANEL
    A(f'<rect x="{RP_X}" y="{P_Y}" width="{RP_W}" height="{P_H}" rx="16" fill="{c["panel2"]}" '
      f'fill-opacity="{c["panelO"]}" stroke="{c["borderS"]}" stroke-opacity="{c["borderO"]}"/>')
    # title bar
    for i, col in enumerate((c["dotR"], c["dotY"], c["dotG"])):
        A(f'<circle cx="{RP_X+26+i*17}" cy="{P_Y+22}" r="5" fill="{col}" opacity=".9"/>')
    A(f'<text x="{RP_X+RP_W/2}" y="{P_Y+26}" text-anchor="middle" font-family="{MONO}" font-size="11.5" '
      f'fill="{c["dim"]}">{HANDLE} &#8212; zsh &#8212; 120&#215;40</text>')
    A(f'<rect x="{RP_X+1}" y="{P_Y+44}" width="{RP_W-2}" height="1" fill="url(#hair)"/>')

    # prompt
    A(f'<text x="{RX}" y="{P_Y+76}" font-family="{MONO}" font-size="12.5" fill="{c["dim"]}" opacity="0">'
      f'<animate attributeName="opacity" values="0;1" begin=".2s" dur=".4s" fill="freeze"/>'
      f'<tspan fill="{c["a3"]}">&#10095;</tspan> whoami</text>')

    # greeting
    A(f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin=".55s" dur=".6s" fill="freeze"/>')
    A(f'<text x="{RX}" y="{P_Y+118}" font-family="{SANS}" font-size="19" fill="{c["muted"]}">Hi</text>')
    A(f'<g transform="translate({RX+34},{P_Y+112})">'
      f'<text font-family="{SANS}" font-size="19" y="6">&#128075;</text>'
      f'<animateTransform attributeName="transform" type="rotate" values="0 9 -6;16 9 -6;-9 9 -6;16 9 -6;0 9 -6" dur="1.8s" '
      f'begin="1s;8s;16s" additive="sum"/></g>')
    A(f'<text x="{RX+66}" y="{P_Y+118}" font-family="{SANS}" font-size="19" fill="{c["muted"]}">I&#8217;m</text>')
    A(f'<text x="{RX}" y="{P_Y+160}" font-family="{SANS}" font-size="35" font-weight="700" '
      f'letter-spacing="-.6" fill="url(#nameG)">{NAME}</text>')
    A('</g>')

    # animated typing roles
    TOTAL = 20.0
    SLOT = TOTAL / len(ROLES)
    RF = 18.5
    RCW = RF * 0.6
    ry = P_Y + 196
    A(f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="1.15s" dur=".4s" fill="freeze"/>')
    A(f'<text x="{RX}" y="{ry}" font-family="{MONO}" font-size="{RF}" fill="{c["dim"]}">$</text>')
    for i, (role, n) in enumerate(zip(ROLES, ROLE_LEN)):
        cid = f"tp{i}"
        kt, vals = type_anim("width", RCW, n, i * SLOT, TOTAL, 1.5, SLOT - 2.4)
        A(f'<clipPath id="{cid}"><rect x="{RX+22}" y="{ry-20}" height="28" width="0">'
          f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" dur="{TOTAL}s" '
          f'calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
        A(f'<text x="{RX+22}" y="{ry}" clip-path="url(#{cid})" font-family="{MONO}" font-size="{RF}" '
          f'font-weight="600" fill="url(#accent)" xml:space="preserve">{role}</text>')
        # caret follows the typed text
        _cv = [str(round(RX + 24 + RCW * k, 1)) for k in range(n + 1)]
        _ck = [f"{(i*SLOT + 1.5*k/n)/TOTAL:.5f}" for k in range(n + 1)]
        cvals = ";".join([_cv[0]] + _cv + [_cv[-1]])
        ckt = ";".join(["0"] + _ck + ["1"])
        A(f'<rect y="{ry-15}" width="9" height="19" rx="1.5" fill="{c["a2"]}" x="{RX+24}" opacity="0">'
          f'<animate attributeName="x" values="{cvals}" keyTimes="{ckt}" dur="{TOTAL}s" calcMode="discrete" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="0;1;1;0;0" '
          f'keyTimes="0;{i*SLOT/TOTAL:.5f};{(i*SLOT+1.5+SLOT-2.4)/TOTAL:.5f};{(i*SLOT+1.5+SLOT-2.1)/TOTAL:.5f};1" '
          f'dur="{TOTAL}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    A('</g>')

    A(f'<rect x="{RX}" y="{P_Y+218}" width="{RW}" height="1" fill="url(#hair)"/>')

    # info rows
    iy = P_Y + 248
    for i, (k, v) in enumerate(INFO):
        A(f'<g opacity="0" transform="translate(0,8)">'
          f'<animate attributeName="opacity" values="0;1" begin="{1.5+i*0.22:.2f}s" dur=".5s" fill="freeze"/>'
          f'<animateTransform attributeName="transform" type="translate" values="0 8;0 0" '
          f'begin="{1.5+i*0.22:.2f}s" dur=".5s" fill="freeze"/>')
        A(f'<rect x="{RX}" y="{iy+i*28-9}" width="3" height="12" rx="1.5" fill="url(#accent)" opacity=".8"/>')
        A(f'<text x="{RX+14}" y="{iy+i*28}" font-family="{MONO}" font-size="12.5" fill="{c["dim"]}">{k}</text>')
        A(f'<text x="{RX+110}" y="{iy+i*28}" font-family="{MONO}" font-size="13" fill="{c["text"]}">{v}</text>')
        A('</g>')

    A(f'<rect x="{RX}" y="{P_Y+366}" width="{RW}" height="1" fill="url(#hair)"/>')

    # skills
    A(f'<text x="{RX}" y="{P_Y+392}" font-family="{MONO}" font-size="10.5" letter-spacing="2.6" '
      f'fill="{c["dim"]}" opacity="0"><animate attributeName="opacity" values="0;1" begin="2.4s" dur=".5s" fill="freeze"/>STACK</text>')
    A('<g>')
    for i, (s, px, py, pw) in enumerate(pills):
        b = 2.6 + i * 0.075
        A(f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{b:.2f}s" dur=".45s" fill="freeze"/>')
        A(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{PH}" rx="{PH/2}" '
          f'fill="{c["chip"]}" fill-opacity="{c["chipO"]}" stroke="{c["chipS"]}" stroke-opacity="{c["chipSO"]}"/>')
        A(f'<text x="{px+pw/2:.1f}" y="{py+PH/2+4.6:.1f}" text-anchor="middle" font-family="{MONO}" '
          f'font-size="{PF}" fill="{c["text"]}" fill-opacity=".92">{s}</text>')
        A('</g>')
    A('</g>')
    # sweeping highlight across the pills (stands in for hover glow)
    sk_bot = SK_TOP + len(rows) * (PH + 8)
    A(f'<g mask="url(#pillMask)"><rect x="0" y="{SK_TOP-4}" width="150" height="{sk_bot-SK_TOP+8}" fill="url(#pillSweep)">'
      f'<animate attributeName="x" values="{RX-160};{RX+RW+40}" dur="5.5s" begin="3.2s" repeatCount="indefinite"/></rect></g>')

    # socials
    sy = P_Y + 508
    sx = RX
    A(f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="3.1s" dur=".6s" fill="freeze"/>')
    for kind, label in SOCIALS:
        cw = len(label) * 7.5 + 62
        A('<g>')
        A(f'<rect x="{sx:.1f}" y="{sy}" width="{cw:.1f}" height="34" rx="10" fill="{c["chip"]}" '
          f'fill-opacity="{c["chipO"]}" stroke="{c["chipS"]}" stroke-opacity="{c["chipSO"]}"/>')
        gx, gy = sx + 18, sy + 17
        if kind == "gh":
            A(f'<g filter="url(#tinyglow)" stroke="{c["a2"]}" stroke-width="1.5" fill="none" stroke-linecap="round">'
              f'<circle cx="{gx-4}" cy="{gy-5}" r="2.6"/><circle cx="{gx-4}" cy="{gy+5}" r="2.6"/>'
              f'<circle cx="{gx+5}" cy="{gy-5}" r="2.6"/><path d="M{gx-4} {gy-2.4}V{gy+2.4}"/>'
              f'<path d="M{gx+5} {gy-2.4}c0 4-9 1.6-9 5"/></g>')
        elif kind == "in":
            A(f'<g filter="url(#tinyglow)"><rect x="{gx-7}" y="{gy-7}" width="14" height="14" rx="3.4" '
              f'fill="none" stroke="{c["a1"]}" stroke-width="1.5"/>'
              f'<text x="{gx}" y="{gy+3.6}" text-anchor="middle" font-family="{SANS}" font-size="8.5" '
              f'font-weight="700" fill="{c["a1"]}">in</text></g>')
        elif kind == "x":
            A(f'<g filter="url(#tinyglow)" stroke="{c["a3"]}" stroke-width="1.6" stroke-linecap="round">'
              f'<path d="M{gx-6} {gy-6}L{gx+6} {gy+6}"/><path d="M{gx+6} {gy-6}L{gx-6} {gy+6}"/></g>')
        else:
            A(f'<g filter="url(#tinyglow)" stroke="{c["a2"]}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">'
              f'<path d="M{gx-6} {gy+6}L{gx+6} {gy-6}"/><path d="M{gx-1} {gy-6}h7v7"/></g>')
        A(f'<text x="{sx+34:.1f}" y="{sy+22}" font-family="{MONO}" font-size="12.5" fill="{c["muted"]}">{label}</text>')
        A('</g>')
        sx += cw + 10
    A('</g>')

    # ============================================================ particles
    A('<g>')
    import random
    random.seed(7)
    for i in range(16):
        px = random.uniform(40, W - 40)
        py = random.uniform(60, H - 60)
        r = random.uniform(.9, 2.1)
        d = random.uniform(9, 20)
        A(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r:.1f}" fill="{c["part"]}" opacity="0">'
          f'<animate attributeName="cy" values="{py:.0f};{py-random.uniform(50,120):.0f}" dur="{d:.1f}s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="0;{c["partO"]};0" dur="{d:.1f}s" repeatCount="indefinite"/></circle>')
    A('</g>')

    A('</g>')
    A(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="26" fill="none" stroke="{c["borderS"]}" stroke-opacity=".05"/>')
    A("</svg>")
    return "\n".join(o)


for t in ("dark", "light"):
    with open(f"{t}.svg", "w", encoding="utf-8") as f:
        f.write(build(t))
    print(t, "ok")
