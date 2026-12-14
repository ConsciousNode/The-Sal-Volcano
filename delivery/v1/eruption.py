#!/usr/bin/env python3
"""
eruption.py — The Eruption: Self-Contained Offline HTML Spectacle Generator.

MIT License. Python 3.11 standard library only. Relative paths only. Zero network calls.
No external code lifted. No pre-made image, font, or audio binaries.

Generates eruption.html: a single offline-capable HTML file with procedural
Canvas volcano + seismograph + Web Audio eruption synth, the verbatim M1 claim,
the single integer Volcanic Index ("the Boom"), full arithmetic workings for all
four Jokers, every embedded receipt from RECEIPTS/, and the unvarnished Ash Audit.
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

from ash_audit import run_ash_audit
from magma import BASE_DIR, CLAIM_M1, load_receipts, run_magma

ERUPTION_HTML_FILE = BASE_DIR / "eruption.html"


def build_eruption_html(
    magma_data: dict[str, Any] | None = None,
    audit_data: dict[str, Any] | None = None,
) -> str:
    """Build the complete self-contained eruption.html string."""
    if magma_data is None:
        magma_data = run_magma()
    if audit_data is None:
        audit_data = run_ash_audit(magma_data)
    receipts = load_receipts()

    boom = int(magma_data["the_boom"])
    claim_escaped = html.escape(CLAIM_M1)

    # Safely embed JSON payload inside <script> (escape </ to prevent premature tag close)
    embedded_bundle = {
        "magma": magma_data,
        "audit": audit_data,
        "receipts": list(receipts.values()),
    }
    embedded_json = json.dumps(embedded_bundle, ensure_ascii=True).replace("</", "<\\/")

    # Pre-render static fallback rows for accessibility & zero-JS inspection
    sal_components_rows = []
    for c in magma_data["by_id"]["sal"]["components"]:
        rids = ", ".join(c["receipt_ids"])
        sal_components_rows.append(
            f"<tr>"
            f"<td><span class='badge'>{html.escape(c['code'])}</span> {html.escape(c['name'])}</td>"
            f"<td class='mono'>{html.escape(c['formula'])}</td>"
            f"<td class='num'><strong>+{int(c['points']):,}</strong></td>"
            f"<td class='mono'>{html.escape(rids)}</td>"
            f"</tr>"
        )
    sal_table_html = "\n".join(sal_components_rows)

    joker_rows = []
    max_boom = max(r["volcanic_index"] for r in magma_data["subjects_ranked"])
    for r in magma_data["subjects_ranked"]:
        pct = round(r["volcanic_index"] / max_boom * 100, 1)
        is_sal = r["id"] == "sal"
        bar_cls = "bar-fill bar-sal" if is_sal else "bar-fill"
        joker_rows.append(
            f"<div class='bar-row {'row-sal' if is_sal else ''}'>"
            f"<div class='bar-meta'><span>#{r['rank']} {html.escape(r['name'])}</span>"
            f"<span class='mono'>{r['volcanic_index']:,}</span></div>"
            f"<div class='bar-track'><div class='{bar_cls}' style='width:{pct}%'></div></div>"
            f"</div>"
        )
    joker_bars_html = "\n".join(joker_rows)

    audit_rows = []
    names = audit_data["subject_names"]
    for sc in audit_data["scenarios"]:
        s = sc["scores"]
        win_cls = "win-sal" if sc["winner"] == "sal" else "win-flip"
        audit_rows.append(
            f"<tr>"
            f"<td><strong>{html.escape(sc['id'])}</strong>: {html.escape(sc['name'])}</td>"
            f"<td class='num'>{s['sal']}</td>"
            f"<td class='num'>{s['murr']}</td>"
            f"<td class='num'>{s['q']}</td>"
            f"<td class='num'>{s['joe']}</td>"
            f"<td class='{win_cls}'>{html.escape(names[sc['winner']])}</td>"
            f"<td class='num'>#{sc['sal_rank']}</td>"
            f"</tr>"
        )
    audit_table_html = "\n".join(audit_rows)

    decomp = audit_data["decomposition"]
    sig = audit_data["s1_s8_significance"]
    mc = audit_data["monte_carlo"]

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>THE SAL VOLCANO — Case File SV-{boom}</title>
<style>
  :root {{
    --bg: #0c0a09;
    --bg-panel: #171311;
    --bg-card: #1f1916;
    --border: #3a2921;
    --text: #f5efe6;
    --muted: #b8a898;
    --lava: #ff4d1a;
    --magma: #ff9a1f;
    --grease: #f5c842;
    --ash: #8c857e;
    --danger: #ff3b3b;
    --ok: #4ade80;
    --mono: ui-monospace, "SFMono-Regular", Menlo, Consolas, "Liberation Mono", monospace;
    --sans: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    --serif: Georgia, "Times New Roman", serif;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: radial-gradient(circle at 50% 0%, #2b1208 0%, var(--bg) 58%);
    color: var(--text);
    font-family: var(--sans);
    line-height: 1.55;
  }}
  .wrap {{ max-width: 1120px; margin: 0 auto; padding: 24px 18px 64px; }}
  .case-stamp {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
    gap: 10px; padding: 10px 14px; border: 1px solid var(--border);
    background: rgba(23, 19, 17, 0.9); font-family: var(--mono); font-size: 12px;
    letter-spacing: 0.08em; text-transform: uppercase; color: var(--grease);
    border-radius: 6px; margin-bottom: 18px;
  }}
  .hero {{
    position: relative; border: 1px solid var(--border); border-radius: 12px;
    overflow: hidden; background: #120c09;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.7), 0 0 40px rgba(255, 77, 26, 0.15);
  }}
  #volcanoCanvas {{
    display: block; width: 100%; height: 340px; background: #0d0806;
  }}
  .hero-overlay {{
    padding: 26px 28px 28px;
    background: linear-gradient(180deg, rgba(18,12,9,0.2) 0%, rgba(18,12,9,0.96) 24%, #140f0d 100%);
    margin-top: -36px; position: relative;
  }}
  .kicker {{
    font-family: var(--mono); font-size: 12px; letter-spacing: 0.16em;
    color: var(--magma); text-transform: uppercase; margin-bottom: 6px;
  }}
  h1 {{
    margin: 0 0 12px; font-size: clamp(2.1rem, 5vw, 3.6rem);
    line-height: 1.02; letter-spacing: -0.02em; text-transform: uppercase;
    background: linear-gradient(90deg, #fff5e6 0%, var(--grease) 45%, var(--lava) 100%);
    -webkit-background-clip: text; background-clip: text; color: transparent;
  }}
  .claim-box {{
    border-left: 4px solid var(--lava); background: rgba(255, 77, 26, 0.09);
    padding: 14px 18px; border-radius: 0 8px 8px 0; margin: 14px 0 20px;
    font-family: var(--serif); font-size: clamp(1.1rem, 2.2vw, 1.45rem);
    font-style: italic; color: #fff8ee;
  }}
  .boom-grid {{
    display: grid; grid-template-columns: 1.1fr 1.3fr; gap: 18px; align-items: stretch;
  }}
  @media (max-width: 780px) {{ .boom-grid {{ grid-template-columns: 1fr; }} }}
  .boom-card {{
    background: linear-gradient(145deg, #24130c, #160e0b);
    border: 1px solid #592614; border-radius: 10px; padding: 20px;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .boom-label {{
    font-family: var(--mono); font-size: 12px; color: var(--muted);
    letter-spacing: 0.12em; text-transform: uppercase;
  }}
  .boom-number {{
    font-family: var(--mono); font-size: clamp(3.4rem, 7vw, 5.2rem);
    font-weight: 900; line-height: 1; color: var(--grease);
    text-shadow: 0 0 26px rgba(255, 77, 26, 0.55); margin: 8px 0;
  }}
  .boom-sub {{ font-size: 13px; color: var(--muted); }}
  .controls-bar {{
    display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px;
  }}
  button {{
    cursor: pointer; font-family: var(--mono); font-size: 13px; font-weight: 700;
    border-radius: 6px; padding: 10px 16px; border: 1px solid var(--lava);
    transition: transform 0.1s ease, background 0.15s ease;
  }}
  button:active {{ transform: scale(0.97); }}
  .btn-erupt {{
    background: linear-gradient(135deg, var(--lava), #c92a09); color: #fff;
    box-shadow: 0 0 18px rgba(255, 77, 26, 0.4);
  }}
  .btn-erupt:hover {{ background: linear-gradient(135deg, #ff6433, var(--lava)); }}
  .btn-ghost {{
    background: #1f1815; color: var(--text); border-color: var(--border);
  }}
  .btn-ghost:hover {{ border-color: var(--magma); color: var(--grease); }}
  .seismo-card {{
    background: #120e0c; border: 1px solid var(--border); border-radius: 10px;
    padding: 16px; display: flex; flex-direction: column; justify-content: space-between;
  }}
  #seismoCanvas {{ width: 100%; height: 110px; display: block; background: #0a0807; border-radius: 6px; border: 1px solid #2b201a; }}
  .noir-napkin {{
    margin-top: 18px; padding: 16px 20px; border: 1px dashed #6b5130;
    background: rgba(245, 200, 66, 0.05); border-radius: 8px;
    font-family: var(--serif); font-size: 15px; color: #e8dcc8;
  }}
  .tabs {{
    display: flex; flex-wrap: wrap; gap: 8px; margin: 28px 0 16px;
    border-bottom: 1px solid var(--border); padding-bottom: 12px;
  }}
  .tab-btn {{
    background: var(--bg-panel); color: var(--muted); border: 1px solid var(--border);
    padding: 9px 15px; border-radius: 6px; font-size: 13px;
  }}
  .tab-btn.active {{
    background: var(--lava); color: #fff; border-color: var(--lava);
  }}
  .panel {{
    display: none; background: var(--bg-panel); border: 1px solid var(--border);
    border-radius: 10px; padding: 22px;
  }}
  .panel.active {{ display: block; }}
  h2 {{
    margin: 0 0 10px; font-size: 1.35rem; color: var(--grease);
    letter-spacing: 0.02em;
  }}
  h3 {{ margin: 20px 0 8px; font-size: 1.05rem; color: var(--magma); }}
  p {{ margin: 0 0 12px; color: #e2d6c7; }}
  table {{
    width: 100%; border-collapse: collapse; margin: 12px 0 16px; font-size: 13.5px;
  }}
  th, td {{
    text-align: left; padding: 9px 10px; border-bottom: 1px solid #2e221b;
    vertical-align: top;
  }}
  th {{
    font-family: var(--mono); font-size: 11.5px; text-transform: uppercase;
    letter-spacing: 0.06em; color: var(--muted); background: #120e0c;
  }}
  td.num, th.num {{ text-align: right; font-family: var(--mono); }}
  .mono {{ font-family: var(--mono); font-size: 12.5px; }}
  .badge {{
    display: inline-block; padding: 2px 6px; border-radius: 4px;
    background: #331910; color: var(--magma); font-family: var(--mono);
    font-size: 11px; font-weight: 700; margin-right: 6px;
  }}
  .bar-row {{ margin-bottom: 12px; }}
  .bar-meta {{
    display: flex; justify-content: space-between; font-size: 14px;
    margin-bottom: 4px; font-weight: 600;
  }}
  .bar-track {{
    height: 16px; background: #261d18; border-radius: 8px; overflow: hidden;
  }}
  .bar-fill {{
    height: 100%; background: linear-gradient(90deg, #756b63, #a6998e);
    border-radius: 8px;
  }}
  .bar-sal {{
    background: linear-gradient(90deg, var(--lava), var(--grease));
  }}
  .audit-banner {{
    background: #1b1111; border: 1px solid #6e2222; border-left: 5px solid var(--danger);
    padding: 16px 18px; border-radius: 8px; margin-bottom: 18px;
  }}
  .audit-banner strong {{ color: #ff8080; }}
  .stat-strip {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 12px; margin: 16px 0;
  }}
  .stat-tile {{
    background: var(--bg-card); border: 1px solid var(--border);
    border-radius: 8px; padding: 14px;
  }}
  .stat-tile .k {{ font-family: var(--mono); font-size: 11px; color: var(--muted); text-transform: uppercase; }}
  .stat-tile .v {{ font-family: var(--mono); font-size: 1.55rem; font-weight: 800; color: var(--text); margin-top: 4px; }}
  .win-sal {{ color: var(--grease); font-weight: 700; }}
  .win-flip {{ color: #ff7b7b; font-weight: 700; }}
  .subject-pills {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }}
  .pill {{
    background: #241b16; color: var(--muted); border: 1px solid var(--border);
    padding: 6px 12px; border-radius: 20px; font-size: 12.5px;
  }}
  .pill.active {{ background: var(--magma); color: #120c09; border-color: var(--magma); }}
  .receipt-card {{
    background: #120e0c; border: 1px solid var(--border); border-radius: 8px;
    padding: 14px 16px; margin-bottom: 12px;
  }}
  .receipt-head {{
    display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px;
    font-family: var(--mono); font-size: 12px; color: var(--grease); margin-bottom: 8px;
  }}
  .receipt-body {{
    white-space: pre-wrap; font-family: var(--mono); font-size: 12px;
    color: #d7cab9; background: #0b0908; padding: 10px; border-radius: 6px;
    border: 1px solid #241b16; overflow-x: auto;
  }}
  footer {{
    margin-top: 32px; padding-top: 16px; border-top: 1px solid var(--border);
    font-family: var(--mono); font-size: 12px; color: var(--muted);
    display: flex; flex-wrap: wrap; justify-content: space-between; gap: 10px;
  }}
  @keyframes shake {{
    0%, 100% {{ transform: translate(0, 0); }}
    20% {{ transform: translate(-4px, 3px); }}
    40% {{ transform: translate(4px, -3px); }}
    60% {{ transform: translate(-3px, -2px); }}
    80% {{ transform: translate(3px, 2px); }}
  }}
  .shaking {{ animation: shake 0.35s ease-in-out 2; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="case-stamp">
    <span>CASE FILE // SV-{boom} // STATEN ISLAND SEISMIC DESK</span>
    <span>OFFLINE SELF-CONTAINED ARTIFACT &middot; ZERO EXTERNAL REQUESTS</span>
  </div>

  <section class="hero" id="heroBox">
    <canvas id="volcanoCanvas" width="1080" height="340" aria-label="Procedural volcano eruption canvas"></canvas>
    <div class="hero-overlay">
      <div class="kicker">THE MAGMA SPEAKS &middot; DETERMINISTIC ADVOCACY ENGINE v1</div>
      <h1>THE SAL VOLCANO</h1>
      <div class="claim-box">&ldquo;{claim_escaped}&rdquo;</div>

      <div class="boom-grid">
        <div class="boom-card">
          <div>
            <div class="boom-label">VOLCANIC INDEX (&ldquo;THE BOOM&rdquo;) &mdash; SAL VULCANO</div>
            <div class="boom-number" id="boomDisplay">{boom:,}</div>
            <div class="boom-sub">
              Single deterministic integer computed by <code>magma.py</code> from 9 cited public receipts.
              Beats #2 James Murray (1,030) by <strong>+157.8%</strong> under Magma advocacy weights.
            </div>
          </div>
          <div class="controls-bar">
            <button class="btn-erupt" id="eruptBtn" type="button">TRIGGER ERUPTION</button>
            <button class="btn-ghost" id="soundBtn" type="button">AUDIO: OFF (WEB AUDIO SYNTH)</button>
            <button class="btn-ghost" id="jumpAuditBtn" type="button">OPEN ASH AUDIT</button>
          </div>
        </div>

        <div class="seismo-card">
          <div class="boom-label">LIVE SEISMOGRAPH &mdash; STATEN ISLAND CALDERA</div>
          <canvas id="seismoCanvas" width="520" height="110" aria-label="Procedural seismograph"></canvas>
          <div class="boom-sub" id="seismoStatus">
            Status: PRESSURIZED. Click <strong>TRIGGER ERUPTION</strong> to test peak magnitude, or inspect the raw ledger and Ash Audit below.
          </div>
        </div>
      </div>

      <div class="noir-napkin">
        <strong>Exhibit A (Greasy Napkin on the Dashboard):</strong> She didn&rsquo;t give a name. She just left the grease stain and told us to open it up.
        The Eruption is loud by design, but every bolt is exposed: inspect the exact arithmetic, compare all four Jokers, read all 9 receipts, and face the Ash Audit below.
      </div>
    </div>
  </section>

  <nav class="tabs" role="tablist" aria-label="Inspection panels">
    <button class="tab-btn active" data-tab="magma" type="button">1. The Magma Ledger</button>
    <button class="tab-btn" data-tab="controls" type="button">2. All 4 Jokers (Controls)</button>
    <button class="tab-btn" data-tab="audit" type="button">3. The Ash Audit (Unimpressed)</button>
    <button class="tab-btn" data-tab="receipts" type="button">4. Receipt Vault (R01&ndash;R09)</button>
  </nav>

  <!-- TAB 1: MAGMA -->
  <section class="panel active" id="panel-magma">
    <h2>The Magma: Deterministic Fact &rarr; Volcanic Index</h2>
    <p>Select any of the four main <em>Impractical Jokers</em> below to inspect the exact component-by-component arithmetic produced by <code>magma.py</code>. Every component cites its source receipt ID and discloses its advocacy bias.</p>
    <div class="subject-pills" id="subjectPills"></div>
    <table>
      <thead>
        <tr>
          <th>Component</th>
          <th>Exact Calculation</th>
          <th class="num">Points</th>
          <th>Receipts</th>
        </tr>
      </thead>
      <tbody id="magmaTableBody">
        {sal_table_html}
      </tbody>
    </table>
    <p class="mono" id="magmaTotalLine">TOTAL VOLCANIC INDEX (Sal Vulcano): {boom:,}</p>
  </section>

  <!-- TAB 2: CONTROLS -->
  <section class="panel" id="panel-controls">
    <h2>Head-to-Head Control Subjects (M3)</h2>
    <p>The identical <code>magma.py</code> pipeline run on Sal Vulcano and all three control subjects (James Murray, Brian Quinn, and Joe Gatto) under the same weights.</p>
    <div id="jokerBars">{joker_bars_html}</div>
    <h3>Season-by-Season Punishment Ledger (R07, Seasons 1&ndash;10E17)</h3>
    <table>
      <thead>
        <tr>
          <th>Season</th>
          <th class="num">Episodes</th>
          <th class="num">Sal</th>
          <th class="num">Murr</th>
          <th class="num">Q</th>
          <th class="num">Joe</th>
        </tr>
      </thead>
      <tbody id="seasonTableBody"></tbody>
    </table>
  </section>

  <!-- TAB 3: ASH AUDIT -->
  <section class="panel" id="panel-audit">
    <h2>The Ash Audit: Measuring What Survives When the Smoke Clears</h2>
    <div class="audit-banner">
      <strong>AUDIT VERDICT: {html.escape(audit_data['verdict_headline'])}</strong><br>
      The Eruption is loud. The Ash Audit is unimpressed. Strip the surname pun and custom-fitted trivia weights, and Sal&rsquo;s 157.8% lead shrinks to a statistically insignificant +{sig['diff_pct_points']} percentage-point edge over James Murray (p = {sig['p_value']}) that <strong>reverses</strong> under an independent public fan tally (R08).
    </div>

    <div class="stat-strip">
      <div class="stat-tile">
        <div class="k">Advocacy Share of Sal&rsquo;s Boom</div>
        <div class="v">{decomp['advocacy_share_of_total_pct']}%</div>
      </div>
      <div class="stat-tile">
        <div class="k">Advocacy Share of Margin vs #2</div>
        <div class="v">{decomp['advocacy_share_of_margin_pct']}%</div>
      </div>
      <div class="stat-tile">
        <div class="k">S1&ndash;S8 Sal vs Murr p-value</div>
        <div class="v">{sig['p_value']}</div>
      </div>
      <div class="stat-tile">
        <div class="k">Sal #1 Win Rate (1,000 Neutral Draws)</div>
        <div class="v">{mc['win_rates_pct']['sal']}%</div>
      </div>
    </div>

    <h3>Sensitivity Analysis: 7 Alternative Codings (A0&ndash;A6)</h3>
    <table>
      <thead>
        <tr>
          <th>Scenario</th>
          <th class="num">Sal</th>
          <th class="num">Murr</th>
          <th class="num">Q</th>
          <th class="num">Joe</th>
          <th>Winner</th>
          <th class="num">Sal Rank</th>
        </tr>
      </thead>
      <tbody>
        {audit_table_html}
      </tbody>
    </table>

    <h3>Monte Carlo Neutral Weight Stress Test (1,000 Seeded Draws, Seed {mc['seed']})</h3>
    <p>Across 1,000 deterministic uniform random weight draws over 7 non-pun public dimensions (Wiki S1&ndash;S8 rate, Reddit S1&ndash;S8 count, tattoo/identity punishments, phobias, published books, FDNY years, symmetric food facts):</p>
    <div id="mcBars"></div>

    <h3>Public Source Discrepancy Caught</h3>
    <p class="mono">R07 (Fandom Wiki) prints S1&ndash;S10E17 totals of Q=61, Murr=76, Sal=85, Joe=47, but its own 10 season rows actually sum to Q=61, Murr=77, Sal=85, Joe=48. Both Magma and the Ash Audit use exact column sums.</p>
  </section>

  <!-- TAB 4: RECEIPTS -->
  <section class="panel" id="panel-receipts">
    <h2>Receipt Vault (R01&ndash;R09)</h2>
    <p>Every cited public source is embedded verbatim below with its canonical URL, retrieval date, and SHA-256 digest matching <code>RECEIPTS/</code>.</p>
    <div id="receiptList"></div>
  </section>

  <footer>
    <span>THE SAL VOLCANO &middot; MIT License &middot; Regenerated by <code>python run_all.py</code></span>
    <span>Python 3.11 stdlib only &middot; Zero external requests &middot; Full receipts embedded</span>
  </footer>
</div>

<script id="salVolcanoData" type="application/json">{embedded_json}</script>
<script>
(function() {{
  "use strict";
  const DATA = JSON.parse(document.getElementById("salVolcanoData").textContent);
  const magma = DATA.magma;
  const audit = DATA.audit;
  const receipts = DATA.receipts;

  // --- Tabs ---
  const tabBtns = document.querySelectorAll(".tab-btn");
  const panels = document.querySelectorAll(".panel");
  function activateTab(name) {{
    tabBtns.forEach(b => b.classList.toggle("active", b.dataset.tab === name));
    panels.forEach(p => p.classList.toggle("active", p.id === "panel-" + name));
  }}
  tabBtns.forEach(btn => btn.addEventListener("click", () => activateTab(btn.dataset.tab)));
  document.getElementById("jumpAuditBtn").addEventListener("click", () => {{
    activateTab("audit");
    document.getElementById("panel-audit").scrollIntoView({{ behavior: "smooth" }});
  }});

  // --- Subject switcher in Magma tab ---
  const pillsBox = document.getElementById("subjectPills");
  const tbody = document.getElementById("magmaTableBody");
  const totalLine = document.getElementById("magmaTotalLine");
  function renderSubject(sid) {{
    const s = magma.by_id[sid];
    document.querySelectorAll(".pill").forEach(p => p.classList.toggle("active", p.dataset.sid === sid));
    tbody.innerHTML = "";
    s.components.forEach(c => {{
      const tr = document.createElement("tr");
      tr.innerHTML =
        `<td><span class="badge">${{c.code}}</span> ${{c.name}}<div style="font-size:11.5px;color:#b8a898;margin-top:3px;">Bias tag: ${{c.advocacy_flag}}</div></td>` +
        `<td class="mono">${{c.formula}}</td>` +
        `<td class="num"><strong>+${{c.points.toLocaleString()}}</strong></td>` +
        `<td class="mono">${{c.receipt_ids.join(", ")}}</td>`;
      tbody.appendChild(tr);
    }});
    totalLine.textContent = `TOTAL VOLCANIC INDEX (${{s.name}}): ${{s.volcanic_index.toLocaleString()}} (Rank #${{s.rank}})`;
  }}
  magma.subjects_ranked.forEach(s => {{
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "pill" + (s.id === "sal" ? " active" : "");
    btn.dataset.sid = s.id;
    btn.textContent = `#${{s.rank}} ${{s.name}} (${{s.volcanic_index.toLocaleString()}})`;
    btn.addEventListener("click", () => renderSubject(s.id));
    pillsBox.appendChild(btn);
  }});
  renderSubject("sal");

  // --- Season table ---
  const seasonBody = document.getElementById("seasonTableBody");
  const seasonRows = [
    [1,16,5,5,4,5],[2,28,10,8,7,6],[3,31,10,9,7,6],[4,26,8,9,5,6],
    [5,26,10,8,7,7],[6,26,9,9,8,4],[7,26,9,7,7,5],[8,26,7,9,6,5],
    [9,26,9,9,5,4],[10,17,8,4,5,0]
  ];
  seasonRows.forEach(r => {{
    const tr = document.createElement("tr");
    tr.innerHTML = `<td>Season ${{r[0]}}</td><td class="num">${{r[1]}}</td><td class="num">${{r[2]}}</td><td class="num">${{r[3]}}</td><td class="num">${{r[4]}}</td><td class="num">${{r[5]}}</td>`;
    seasonBody.appendChild(tr);
  }});
  const tot = magma.season_totals_s1_s10e17;
  const trTot = document.createElement("tr");
  trTot.innerHTML = `<td><strong>Exact Column Sum</strong></td><td class="num"><strong>248</strong></td><td class="num"><strong>${{tot.sal}}</strong></td><td class="num"><strong>${{tot.murr}}</strong></td><td class="num"><strong>${{tot.q}}</strong></td><td class="num"><strong>${{tot.joe}}</strong></td>`;
  seasonBody.appendChild(trTot);

  // --- Monte Carlo bars ---
  const mcBox = document.getElementById("mcBars");
  ["sal", "murr", "q", "joe"].forEach(sid => {{
    const pct = audit.monte_carlo.win_rates_pct[sid];
    const cnt = audit.monte_carlo.win_counts[sid];
    const row = document.createElement("div");
    row.className = "bar-row";
    row.innerHTML =
      `<div class="bar-meta"><span>${{audit.subject_names[sid]}}</span><span class="mono">${{cnt}} / ${{audit.monte_carlo.draws}} (${{pct}}%)</span></div>` +
      `<div class="bar-track"><div class="bar-fill ${{sid === 'sal' ? 'bar-sal' : ''}}" style="width:${{pct}}%"></div></div>`;
    mcBox.appendChild(row);
  }});

  // --- Receipt vault ---
  const recBox = document.getElementById("receiptList");
  receipts.forEach(r => {{
    const card = document.createElement("div");
    card.className = "receipt-card";
    const head = document.createElement("div");
    head.className = "receipt-head";
    head.textContent = `${{r.receipt_id}} | ${{r.source_title}} | SHA-256: ${{r.sha256.slice(0, 16)}}...`;
    const body = document.createElement("pre");
    body.className = "receipt-body";
    body.textContent = r.content;
    card.appendChild(head);
    card.appendChild(body);
    recBox.appendChild(card);
  }});

  // --- Procedural Web Audio Eruption Synth (zero binary assets) ---
  let audioEnabled = false;
  let audioCtx = null;
  const soundBtn = document.getElementById("soundBtn");
  soundBtn.addEventListener("click", () => {{
    audioEnabled = !audioEnabled;
    soundBtn.textContent = audioEnabled ? "AUDIO: ON (WEB AUDIO SYNTH)" : "AUDIO: OFF (WEB AUDIO SYNTH)";
  }});
  function playRumble() {{
    if (!audioEnabled) return;
    try {{
      if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      const dur = 1.4;
      const now = audioCtx.currentTime;
      const bufSize = Math.floor(audioCtx.sampleRate * dur);
      const buf = audioCtx.createBuffer(1, bufSize, audioCtx.sampleRate);
      const out = buf.getChannelData(0);
      for (let i = 0; i < bufSize; i++) out[i] = (Math.random() * 2 - 1) * Math.exp(-i / (bufSize * 0.45));
      const src = audioCtx.createBufferSource();
      src.buffer = buf;
      const filter = audioCtx.createBiquadFilter();
      filter.type = "lowpass";
      filter.frequency.setValueAtTime(160, now);
      filter.frequency.exponentialRampToValueAtTime(45, now + dur);
      const gain = audioCtx.createGain();
      gain.gain.setValueAtTime(0.35, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + dur);
      src.connect(filter);
      filter.connect(gain);
      gain.connect(audioCtx.destination);
      src.start();
    }} catch (e) {{}}
  }}

  // --- Procedural Volcano & Seismograph Canvas ---
  const vCanvas = document.getElementById("volcanoCanvas");
  const vCtx = vCanvas.getContext("2d");
  const sCanvas = document.getElementById("seismoCanvas");
  const sCtx = sCanvas.getContext("2d");

  let eruptionEnergy = 0.25;
  const particles = [];
  const seismoHistory = new Array(130).fill(0);

  function spawnParticle(burst) {{
    const cx = vCanvas.width * 0.5;
    const cy = vCanvas.height * 0.34;
    const spread = burst ? 7.5 : 2.6;
    const isPizza = burst && Math.random() < 0.22;
    particles.push({{
      x: cx + (Math.random() - 0.5) * 34,
      y: cy + (Math.random() - 0.5) * 8,
      vx: (Math.random() - 0.5) * spread,
      vy: -(Math.random() * (burst ? 7.5 : 3.2) + 1.5),
      size: isPizza ? 9 : (Math.random() * 4.5 + 2),
      life: 1.0,
      decay: Math.random() * 0.015 + 0.008,
      isPizza: isPizza,
      rot: Math.random() * Math.PI * 2,
      color: Math.random() < 0.5 ? "#ff4d1a" : "#f5c842"
    }});
  }}

  function drawVolcano() {{
    const w = vCanvas.width, h = vCanvas.height;
    const grad = vCtx.createLinearGradient(0, 0, 0, h);
    grad.addColorStop(0, "#120705");
    grad.addColorStop(0.6, "#260f08");
    grad.addColorStop(1, "#0d0806");
    vCtx.fillStyle = grad;
    vCtx.fillRect(0, 0, w, h);

    // Glow behind crater
    const glowR = 130 + eruptionEnergy * 160;
    const rg = vCtx.createRadialGradient(w * 0.5, h * 0.34, 12, w * 0.5, h * 0.34, glowR);
    rg.addColorStop(0, `rgba(255, 140, 30, ${{0.35 + eruptionEnergy * 0.45}})`);
    rg.addColorStop(0.5, `rgba(255, 60, 15, ${{0.18 + eruptionEnergy * 0.25}})`);
    rg.addColorStop(1, "rgba(0,0,0,0)");
    vCtx.fillStyle = rg;
    vCtx.fillRect(0, 0, w, h);

    // Mountain silhouette
    vCtx.beginPath();
    vCtx.moveTo(w * 0.14, h);
    vCtx.lineTo(w * 0.43, h * 0.34);
    vCtx.lineTo(w * 0.50, h * 0.37);
    vCtx.lineTo(w * 0.57, h * 0.34);
    vCtx.lineTo(w * 0.86, h);
    vCtx.closePath();
    vCtx.fillStyle = "#1b1310";
    vCtx.fill();

    // Glowing magma veins
    vCtx.strokeStyle = `rgba(255, 92, 26, ${{0.45 + eruptionEnergy * 0.5}})`;
    vCtx.lineWidth = 2.5;
    vCtx.beginPath();
    vCtx.moveTo(w * 0.50, h * 0.37);
    vCtx.lineTo(w * 0.48, h * 0.55);
    vCtx.lineTo(w * 0.42, h * 0.72);
    vCtx.moveTo(w * 0.50, h * 0.37);
    vCtx.lineTo(w * 0.54, h * 0.60);
    vCtx.lineTo(w * 0.61, h * 0.80);
    vCtx.stroke();

    // Spawn ambient embers
    if (Math.random() < 0.45 + eruptionEnergy * 0.55) spawnParticle(eruptionEnergy > 0.5);

    for (let i = particles.length - 1; i >= 0; i--) {{
      const p = particles[i];
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.11;
      p.life -= p.decay;
      p.rot += 0.08;
      if (p.life <= 0) {{ particles.splice(i, 1); continue; }}
      vCtx.save();
      vCtx.globalAlpha = Math.max(0, p.life);
      vCtx.translate(p.x, p.y);
      if (p.isPizza) {{
        vCtx.rotate(p.rot);
        vCtx.beginPath();
        vCtx.moveTo(0, -p.size);
        vCtx.lineTo(p.size * 0.8, p.size);
        vCtx.lineTo(-p.size * 0.8, p.size);
        vCtx.closePath();
        vCtx.fillStyle = "#f5c842";
        vCtx.fill();
        vCtx.fillStyle = "#d92b11";
        vCtx.beginPath();
        vCtx.arc(0, 1, 2.2, 0, Math.PI * 2);
        vCtx.fill();
      }} else {{
        vCtx.fillStyle = p.color;
        vCtx.beginPath();
        vCtx.arc(0, 0, p.size, 0, Math.PI * 2);
        vCtx.fill();
      }}
      vCtx.restore();
    }}
    eruptionEnergy = Math.max(0.22, eruptionEnergy * 0.985);
  }}

  function drawSeismo() {{
    const w = sCanvas.width, h = sCanvas.height;
    const amp = 4 + eruptionEnergy * 38;
    seismoHistory.shift();
    seismoHistory.push((Math.random() - 0.5) * 2 * amp);

    sCtx.fillStyle = "#0a0807";
    sCtx.fillRect(0, 0, w, h);
    sCtx.strokeStyle = "#261b15";
    sCtx.lineWidth = 1;
    sCtx.beginPath();
    sCtx.moveTo(0, h / 2);
    sCtx.lineTo(w, h / 2);
    sCtx.stroke();

    sCtx.strokeStyle = eruptionEnergy > 0.5 ? "#ff4d1a" : "#f5c842";
    sCtx.lineWidth = 2;
    sCtx.beginPath();
    for (let i = 0; i < seismoHistory.length; i++) {{
      const x = (i / (seismoHistory.length - 1)) * w;
      const y = h / 2 + seismoHistory[i];
      if (i === 0) sCtx.moveTo(x, y);
      else sCtx.lineTo(x, y);
    }}
    sCtx.stroke();
  }}

  function tick() {{
    drawVolcano();
    drawSeismo();
    requestAnimationFrame(tick);
  }}
  requestAnimationFrame(tick);

  document.getElementById("eruptBtn").addEventListener("click", () => {{
    eruptionEnergy = 1.0;
    for (let i = 0; i < 65; i++) spawnParticle(true);
    playRumble();
    const hero = document.getElementById("heroBox");
    hero.classList.remove("shaking");
    void hero.offsetWidth;
    hero.classList.add("shaking");
    document.getElementById("seismoStatus").innerHTML =
      "Status: <strong>ERUPTING (BOOM = {boom:,})</strong> &mdash; Pyroclastic pizza grease detected. Check Tab 3 (Ash Audit) to see if any of it is real.";
  }});
}})();
</script>
</body>
</html>
"""
    ERUPTION_HTML_FILE.write_text(html_doc, encoding="utf-8")
    return html_doc


if __name__ == "__main__":
    build_eruption_html()
    print(f"ERUPTION COMPLETE: wrote {ERUPTION_HTML_FILE.name}")
