#!/usr/bin/env python3
"""
eruption.py — Phase 2 Eruption: Audited Magma + Ash Audit Core wrapped in the
Sculpted 3D Sal Vulcano + Dual-Formant Cat Audio Experience.

MIT License. Python 3.11 standard library only. Relative paths only. Zero network calls.
No pre-made image, font, or audio binaries.

LIFT ATTRIBUTION (also recorded in LIFTS.md):
- 3D sculpted Sal Vulcano bust renderer, 2D finite-difference thermal PDE,
  Mogi uplift, seismograph/phase-portrait scope, balanced ternary readout,
  8 phobia/punishment triggers, 60s Episode Survival mode, dual-formant stereo
  Web Audio cat/foley synthesizer, and T1/T5 live engine checks adapted from:
  `THE SAL VULCANO v5 · Sculpted 3D Vulcano, Formant Cat Audio & Epistemic Audit.html`
  (SHA-256: be6ded195c2208ff66bcb21a4dbadeb3c500d69b354a2b30f594980868b188b0).
- Audited Magma Volcanic Index (2,655), M1 claim, 4-Joker controls, 9 receipts,
  and Ash Audit conclusions remain 100% untouched from delivery/v1.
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
    """Build the complete Phase 2 self-contained offline eruption.html."""
    if magma_data is None:
        magma_data = run_magma()
    if audit_data is None:
        audit_data = run_ash_audit(magma_data)
    receipts = load_receipts()

    boom = int(magma_data["the_boom"])
    claim_escaped = html.escape(CLAIM_M1)
    decomp = audit_data["decomposition"]
    sig = audit_data["s1_s8_significance"]
    mc = audit_data["monte_carlo"]
    names = audit_data["subject_names"]
    reversals_count = len(audit_data["reversals_where_sal_loses_rank_1"])

    embedded_bundle = {
        "magma": magma_data,
        "audit": audit_data,
        "receipts": list(receipts.values()),
    }
    embedded_json = json.dumps(embedded_bundle, ensure_ascii=True).replace("</", "<\\/")

    # Static fallback rows for zero-JS / test inspection
    joker_bars = []
    max_boom = max(r["volcanic_index"] for r in magma_data["subjects_ranked"])
    for r in magma_data["subjects_ranked"]:
        pct = round(r["volcanic_index"] / max_boom * 100, 1)
        is_sal = r["id"] == "sal"
        joker_bars.append(
            f"<div class='jbar-row'>"
            f"<div class='jbar-meta'><span>#{r['rank']} {html.escape(r['name'])}</span>"
            f"<span class='mono'>{r['volcanic_index']:,}</span></div>"
            f"<div class='bar-track'><div class='bar-fill' style='width:{pct}%;background:{'linear-gradient(90deg,#ff5a1f,#f0b44c)' if is_sal else '#6b6280'};'></div></div>"
            f"</div>"
        )
    joker_bars_html = "\n".join(joker_bars)

    audit_rows = []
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

    html_doc = HTML_TEMPLATE
    replacements = {
        "__BOOM_FMT__": f"{boom:,}",
        "__BOOM_RAW__": str(boom),
        "__CLAIM_M1__": claim_escaped,
        "__VERDICT_HEADLINE__": html.escape(audit_data["verdict_headline"]),
        "__ADV_TOTAL_PCT__": str(decomp["advocacy_share_of_total_pct"]),
        "__ADV_MARGIN_PCT__": str(decomp["advocacy_share_of_margin_pct"]),
        "__SIG_P__": str(sig["p_value"]),
        "__SIG_Z__": str(sig["z_stat"]),
        "__SIG_DIFF__": str(sig["diff_pct_points"]),
        "__MC_SAL_PCT__": str(mc["win_rates_pct"]["sal"]),
        "__MC_SEED__": str(mc["seed"]),
        "__REVERSALS_COUNT__": str(reversals_count),
        "__JOKER_BARS_HTML__": joker_bars_html,
        "__AUDIT_TABLE_HTML__": audit_table_html,
        "__EMBEDDED_JSON__": embedded_json,
    }
    for k, v in replacements.items():
        html_doc = html_doc.replace(k, v)

    ERUPTION_HTML_FILE.write_text(html_doc, encoding="utf-8")
    return html_doc


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>THE SAL VOLCANO · Phase 2 (Audited Magma __BOOM_FMT__ × 3D Vulcano &amp; Ash Audit)</title>
<style>
  :root {
    --bg: #14121a;
    --panel: #1a1722;
    --panel-2: #211d2a;
    --border: #3a3346;
    --text: #e8e2d0;
    --muted: #988fa8;
    --gold: #f0b44c;
    --lava: #ff5a1f;
    --lava-hi: #ff9e2c;
    --cyan: #6fd3c9;
    --green: #4ade80;
    --danger: #f43f5e;
    --purple: #b794f4;
    --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    --font-serif: Georgia, "Times New Roman", serif;
    --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { height: 100%; background: var(--bg); color: var(--text); font-family: var(--font-sans); overflow-x: hidden; }
  body { display: flex; flex-direction: column; min-height: 100vh; }

  header {
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    padding: 8px 14px; background: linear-gradient(180deg, #1d1927 0%, #14121a 100%);
    border-bottom: 1px solid var(--border); flex-wrap: wrap; z-index: 20;
  }
  .brand { display: flex; align-items: center; gap: 10px; }
  .brand-badge {
    width: 34px; height: 34px; border-radius: 8px;
    background: radial-gradient(circle at 50% 35%, var(--gold), var(--lava) 65%, #6e1806 100%);
    display: grid; place-items: center; font-size: 18px;
    box-shadow: 0 0 14px rgba(240, 180, 76, 0.35); flex-shrink: 0;
  }
  .brand h1 { font-family: var(--font-serif); font-size: 16px; font-weight: 700; letter-spacing: 0.04em; color: var(--gold); line-height: 1.1; }
  .brand .sub { font-size: 10px; color: var(--muted); font-family: var(--font-mono); }
  .header-controls { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
  .mode-group { display: inline-flex; background: #100e16; border: 1px solid var(--border); border-radius: 8px; padding: 2px; }
  .mode-btn { background: transparent; border: none; color: var(--muted); font-size: 11px; font-weight: 600; padding: 5px 9px; border-radius: 6px; cursor: pointer; }
  .mode-btn.active { background: var(--gold); color: #14121a; font-weight: 800; }
  .icon-btn {
    background: var(--panel-2); border: 1px solid var(--border); color: var(--text);
    font-size: 11px; font-weight: 600; padding: 6px 9px; border-radius: 8px; cursor: pointer;
    display: inline-flex; align-items: center; gap: 5px;
  }
  .icon-btn:hover { background: #2c2638; border-color: var(--cyan); }
  .icon-btn.active-toggle { border-color: var(--cyan); color: var(--cyan); background: rgba(111, 211, 201, 0.1); }
  .icon-btn.audit-cta { border-color: rgba(244, 63, 94, 0.8); color: #fda4af; background: rgba(244, 63, 94, 0.14); font-weight: 800; }
  .icon-btn.audit-cta:hover { background: rgba(244, 63, 94, 0.25); }

  .workspace { display: grid; grid-template-columns: 1fr 420px; flex: 1; min-height: 0; }
  @media (max-width: 1020px) {
    .workspace { grid-template-columns: 1fr; grid-template-rows: minmax(430px, 56vh) auto; }
  }

  .viewport-wrap {
    position: relative; background: radial-gradient(circle at 50% 45%, #201b2d 0%, #0e0c14 85%);
    overflow: hidden; min-height: 420px; user-select: none; touch-action: none;
  }
  #volcanoCanvas { display: block; width: 100%; height: 100%; cursor: grab; }
  #volcanoCanvas:active { cursor: grabbing; }

  .hud-top-left {
    position: absolute; top: 10px; left: 10px; display: flex; flex-direction: column;
    gap: 6px; max-width: min(460px, calc(100% - 20px)); z-index: 12; pointer-events: none;
  }
  .hud-card {
    background: rgba(20, 18, 26, 0.88); backdrop-filter: blur(6px);
    border: 1px solid rgba(90, 79, 110, 0.65); border-radius: 10px; padding: 8px 11px;
    font-family: var(--font-mono); font-size: 10.5px; pointer-events: auto;
  }
  .claim-strip {
    font-family: var(--font-serif); font-style: italic; font-size: 11.5px; color: #fff6e5;
    border-left: 3px solid var(--lava); padding-left: 8px; margin-bottom: 6px; line-height: 1.3;
  }
  .vei-row { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
  .boom-pill {
    font-size: 12px; font-weight: 900; padding: 2px 8px; border-radius: 6px;
    background: linear-gradient(135deg, rgba(255,90,31,0.28), rgba(240,180,76,0.22));
    color: var(--gold); border: 1px solid var(--gold);
  }
  .vei-pill { font-size: 11px; font-weight: 800; padding: 2px 7px; border-radius: 6px; background: #231e2f; color: var(--green); border: 1px solid currentColor; }
  .audit-hud-pill {
    font-size: 10px; font-weight: 800; padding: 2px 7px; border-radius: 5px;
    background: rgba(244, 63, 94, 0.2); color: #fda4af; border: 1px solid rgba(244, 63, 94, 0.65);
    cursor: pointer;
  }
  .audit-hud-pill:hover { background: rgba(244, 63, 94, 0.34); }
  .substrate-pill {
    font-size: 9.5px; font-weight: 700; padding: 2px 6px; border-radius: 5px;
    background: rgba(111, 211, 201, 0.14); color: var(--cyan); border: 1px solid rgba(111, 211, 201, 0.45);
  }
  .substrate-pill.null-seat { background: rgba(183, 148, 244, 0.16); color: var(--purple); border-color: rgba(183, 148, 244, 0.5); }
  .status-label { font-weight: 700; font-size: 11px; letter-spacing: 0.03em; }
  .coords-line { color: var(--muted); font-size: 9.5px; margin-top: 4px; }
  .physics-strip { display: flex; gap: 9px; margin-top: 4px; font-size: 9.5px; color: var(--text); flex-wrap: wrap; }
  .physics-strip span strong { color: var(--gold); }
  .trit-strip { margin-top: 4px; font-size: 9.5px; color: var(--muted); display: flex; align-items: center; gap: 6px; }
  .trit-word { font-weight: 800; letter-spacing: 0.15em; font-size: 11.5px; }
  .t-neg { color: #6fb8ff; } .t-zero { color: #e8e2d0; } .t-pos { color: #ff9e5a; }

  .hud-top-right { position: absolute; top: 10px; right: 10px; display: flex; flex-direction: column; gap: 6px; align-items: flex-end; z-index: 12; }
  .cam-bar {
    display: flex; gap: 4px; background: rgba(20, 18, 26, 0.88);
    border: 1px solid rgba(90, 79, 110, 0.65); border-radius: 8px; padding: 4px; flex-wrap: wrap; justify-content: flex-end;
  }
  .cam-btn { background: transparent; border: 1px solid transparent; color: var(--muted); font-size: 11px; font-weight: 600; padding: 4px 7px; border-radius: 5px; cursor: pointer; }
  .cam-btn:hover { color: var(--text); background: rgba(255,255,255,0.06); }
  .cam-btn.active { color: var(--gold); border-color: rgba(240, 180, 76, 0.55); background: rgba(240, 180, 76, 0.12); }

  .hud-bottom-left { position: absolute; bottom: 10px; left: 10px; display: flex; align-items: flex-end; gap: 8px; z-index: 12; }
  .seismo-box { background: rgba(20, 18, 26, 0.9); border: 1px solid rgba(90, 79, 110, 0.65); border-radius: 10px; padding: 6px 8px; width: 245px; }
  .seismo-hdr { display: flex; justify-content: space-between; align-items: center; font-family: var(--font-mono); font-size: 10px; color: var(--muted); margin-bottom: 4px; gap: 6px; }
  .seismo-hdr strong { color: var(--cyan); }
  .scope-toggle { background: #252033; border: 1px solid var(--border); color: var(--gold); font-family: var(--font-mono); font-size: 9px; padding: 1px 5px; border-radius: 4px; cursor: pointer; }
  #seismoCanvas { width: 100%; height: 52px; display: block; background: #0d0b12; border-radius: 5px; }

  .hud-hint {
    position: absolute; bottom: 10px; right: 10px; background: rgba(20, 18, 26, 0.78);
    border: 1px solid rgba(90, 79, 110, 0.5); border-radius: 8px; padding: 5px 9px;
    font-size: 10.5px; color: var(--muted); pointer-events: none; z-index: 10;
  }

  .survival-bar {
    position: absolute; top: 10px; left: 50%; transform: translateX(-50%);
    background: rgba(28, 14, 20, 0.94); border: 1px solid var(--lava); border-radius: 10px;
    padding: 7px 14px; display: none; align-items: center; gap: 12px;
    box-shadow: 0 0 22px rgba(255, 90, 31, 0.35); z-index: 15; font-family: var(--font-mono);
  }
  .survival-bar.visible { display: flex; }
  .survival-timer { font-size: 19px; font-weight: 800; color: var(--gold); }
  .survival-wave { font-size: 10.5px; color: #ffd6c4; max-width: 210px; }

  .alert-banner {
    position: absolute; inset: 0; background: rgba(12, 9, 16, 0.78); backdrop-filter: blur(4px);
    display: none; align-items: center; justify-content: center; z-index: 30; padding: 20px;
  }
  .alert-banner.visible { display: flex; }
  .alert-card {
    background: linear-gradient(180deg, #221726 0%, #16131f 100%); border: 2px solid var(--danger);
    border-radius: 14px; padding: 22px 24px; max-width: 420px; width: 100%; text-align: center;
    box-shadow: 0 18px 50px rgba(0, 0, 0, 0.75);
  }
  .alert-card.victory { border-color: var(--green); }
  .alert-card h2 { font-family: var(--font-serif); font-size: 22px; font-weight: 900; margin-bottom: 8px; color: var(--gold); }
  .alert-card.victory h2 { color: var(--green); }
  .alert-card p { font-size: 13px; color: var(--text); line-height: 1.5; margin-bottom: 16px; }
  .alert-stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-bottom: 16px; font-family: var(--font-mono); }
  .alert-stat { background: rgba(255,255,255,0.04); border: 1px solid var(--border); border-radius: 8px; padding: 8px 6px; }
  .alert-stat .v { font-size: 15px; font-weight: 800; color: var(--text); }
  .alert-stat .k { font-size: 10px; color: var(--muted); margin-top: 2px; }
  .primary-btn { background: linear-gradient(135deg, var(--lava) 0%, #c83200 100%); color: #fff; border: none; border-radius: 8px; padding: 10px 18px; font-size: 13px; font-weight: 700; cursor: pointer; }

  .toast {
    position: absolute; bottom: 76px; left: 50%; transform: translateX(-50%) translateY(10px);
    background: rgba(26, 23, 34, 0.96); border: 1px solid var(--gold); color: var(--text);
    padding: 7px 14px; border-radius: 999px; font-size: 12px; font-weight: 600;
    opacity: 0; pointer-events: none; transition: opacity 0.2s, transform 0.2s; z-index: 25;
    white-space: nowrap; max-width: 90%; overflow: hidden; text-overflow: ellipsis;
  }
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }

  aside {
    background: var(--panel); border-left: 1px solid var(--border);
    display: flex; flex-direction: column; overflow-y: auto; max-height: calc(100vh - 54px);
  }
  @media (max-width: 1020px) { aside { border-left: none; border-top: 1px solid var(--border); max-height: none; } }
  .sidebar-tabs {
    display: grid; grid-template-columns: repeat(4, 1fr); border-bottom: 1px solid var(--border);
    background: #14121a; position: sticky; top: 0; z-index: 10;
  }
  .tab-btn {
    background: transparent; border: none; border-bottom: 2px solid transparent;
    color: var(--muted); padding: 10px 4px; font-size: 10.5px; font-weight: 700; cursor: pointer;
  }
  .tab-btn.active { color: var(--text); border-bottom-color: var(--lava); background: rgba(255, 90, 31, 0.08); }
  .tab-btn[data-tab="audit"].active { border-bottom-color: var(--danger); color: #fda4af; background: rgba(244, 63, 94, 0.12); }
  .tab-pane { display: none; padding: 12px 13px 20px; flex-direction: column; gap: 11px; }
  .tab-pane.active { display: flex; }

  .section-title {
    font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--muted); display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;
  }
  .substrate-box { background: #14121a; border: 1px solid var(--border); border-radius: 9px; padding: 8px 10px; }
  .substrate-row { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin-top: 5px; }
  .sub-btn { background: var(--panel-2); border: 1px solid var(--border); color: var(--muted); font-size: 11px; font-weight: 700; padding: 6px 8px; border-radius: 7px; cursor: pointer; }
  .sub-btn.active { border-color: var(--cyan); color: var(--cyan); background: rgba(111, 211, 201, 0.12); }
  .sub-btn.null-active { border-color: var(--purple); color: var(--purple); background: rgba(183, 148, 244, 0.14); }

  .metrics-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .metric-card { background: var(--panel-2); border: 1px solid var(--border); border-radius: 9px; padding: 8px 10px; }
  .metric-label { font-size: 9.5px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em; }
  .metric-val { font-family: var(--font-mono); font-size: 15px; font-weight: 800; margin: 2px 0 5px; }
  .bar-track { height: 6px; background: #100e16; border-radius: 99px; overflow: hidden; }
  .bar-fill { height: 100%; width: 20%; border-radius: 99px; transition: width 0.12s linear, background 0.2s; }

  .trigger-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }
  .trigger-btn {
    position: relative; background: var(--panel-2); border: 1px solid var(--border); border-radius: 9px;
    padding: 8px 9px; text-align: left; color: var(--text); cursor: pointer; overflow: hidden;
  }
  .trigger-btn:hover:not(:disabled) { border-color: var(--gold); background: #292336; }
  .trigger-btn.cool:hover:not(:disabled) { border-color: var(--cyan); }
  .trigger-btn .t-top { display: flex; align-items: center; gap: 5px; font-size: 11.5px; font-weight: 700; }
  .trigger-btn .t-sub { font-size: 9.5px; color: var(--muted); margin-top: 2px; font-family: var(--font-mono); }
  .trigger-btn .cd-overlay {
    position: absolute; inset: 0; background: rgba(14, 12, 20, 0.76); display: none;
    align-items: center; justify-content: center; font-family: var(--font-mono); font-size: 12px; font-weight: 800; color: var(--cyan);
  }
  .trigger-btn.on-cd .cd-overlay { display: flex; }

  .action-row { display: grid; grid-template-columns: 1fr auto; gap: 8px; }
  .erupt-btn {
    background: linear-gradient(135deg, #ff5a1f 0%, #c81e1e 100%); border: 1px solid var(--gold);
    color: #fff; font-weight: 800; font-size: 13px; letter-spacing: 0.04em; padding: 10px 12px;
    border-radius: 9px; cursor: pointer; box-shadow: 0 0 18px rgba(255, 90, 31, 0.35);
  }
  .slider-list { display: flex; flex-direction: column; gap: 8px; }
  .slider-item label { display: flex; justify-content: space-between; font-size: 11px; margin-bottom: 3px; }
  .slider-item label span { font-family: var(--font-mono); color: var(--gold); font-weight: 700; }
  input[type="range"] { width: 100%; accent-color: var(--gold); cursor: pointer; }

  .forge-card {
    background: linear-gradient(180deg, #251d2e 0%, #171420 100%);
    border: 1px solid rgba(240, 180, 76, 0.55); border-radius: 10px; padding: 10px 12px;
  }
  .forge-title { font-family: var(--font-mono); font-size: 10px; letter-spacing: 0.08em; color: var(--gold); text-transform: uppercase; margin-bottom: 4px; }
  .forge-claim { font-family: var(--font-serif); font-size: 12px; font-style: italic; color: var(--text); line-height: 1.45; margin-bottom: 8px; }
  .forge-number-row {
    display: flex; align-items: baseline; justify-content: space-between;
    background: rgba(0, 0, 0, 0.35); border: 1px solid rgba(240, 180, 76, 0.3); border-radius: 7px; padding: 6px 10px; font-family: var(--font-mono);
  }
  .forge-number { font-size: 22px; font-weight: 900; color: var(--gold); }

  .jbar-row { margin-bottom: 8px; }
  .jbar-meta { display: flex; justify-content: space-between; font-size: 11.5px; margin-bottom: 3px; font-weight: 600; }
  .mono { font-family: var(--font-mono); font-size: 11px; }

  .subject-pills { display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 6px; }
  .pill { background: var(--panel-2); border: 1px solid var(--border); color: var(--muted); padding: 4px 8px; border-radius: 99px; font-size: 10.5px; font-weight: 700; cursor: pointer; }
  .pill.active { background: var(--gold); color: #14121a; border-color: var(--gold); }

  .data-table { width: 100%; border-collapse: collapse; font-size: 10.5px; }
  .data-table th, .data-table td { padding: 5px 5px; border-bottom: 1px solid rgba(58, 51, 70, 0.75); text-align: left; vertical-align: top; }
  .data-table th { font-family: var(--font-mono); font-size: 9.5px; color: var(--muted); text-transform: uppercase; background: #131119; }
  .data-table td.num, .data-table th.num { text-align: right; font-family: var(--font-mono); }
  .win-sal { color: var(--gold); font-weight: 700; }
  .win-flip { color: #fda4af; font-weight: 800; }

  .audit-verdict-box {
    background: linear-gradient(180deg, #2b141a 0%, #18131e 100%);
    border: 1px solid rgba(244, 63, 94, 0.7); border-left: 4px solid var(--danger);
    border-radius: 10px; padding: 10px 12px;
  }
  .audit-verdict-box h3 { font-family: var(--font-mono); font-size: 10.5px; color: #fda4af; margin-bottom: 4px; letter-spacing: 0.04em; }
  .audit-verdict-box p { font-size: 11.5px; color: var(--text); line-height: 1.45; }

  .audit-kpis { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; font-family: var(--font-mono); }
  .kpi-tile { background: var(--panel-2); border: 1px solid var(--border); border-radius: 8px; padding: 7px 8px; }
  .kpi-tile .k { font-size: 9px; color: var(--muted); text-transform: uppercase; }
  .kpi-tile .v { font-size: 15px; font-weight: 800; color: var(--gold); margin-top: 2px; }

  .audit-actions { display: grid; grid-template-columns: 1fr auto; gap: 6px; }
  .audit-run-btn {
    background: linear-gradient(135deg, #d99426 0%, #a86410 100%); border: 1px solid var(--gold);
    color: #14121a; font-weight: 900; font-size: 11.5px; padding: 8px 10px; border-radius: 8px; cursor: pointer;
  }
  .audit-card { background: var(--panel-2); border: 1px solid var(--border); border-radius: 9px; padding: 8px 10px; }
  .audit-card-hdr { display: flex; justify-content: space-between; align-items: center; gap: 6px; margin-bottom: 4px; }
  .audit-card-title { font-family: var(--font-mono); font-size: 10.5px; font-weight: 800; color: var(--text); }
  .audit-card-body { font-size: 10.5px; color: #cbc3b8; line-height: 1.4; }
  .audit-card-metric {
    margin-top: 5px; font-family: var(--font-mono); font-size: 9.5px; color: var(--cyan);
    background: #121018; border: 1px solid rgba(58, 51, 70, 0.85); border-radius: 6px; padding: 4px 6px;
  }

  .tag-pill { display: inline-block; font-family: var(--font-mono); font-size: 8.5px; font-weight: 800; padding: 1px 5px; border-radius: 4px; }
  .tag-fact { background: rgba(74, 222, 128, 0.14); color: var(--green); border: 1px solid rgba(74, 222, 128, 0.4); }
  .tag-standin { background: rgba(240, 180, 76, 0.15); color: var(--gold); border: 1px solid rgba(240, 180, 76, 0.45); }
  .tag-fail { background: rgba(244, 63, 94, 0.18); color: #fda4af; border: 1px solid rgba(244, 63, 94, 0.5); }

  .receipt-card { background: #121018; border: 1px solid var(--border); border-radius: 8px; padding: 8px 10px; margin-bottom: 8px; }
  .receipt-head { font-family: var(--font-mono); font-size: 10px; color: var(--gold); margin-bottom: 5px; word-break: break-all; }
  .receipt-body {
    white-space: pre-wrap; font-family: var(--font-mono); font-size: 9.5px; color: #d5ccbe;
    background: #0b0910; padding: 7px; border-radius: 5px; border: 1px solid #262033; overflow-x: auto; max-height: 170px;
  }

  .log-box {
    background: #100e16; border: 1px solid var(--border); border-radius: 8px; padding: 7px;
    height: 100px; overflow-y: auto; font-family: var(--font-mono); font-size: 9.5px;
    display: flex; flex-direction: column; gap: 3px;
  }
  .log-entry { color: var(--muted); line-height: 1.3; }
  .log-entry.warn { color: var(--gold); } .log-entry.crit { color: var(--danger); font-weight: 700; } .log-entry.cool { color: var(--cyan); }
</style>
</head>
<body>

<header>
  <div class="brand">
    <div class="brand-badge" aria-hidden="true">🌋</div>
    <div>
      <h1>THE SAL VOLCANO · PHASE 2</h1>
      <div class="sub">AUDITED MAGMA (__BOOM_FMT__) × 3D SCULPTED VULCANO · FORMANT CAT AUDIO · ASH AUDIT (MIT · OFFLINE)</div>
    </div>
  </div>
  <div class="header-controls">
    <div class="mode-group" role="tablist" aria-label="Simulation Mode">
      <button id="btnSandbox" class="mode-btn active" type="button">Sandbox</button>
      <button id="btnSurvival" class="mode-btn" type="button">60s Survival</button>
    </div>
    <button id="btnHeatmap" class="icon-btn" type="button">PDE Heatmap</button>
    <button id="btnCutaway" class="icon-btn" type="button">Cat Cutaway</button>
    <button id="btnWireframe" class="icon-btn" type="button">Wireframe</button>
    <button id="btnOpenAudit" class="icon-btn audit-cta" type="button">🔍 ASH AUDIT (__ADV_TOTAL_PCT__% ADVOCACY)</button>
    <button id="btnAudio" class="icon-btn" type="button">🔇 Sound Off</button>
  </div>
</header>

<div class="workspace">
  <!-- 3D Viewport -->
  <div class="viewport-wrap" id="viewportWrap">
    <canvas id="volcanoCanvas"></canvas>

    <div class="hud-top-left">
      <div class="hud-card">
        <div class="claim-strip">&ldquo;__CLAIM_M1__&rdquo;</div>
        <div class="vei-row">
          <span class="boom-pill">THE BOOM: __BOOM_FMT__</span>
          <span class="vei-pill" id="veiPill">VEI-0</span>
          <button class="audit-hud-pill" id="btnHudAudit" type="button" title="Jump to independent Ash Audit">AUDIT: __ADV_TOTAL_PCT__% ADVOCACY · __REVERSALS_COUNT__/6 REVERSALS</button>
          <span class="substrate-pill" id="substratePill">SUBSTRATE: SAL VULCANO</span>
        </div>
        <div class="coords-line"><span class="status-label" id="statusLabel">DORMANT (MILDLY ANXIOUS)</span> · SCORE: <span id="scoreReadout">0</span> MJ</div>
        <div class="physics-strip">
          <span>GAS φ<sub>g</sub>: <strong id="hudGas">12%</strong></span>
          <span>CONDUIT Q: <strong id="hudFlow">0.4 m³/s</strong></span>
          <span>FRACTURE σ: <strong id="hudFrac">155 MPa</strong></span>
          <span>PDE PEAK: <strong id="hudPde">820 °C</strong></span>
        </div>
        <div class="trit-strip">
          <span>BALANCED TRITS [P,T,S,φ,Q]:</span>
          <span class="trit-word" id="tritWord"><span class="t-neg">−</span><span class="t-zero">0</span><span class="t-pos">+</span><span class="t-neg">−</span><span class="t-zero">0</span></span>
        </div>
      </div>
    </div>

    <div class="survival-bar" id="survivalBar">
      <div>
        <div style="font-size:9px;color:#fca5a5;">EPISODE TIMER</div>
        <div class="survival-timer" id="survivalTimer">60.0s</div>
      </div>
      <div class="survival-wave" id="survivalWave">Incoming dares from Q, Murr &amp; Joe...</div>
    </div>

    <div class="hud-top-right">
      <div class="cam-bar" aria-label="Camera Presets">
        <button class="cam-btn active" data-cam="overview" type="button">Overview</button>
        <button class="cam-btn" data-cam="crater" type="button">Crater Rim</button>
        <button class="cam-btn" data-cam="cutaway" type="button">Chamber</button>
        <button class="cam-btn" data-cam="fault" type="button">Flatfoot Base</button>
        <button class="cam-btn active" id="btnAutoOrbit" type="button">Orbit</button>
      </div>
    </div>

    <div class="hud-bottom-left">
      <div class="seismo-box">
        <div class="seismo-hdr">
          <span id="scopeTitle">SEISMOGRAPH (FLATFOOT)</span>
          <div style="display:flex;align-items:center;gap:6px;">
            <strong id="richterReadout">M 0.4</strong>
            <button class="scope-toggle" id="btnScopeMode" type="button">Phase</button>
          </div>
        </div>
        <canvas id="seismoCanvas" width="235" height="52"></canvas>
      </div>
    </div>

    <div class="hud-hint">Drag to orbit · Scroll to zoom · Click Sal Vulcano to inject PDE hotspot</div>
    <div class="toast" id="toast"></div>

    <div class="alert-banner" id="alertBanner">
      <div class="alert-card" id="alertCard">
        <h2 id="alertTitle">TONIGHT'S BIG LOSER!</h2>
        <p id="alertDesc">Mount Vulcano suffered a catastrophic VEI-7 Prince Herb Super-Eruption.</p>
        <div class="alert-stats">
          <div class="alert-stat"><div class="v" id="endVei">VEI-7</div><div class="k">PEAK VEI</div></div>
          <div class="alert-stat"><div class="v" id="endEruptions">0</div><div class="k">ERUPTIONS</div></div>
          <div class="alert-stat"><div class="v" id="endScore">0 MJ</div><div class="k">ENERGY</div></div>
        </div>
        <button class="primary-btn" id="btnAlertRestart" type="button">Run Next Episode</button>
      </div>
    </div>
  </div>

  <!-- Sidebar: 3D Physics | Audited Magma | Ash Audit | Receipts -->
  <aside>
    <div class="sidebar-tabs">
      <button class="tab-btn active" data-tab="controls" type="button">🌋 3D Toy</button>
      <button class="tab-btn" data-tab="magma" type="button">📊 Magma</button>
      <button class="tab-btn" data-tab="audit" type="button">🔍 Ash Audit</button>
      <button class="tab-btn" data-tab="receipts" type="button">🧾 Receipts</button>
    </div>

    <!-- TAB 1: 3D PHYSICS & GAME LAYER -->
    <div class="tab-pane active" id="tab-controls">
      <div class="substrate-box">
        <div class="section-title" style="margin-bottom:0;">
          <span>3D Toy Substrate (Null Control)</span>
          <span style="font-family:var(--font-mono);font-size:9px;color:var(--muted);">Same PDE + ODE</span>
        </div>
        <div class="substrate-row">
          <button id="btnSubSal" class="sub-btn active" type="button">🌋 Sal Vulcano</button>
          <button id="btnSubNull" class="sub-btn" type="button">🎲 Null Seat Control</button>
        </div>
      </div>

      <div>
        <div class="section-title">
          <span>Live 3D Chamber Telemetry</span>
          <span id="tblProbReadout" style="color:var(--gold);font-family:var(--font-mono);">P(Loser): 12%</span>
        </div>
        <div class="metrics-grid">
          <div class="metric-card">
            <div class="metric-label">Chamber Pressure</div>
            <div class="metric-val" id="valPressure">32 MPa</div>
            <div class="bar-track"><div class="bar-fill" id="barPressure"></div></div>
          </div>
          <div class="metric-card">
            <div class="metric-label">Cat-Core Temp</div>
            <div class="metric-val" id="valTemp">820 °C</div>
            <div class="bar-track"><div class="bar-fill" id="barTemp"></div></div>
          </div>
          <div class="metric-card">
            <div class="metric-label">Flatfoot Stability</div>
            <div class="metric-val" id="valStability">95 %</div>
            <div class="bar-track"><div class="bar-fill" id="barStability"></div></div>
          </div>
          <div class="metric-card">
            <div class="metric-label">Eruption Count</div>
            <div class="metric-val" id="valEruptions">0</div>
            <div class="bar-track"><div class="bar-fill" id="barEruptions"></div></div>
          </div>
        </div>
      </div>

      <div>
        <div class="section-title">
          <span>Phobia &amp; Punishment Triggers</span>
          <span class="tag-pill tag-standin">3D LAYER · STAND-IN</span>
        </div>
        <div class="trigger-grid">
          <button class="trigger-btn" data-trigger="cat" type="button">
            <div class="t-top">🐱 Benjamin Cat</div>
            <div class="t-sub">Ailurophobia +42 MPa</div>
            <div class="cd-overlay"></div>
          </button>
          <button class="trigger-btn" data-trigger="germ" type="button">
            <div class="t-top">🦠 Germ Breach</div>
            <div class="t-sub">Germophobia +95 °C</div>
            <div class="cd-overlay"></div>
          </button>
          <button class="trigger-btn" data-trigger="bingo" type="button">
            <div class="t-top">📢 Yell "BINGO!"</div>
            <div class="t-sub">1,100 Seniors +52 MPa</div>
            <div class="cd-overlay"></div>
          </button>
          <button class="trigger-btn" data-trigger="heli" type="button">
            <div class="t-top">🚁 HellCopter</div>
            <div class="t-sub">Acrophobia -18% Stab</div>
            <div class="cd-overlay"></div>
          </button>
          <button class="trigger-btn" data-trigger="wedding" type="button">
            <div class="t-top">💍 Sister Wedding</div>
            <div class="t-sub">Brother-In-Loss +65 MPa</div>
            <div class="cd-overlay"></div>
          </button>
          <button class="trigger-btn" data-trigger="sneaker" type="button">
            <div class="t-top">👟 Crease Sneaker</div>
            <div class="t-sub">Crust +6% SiO₂ · Screech</div>
            <div class="cd-overlay"></div>
          </button>
          <button class="trigger-btn cool" data-trigger="orange" type="button">
            <div class="t-top">🍊 Orange Segment</div>
            <div class="t-sub">Vent Relief -42 MPa</div>
            <div class="cd-overlay"></div>
          </button>
          <button class="trigger-btn cool" data-trigger="goldfish" type="button">
            <div class="t-top">🧊 Freezer Goldfish</div>
            <div class="t-sub">4-Yr Foil Sink -110 °C</div>
            <div class="cd-overlay"></div>
          </button>
        </div>
      </div>

      <div class="action-row">
        <button class="erupt-btn" id="btnForceErupt" type="button">🐈 ERUPT CATS</button>
        <button class="icon-btn" id="btnReset" type="button">↺ Reset</button>
      </div>

      <div>
        <div class="section-title"><span>3D Geological Physics Sliders</span></div>
        <div class="slider-list">
          <div class="slider-item">
            <label for="slViscosity">Finance-Degree Silica (SiO₂) <span id="lblViscosity">62%</span></label>
            <input id="slViscosity" type="range" min="48" max="76" value="62" step="1">
          </div>
          <div class="slider-item">
            <label for="slShear">Flatfoot Tectonic Shear <span id="lblShear">1.0×</span></label>
            <input id="slShear" type="range" min="0.4" max="2.4" value="1.0" step="0.1">
          </div>
          <div class="slider-item">
            <label for="slDareRate">Earpiece Dare Influx <span id="lblDareRate">1.0×</span></label>
            <input id="slDareRate" type="range" min="0" max="3.0" value="1.0" step="0.1">
          </div>
          <div class="slider-item">
            <label for="slGravity">Staten Island Gravity (g) <span id="lblGravity">9.8 m/s²</span></label>
            <input id="slGravity" type="range" min="3.0" max="18.0" value="9.8" step="0.2">
          </div>
        </div>
      </div>

      <div>
        <div class="section-title"><span>Live 3D Telemetry Log</span></div>
        <div class="log-box" id="logBox"></div>
      </div>
    </div>

    <!-- TAB 2: AUDITED MAGMA CORE & 4-JOKER CONTROLS -->
    <div class="tab-pane" id="tab-magma">
      <div class="forge-card">
        <div class="forge-title">M1 VERBATIM CLAIM · AUDITED MAGMA v1 CORE</div>
        <div class="forge-claim">&ldquo;__CLAIM_M1__&rdquo;</div>
        <div class="forge-number-row">
          <span style="font-size:10.5px;color:var(--muted);">VOLCANIC INDEX (&ldquo;THE BOOM&rdquo;)</span>
          <span class="forge-number">__BOOM_FMT__</span>
        </div>
      </div>

      <div>
        <div class="section-title"><span>M3 Head-to-Head Controls (All 4 Main Jokers)</span></div>
        <div id="jokerBars">__JOKER_BARS_HTML__</div>
      </div>

      <div>
        <div class="section-title"><span>Exact Component Arithmetic (C1–C6)</span></div>
        <div class="subject-pills" id="subjectPills"></div>
        <table class="data-table">
          <thead>
            <tr><th>Component</th><th>Calculation</th><th class="num">Pts</th><th>Src</th></tr>
          </thead>
          <tbody id="magmaTableBody"></tbody>
        </table>
        <div class="mono" id="magmaTotalLine" style="margin-top:6px;color:var(--gold);">TOTAL VOLCANIC INDEX (Sal Vulcano): __BOOM_FMT__</div>
      </div>

      <div>
        <div class="section-title"><span>Season Punishment Ledger (R07, S1–S10E17)</span></div>
        <table class="data-table">
          <thead>
            <tr><th>Season</th><th class="num">Eps</th><th class="num">Sal</th><th class="num">Murr</th><th class="num">Q</th><th class="num">Joe</th></tr>
          </thead>
          <tbody id="seasonTableBody"></tbody>
        </table>
      </div>
    </div>

    <!-- TAB 3: UNVARNISHED ASH AUDIT (REACHABLE & UN-IGNORABLE) -->
    <div class="tab-pane" id="tab-audit">
      <div class="audit-verdict-box">
        <h3>🔍 ASH AUDIT VERDICT (UN-SOFTENED FROM v1)</h3>
        <p><strong>__VERDICT_HEADLINE__</strong>. Strip the 500-pt surname pun and Sal-tailored trivia weights, and Sal&rsquo;s +157.8% lead over Murr collapses to a statistically insignificant <strong>+__SIG_DIFF__ percentage-point</strong> edge over S1&ndash;S8 (<strong>z = __SIG_Z__, p = __SIG_P__</strong>) that <strong>reverses</strong> under an independent fan tally (R08).</p>
      </div>

      <div class="audit-kpis">
        <div class="kpi-tile"><div class="k">Advocacy Share (Boom)</div><div class="v">__ADV_TOTAL_PCT__%</div></div>
        <div class="kpi-tile"><div class="k">Advocacy Share (Margin)</div><div class="v">__ADV_MARGIN_PCT__%</div></div>
        <div class="kpi-tile"><div class="k">S1–S8 Sal vs Murr p</div><div class="v">__SIG_P__</div></div>
        <div class="kpi-tile"><div class="k">Sal #1 Win (1k Draws)</div><div class="v">__MC_SAL_PCT__%</div></div>
      </div>

      <div>
        <div class="section-title"><span>Sensitivity Analysis (A0–A6 · 4 Jokers)</span></div>
        <table class="data-table">
          <thead>
            <tr><th>Scenario</th><th class="num">Sal</th><th class="num">Murr</th><th class="num">Q</th><th class="num">Joe</th><th>Winner</th><th class="num">Sal</th></tr>
          </thead>
          <tbody>__AUDIT_TABLE_HTML__</tbody>
        </table>
      </div>

      <div>
        <div class="section-title"><span>Monte Carlo Neutral Weights (1,000 Draws · Seed __MC_SEED__)</span></div>
        <div id="mcBars"></div>
      </div>

      <div class="audit-card">
        <div class="audit-card-hdr">
          <span class="audit-card-title">R07 Source Arithmetic Error Caught</span>
          <span class="tag-pill tag-fail">WIKI DISCREPANCY</span>
        </div>
        <div class="audit-card-body">Fandom Wiki prints S1–S10E17 totals of Q=61, Murr=76, Sal=85, Joe=47, but its own 10 season rows sum to Q=61, <strong>Murr=77</strong>, Sal=85, <strong>Joe=48</strong>. Magma &amp; Ash Audit use exact column sums.</div>
      </div>

      <div class="audit-actions">
        <button class="audit-run-btn" id="btnRunAudit" type="button">▶ Run 3D Engine Self-Audit (T1 + T5)</button>
        <button class="icon-btn" id="btnCopyReceipt" type="button">📋 Copy</button>
      </div>

      <div class="audit-card">
        <div class="audit-card-hdr">
          <span class="audit-card-title">3D Toy T1 · Substrate Control (200 Trials/Arm)</span>
          <span class="tag-pill tag-fail" id="t1Badge">NULL NOT REJECTED</span>
        </div>
        <div class="audit-card-metric" id="t1Metric">Pending run...</div>
      </div>

      <div class="audit-card">
        <div class="audit-card-hdr">
          <span class="audit-card-title">3D Toy T5 · Dual-Solver Agreement (Euler vs RK4)</span>
          <span class="tag-pill tag-fact" id="t5Badge">VERIFIED</span>
        </div>
        <div class="audit-card-metric" id="t5Metric">Pending run...</div>
      </div>
    </div>

    <!-- TAB 4: VERBATIM RECEIPT VAULT (R01-R09) -->
    <div class="tab-pane" id="tab-receipts">
      <div class="section-title"><span>Embedded Public Receipts (R01–R09 · SHA-256 Verified)</span></div>
      <div id="receiptList"></div>
    </div>
  </aside>
</div>

<script id="salVolcanoData" type="application/json">__EMBEDDED_JSON__</script>
<script>
(() => {
  'use strict';

  const BUNDLE = JSON.parse(document.getElementById('salVolcanoData').textContent);
  const magmaData = BUNDLE.magma;
  const auditData = BUNDLE.audit;
  const receiptsList = BUNDLE.receipts;

  // =========================================================================
  // 1. PROCEDURAL DUAL-FORMANT STEREO WEB AUDIO SYNTHESIZER (FROM v5 LIFT)
  // =========================================================================
  const AudioEngine = (() => {
    let ctx = null, enabled = false, masterComp = null;
    let rumbleGain = null, rumbleFilter = null, purrGain = null, whiteBuf = null;

    function init() {
      if (ctx) return;
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      ctx = new AC();
      masterComp = ctx.createDynamicsCompressor();
      masterComp.threshold.value = -14;
      masterComp.knee.value = 18;
      masterComp.ratio.value = 6;
      masterComp.attack.value = 0.005;
      masterComp.release.value = 0.16;
      masterComp.connect(ctx.destination);

      const wSize = ctx.sampleRate * 2;
      whiteBuf = ctx.createBuffer(1, wSize, ctx.sampleRate);
      const wData = whiteBuf.getChannelData(0);
      for (let i = 0; i < wSize; i++) wData[i] = Math.random() * 2 - 1;

      const pBuf = ctx.createBuffer(1, wSize, ctx.sampleRate);
      const pData = pBuf.getChannelData(0);
      let lastOut = 0;
      for (let i = 0; i < wSize; i++) {
        const w = Math.random() * 2 - 1;
        pData[i] = (lastOut + 0.025 * w) / 1.025;
        lastOut = pData[i];
        pData[i] *= 3.2;
      }
      const noise = ctx.createBufferSource();
      noise.buffer = pBuf;
      noise.loop = true;
      rumbleFilter = ctx.createBiquadFilter();
      rumbleFilter.type = 'lowpass';
      rumbleFilter.frequency.value = 80;
      rumbleFilter.Q.value = 1.4;
      rumbleGain = ctx.createGain();
      rumbleGain.gain.value = 0.0001;
      noise.connect(rumbleFilter);
      rumbleFilter.connect(rumbleGain);
      rumbleGain.connect(masterComp);
      noise.start();

      const purrOsc = ctx.createOscillator();
      purrOsc.type = 'sawtooth';
      purrOsc.frequency.value = 27;
      const purrLfo = ctx.createOscillator();
      purrLfo.type = 'sine';
      purrLfo.frequency.value = 0.45;
      const purrLfoGain = ctx.createGain();
      purrLfoGain.gain.value = 0.012;
      const purrFilt = ctx.createBiquadFilter();
      purrFilt.type = 'lowpass';
      purrFilt.frequency.value = 115;
      purrGain = ctx.createGain();
      purrGain.gain.value = 0.0001;
      purrLfo.connect(purrLfoGain);
      purrLfoGain.connect(purrGain.gain);
      purrOsc.connect(purrFilt);
      purrFilt.connect(purrGain);
      purrGain.connect(masterComp);
      purrOsc.start();
      purrLfo.start();
    }

    function connectOut(node, panVal = 0) {
      if (ctx.createStereoPanner) {
        const panner = ctx.createStereoPanner();
        panner.pan.value = Math.max(-0.85, Math.min(0.85, panVal));
        node.connect(panner);
        panner.connect(masterComp);
      } else {
        node.connect(masterComp);
      }
    }

    function toggle() {
      init();
      if (!ctx) return false;
      if (ctx.state === 'suspended') ctx.resume();
      enabled = !enabled;
      if (!enabled) {
        if (rumbleGain) rumbleGain.gain.setTargetAtTime(0.0001, ctx.currentTime, 0.08);
        if (purrGain) purrGain.gain.setTargetAtTime(0.0001, ctx.currentTime, 0.08);
      }
      return enabled;
    }

    function setRumble(intensity) {
      if (!enabled || !ctx || !rumbleGain) return;
      const c = Math.max(0, Math.min(1, intensity));
      rumbleGain.gain.setTargetAtTime(0.012 + c * 0.24, ctx.currentTime, 0.12);
      rumbleFilter.frequency.setTargetAtTime(62 + c * 220, ctx.currentTime, 0.12);
      if (purrGain) purrGain.gain.setTargetAtTime(Math.max(0.0001, (1 - c * 1.4) * 0.022), ctx.currentTime, 0.2);
    }

    function playMeow(baseF = 520, pan = 0, delay = 0, dur = 0.42, vol = 0.13) {
      if (!enabled || !ctx) return;
      const t0 = ctx.currentTime + delay;
      const osc = ctx.createOscillator();
      osc.type = 'sawtooth';
      osc.frequency.setValueAtTime(baseF * 0.78, t0);
      osc.frequency.exponentialRampToValueAtTime(baseF * 1.46, t0 + dur * 0.34);
      osc.frequency.exponentialRampToValueAtTime(baseF * 0.68, t0 + dur);
      const vib = ctx.createOscillator();
      const vibG = ctx.createGain();
      vib.frequency.value = 6.5;
      vibG.gain.value = baseF * 0.035;
      vib.connect(vibG); vibG.connect(osc.frequency);
      const f1 = ctx.createBiquadFilter(); f1.type = 'bandpass'; f1.Q.value = 4.2;
      f1.frequency.setValueAtTime(620, t0); f1.frequency.exponentialRampToValueAtTime(1120, t0 + dur * 0.35); f1.frequency.exponentialRampToValueAtTime(520, t0 + dur);
      const f2 = ctx.createBiquadFilter(); f2.type = 'bandpass'; f2.Q.value = 5.0;
      f2.frequency.setValueAtTime(1650, t0); f2.frequency.exponentialRampToValueAtTime(2450, t0 + dur * 0.32); f2.frequency.exponentialRampToValueAtTime(1180, t0 + dur);
      const env = ctx.createGain();
      env.gain.setValueAtTime(0.0008, t0); env.gain.linearRampToValueAtTime(vol, t0 + dur * 0.15);
      env.gain.setValueAtTime(vol * 0.88, t0 + dur * 0.55); env.gain.exponentialRampToValueAtTime(0.0008, t0 + dur);
      osc.connect(f1); osc.connect(f2); f1.connect(env); f2.connect(env);
      connectOut(env, pan);
      osc.start(t0); vib.start(t0); osc.stop(t0 + dur + 0.04); vib.stop(t0 + dur + 0.04);
    }

    function playHiss(delay = 0, dur = 0.24, pan = 0, vol = 0.09) {
      if (!enabled || !ctx || !whiteBuf) return;
      const t0 = ctx.currentTime + delay;
      const srcN = ctx.createBufferSource(); srcN.buffer = whiteBuf;
      const hp = ctx.createBiquadFilter(); hp.type = 'bandpass';
      hp.frequency.setValueAtTime(4200, t0); hp.frequency.exponentialRampToValueAtTime(2600, t0 + dur); hp.Q.value = 1.6;
      const env = ctx.createGain();
      env.gain.setValueAtTime(0.001, t0); env.gain.linearRampToValueAtTime(vol, t0 + 0.025); env.gain.exponentialRampToValueAtTime(0.001, t0 + dur);
      srcN.connect(hp); hp.connect(env); connectOut(env, pan);
      srcN.start(t0); srcN.stop(t0 + dur + 0.03);
    }

    function playBoom(power = 1.0) {
      if (!enabled || !ctx) return;
      const now = ctx.currentTime;
      const p = Math.min(1.5, Math.max(0.5, power));
      const sub = ctx.createOscillator(), subG = ctx.createGain();
      sub.type = 'sine'; sub.frequency.setValueAtTime(118 * p, now); sub.frequency.exponentialRampToValueAtTime(24, now + 0.95);
      subG.gain.setValueAtTime(0.36 * p, now); subG.gain.exponentialRampToValueAtTime(0.001, now + 1.0);
      sub.connect(subG); connectOut(subG, 0); sub.start(now); sub.stop(now + 1.05);
      if (whiteBuf) {
        const roar = ctx.createBufferSource(); roar.buffer = whiteBuf;
        const rf = ctx.createBiquadFilter(); rf.type = 'lowpass';
        rf.frequency.setValueAtTime(680 * p, now); rf.frequency.exponentialRampToValueAtTime(95, now + 1.1);
        const rg = ctx.createGain(); rg.gain.setValueAtTime(0.24 * p, now); rg.gain.exponentialRampToValueAtTime(0.001, now + 1.15);
        roar.connect(rf); rf.connect(rg); connectOut(rg, 0); roar.start(now); roar.stop(now + 1.2);
      }
      const meowCount = Math.min(6, Math.max(3, Math.round(p * 3.4)));
      for (let m = 0; m < meowCount; m++) {
        const pan = ((m % 2 === 0 ? -1 : 1) * (0.25 + (m / meowCount) * 0.55));
        playMeow(430 + m * 82 + Math.random() * 95, pan, 0.04 + m * 0.095, 0.36 + Math.random() * 0.16, 0.13);
      }
      playHiss(0.08, 0.28, -0.35, 0.08);
      playHiss(0.22, 0.24, 0.4, 0.07);
    }

    function playPing(type) {
      if (!enabled || !ctx) return;
      const now = ctx.currentTime;
      if (type === 'cat') { playMeow(580 + Math.random() * 120, -0.3, 0, 0.44, 0.16); playHiss(0.04, 0.26, 0.3, 0.11); return; }
      if (type === 'heli' && whiteBuf) {
        const srcN = ctx.createBufferSource(); srcN.buffer = whiteBuf;
        const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 185; bp.Q.value = 2.4;
        const g = ctx.createGain(); g.gain.setValueAtTime(0.001, now);
        for (let k = 0; k < 7; k++) { const t = now + k * 0.072; g.gain.linearRampToValueAtTime(0.22 * (1 - k * 0.11), t + 0.02); g.gain.linearRampToValueAtTime(0.02, t + 0.065); }
        srcN.connect(bp); bp.connect(g); connectOut(g, 0); srcN.start(now); srcN.stop(now + 0.55); return;
      }
      if (type === 'wedding') {
        [523.25, 659.25, 783.99].forEach((freq, idx) => {
          const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'triangle'; o.frequency.value = freq;
          g.gain.setValueAtTime(0.11, now + idx * 0.09); g.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.09 + 0.42);
          o.connect(g); connectOut(g, (idx - 1) * 0.35); o.start(now + idx * 0.09); o.stop(now + idx * 0.09 + 0.45);
        });
        const groan = ctx.createOscillator(), gg = ctx.createGain(), gf = ctx.createBiquadFilter();
        groan.type = 'sawtooth'; groan.frequency.setValueAtTime(290, now + 0.26); groan.frequency.exponentialRampToValueAtTime(115, now + 0.72);
        gf.type = 'lowpass'; gf.frequency.value = 620; gg.gain.setValueAtTime(0.11, now + 0.26); gg.gain.exponentialRampToValueAtTime(0.001, now + 0.75);
        groan.connect(gf); gf.connect(gg); connectOut(gg, 0); groan.start(now + 0.26); groan.stop(now + 0.78); return;
      }
      if (type === 'bingo') {
        [523.25, 659.25, 783.99, 1046.5].forEach((freq, idx) => {
          const o = ctx.createOscillator(), f = ctx.createBiquadFilter(), g = ctx.createGain();
          o.type = 'sawtooth'; o.frequency.value = freq; f.type = 'lowpass';
          f.frequency.setValueAtTime(1800, now + idx * 0.06); f.frequency.exponentialRampToValueAtTime(650, now + idx * 0.06 + 0.35);
          g.gain.setValueAtTime(0.09, now + idx * 0.06); g.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.06 + 0.38);
          o.connect(f); f.connect(g); connectOut(g, (idx - 1.5) * 0.25); o.start(now + idx * 0.06); o.stop(now + idx * 0.06 + 0.4);
        }); return;
      }
      if (type === 'orange' || type === 'goldfish' || type === 'cool') {
        const notes = type === 'goldfish' ? [880, 1174.66, 1318.5, 1760] : [587.33, 739.99, 880, 1174.66];
        notes.forEach((freq, idx) => {
          const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'sine'; o.frequency.value = freq;
          g.gain.setValueAtTime(0.09, now + idx * 0.055); g.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.055 + 0.32);
          o.connect(g); connectOut(g, (idx - 1.5) * 0.3); o.start(now + idx * 0.055); o.stop(now + idx * 0.055 + 0.35);
        }); return;
      }
      if (type === 'sneaker') {
        const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'triangle';
        o.frequency.setValueAtTime(980, now); o.frequency.linearRampToValueAtTime(1640, now + 0.09); o.frequency.linearRampToValueAtTime(840, now + 0.22);
        g.gain.setValueAtTime(0.12, now); g.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
        o.connect(g); connectOut(g, 0.2); o.start(now); o.stop(now + 0.28); return;
      }
      const osc = ctx.createOscillator(), gain = ctx.createGain(); osc.type = 'sine';
      osc.frequency.setValueAtTime(340, now); osc.frequency.exponentialRampToValueAtTime(740, now + 0.11); osc.frequency.exponentialRampToValueAtTime(220, now + 0.28);
      gain.gain.setValueAtTime(0.11, now); gain.gain.exponentialRampToValueAtTime(0.001, now + 0.3);
      osc.connect(gain); connectOut(gain, -0.2); osc.start(now); osc.stop(now + 0.32);
    }

    return { toggle, setRumble, playBoom, playPing };
  })();

  // =========================================================================
  // 2. 2D FINITE-DIFFERENCE THERMAL DIFFUSION PDE FIELD (20x20)
  // =========================================================================
  const PDE_N = 20;
  const SEG_THETA = 36;
  const MAX_RADIUS = 2.45;
  const BASE_HEIGHT = 1.90;
  let pdeTemp = new Float32Array(PDE_N * PDE_N);
  let pdeNext = new Float32Array(PDE_N * PDE_N);

  function resetPDE() {
    for (let j = 0; j < PDE_N; j++) {
      for (let i = 0; i < PDE_N; i++) {
        const dx = (i / (PDE_N - 1)) * 2 - 1;
        const dz = (j / (PDE_N - 1)) * 2 - 1;
        pdeTemp[j * PDE_N + i] = 18 + Math.exp(-(dx * dx + dz * dz) * 4.5) * 620;
      }
    }
  }
  resetPDE();

  function stepPDE(dt, coreTemp) {
    const kappa = 0.18, cool = 0.08, cIdx = Math.floor(PDE_N / 2);
    for (let dj = -1; dj <= 0; dj++) {
      for (let di = -1; di <= 0; di++) {
        const idx = (cIdx + dj) * PDE_N + (cIdx + di);
        pdeTemp[idx] += (coreTemp - pdeTemp[idx]) * Math.min(1, dt * 2.5);
      }
    }
    let peak = 0;
    for (let j = 1; j < PDE_N - 1; j++) {
      for (let i = 1; i < PDE_N - 1; i++) {
        const idx = j * PDE_N + i;
        const lap = pdeTemp[idx - 1] + pdeTemp[idx + 1] + pdeTemp[idx - PDE_N] + pdeTemp[idx + PDE_N] - 4 * pdeTemp[idx];
        const nextVal = Math.max(18, Math.min(1300, pdeTemp[idx] + (kappa * lap - cool * (pdeTemp[idx] - 18)) * dt * 8));
        pdeNext[idx] = nextVal;
        if (nextVal > peak) peak = nextVal;
      }
    }
    for (let k = 0; k < PDE_N; k++) {
      pdeNext[k] = 18; pdeNext[(PDE_N - 1) * PDE_N + k] = 18;
      pdeNext[k * PDE_N] = 18; pdeNext[k * PDE_N + (PDE_N - 1)] = 18;
    }
    const tmp = pdeTemp; pdeTemp = pdeNext; pdeNext = tmp;
    return peak;
  }

  function samplePDE(x, z) {
    const u = Math.max(0, Math.min(1, (x / MAX_RADIUS) * 0.5 + 0.5));
    const v = Math.max(0, Math.min(1, (z / MAX_RADIUS) * 0.5 + 0.5));
    return pdeTemp[Math.min(PDE_N - 1, Math.floor(v * (PDE_N - 1))) * PDE_N + Math.min(PDE_N - 1, Math.floor(u * (PDE_N - 1)))];
  }

  function injectPDEHotspot(wx, wz, deltaC) {
    const u = Math.max(0.08, Math.min(0.92, (wx / MAX_RADIUS) * 0.5 + 0.5));
    const v = Math.max(0.08, Math.min(0.92, (wz / MAX_RADIUS) * 0.5 + 0.5));
    const ci = Math.floor(u * (PDE_N - 1)), cj = Math.floor(v * (PDE_N - 1));
    for (let dj = -1; dj <= 1; dj++) {
      for (let di = -1; di <= 1; di++) {
        const ni = ci + di, nj = cj + dj;
        if (ni > 0 && ni < PDE_N - 1 && nj > 0 && nj < PDE_N - 1) {
          pdeTemp[nj * PDE_N + ni] = Math.max(18, Math.min(1300, pdeTemp[nj * PDE_N + ni] + deltaC * (di === 0 && dj === 0 ? 1.0 : 0.45)));
        }
      }
    }
  }

  // =========================================================================
  // 3. STATE & POPULATE AUDITED MAGMA / ASH AUDIT / RECEIPT UI
  // =========================================================================
  const state = {
    mode: 'sandbox', substrate: 'sal', scopeMode: 'seismo', time: 0,
    pressure: 32, prevPressure: 32, dpdt: 0, temperature: 820, pdePeak: 820,
    viscosity: 62, shear: 1.0, dareRate: 1.0, gravity: 9.8, stability: 95,
    calderaDepth: 0, vei: 0, peakVei: 0, richter: 0.4, eruptions: 0, score: 0,
    eruptingTimer: 0, shake: 0, gasFraction: 0.12, conduitFlow: 0.4, fractureStress: 155,
    heatmap: false, cutaway: false, wireframe: false, autoOrbit: true,
    camAz: 0.24, camEl: 0.22, camDist: 5.0, targetAz: 0.24, targetEl: 0.22, targetDist: 5.0,
    survivalLeft: 60.0, nextWaveIn: 3.5, survivalEnded: false,
    cooldowns: { orange: 0, goldfish: 0 },
    seismoBuf: new Float32Array(120), phaseTrail: [], lastEngineAudit: null
  };

  const bombs = [], plumes = [], shockwaves = [], floaters = [];
  const lavaDeposits = [
    { x: -1.08, y: 0.50, z: -0.22, heat: 0.95, breed: 0 },
    { x: 1.06,  y: 0.50, z: -0.18, heat: 0.92, breed: 1 },
    { x: -1.42, y: 0.24, z: 0.28,  heat: 0.88, breed: 2 },
    { x: 1.38,  y: 0.26, z: 0.24,  heat: 0.85, breed: 3 }
  ];

  function volcanoHeight(r) {
    if (r >= MAX_RADIUS) return -0.08;
    const dMogi = 0.85;
    const mogiUplift = Math.max(0, (state.pressure - 32) / 218) * 0.14 * (dMogi / Math.pow(r * r + dMogi * dMogi, 1.5));
    if (r < 0.68) return 1.84 - state.calderaDepth * 0.18 + mogiUplift;
    if (r < 1.55) return 0.56 * (1 - ((r - 0.68) / 0.87) * 0.68) + mogiUplift * 0.4;
    return -0.05;
  }

  const canvas = document.getElementById('volcanoCanvas');
  const ctx = canvas.getContext('2d');
  const seismoCanvas = document.getElementById('seismoCanvas');
  const sCtx = seismoCanvas.getContext('2d');

  const ui = {
    veiPill: document.getElementById('veiPill'),
    statusLabel: document.getElementById('statusLabel'),
    substratePill: document.getElementById('substratePill'),
    scoreReadout: document.getElementById('scoreReadout'),
    hudGas: document.getElementById('hudGas'),
    hudFlow: document.getElementById('hudFlow'),
    hudFrac: document.getElementById('hudFrac'),
    hudPde: document.getElementById('hudPde'),
    tritWord: document.getElementById('tritWord'),
    scopeTitle: document.getElementById('scopeTitle'),
    btnScopeMode: document.getElementById('btnScopeMode'),
    richterReadout: document.getElementById('richterReadout'),
    tblProbReadout: document.getElementById('tblProbReadout'),
    valPressure: document.getElementById('valPressure'),
    barPressure: document.getElementById('barPressure'),
    valTemp: document.getElementById('valTemp'),
    barTemp: document.getElementById('barTemp'),
    valStability: document.getElementById('valStability'),
    barStability: document.getElementById('barStability'),
    valEruptions: document.getElementById('valEruptions'),
    barEruptions: document.getElementById('barEruptions'),
    logBox: document.getElementById('logBox'),
    toast: document.getElementById('toast'),
    survivalBar: document.getElementById('survivalBar'),
    survivalTimer: document.getElementById('survivalTimer'),
    survivalWave: document.getElementById('survivalWave'),
    alertBanner: document.getElementById('alertBanner'),
    alertCard: document.getElementById('alertCard'),
    alertTitle: document.getElementById('alertTitle'),
    alertDesc: document.getElementById('alertDesc'),
    endVei: document.getElementById('endVei'),
    endEruptions: document.getElementById('endEruptions'),
    endScore: document.getElementById('endScore'),
    btnHeatmap: document.getElementById('btnHeatmap'),
    btnCutaway: document.getElementById('btnCutaway'),
    btnWireframe: document.getElementById('btnWireframe'),
    btnAudio: document.getElementById('btnAudio'),
    btnAutoOrbit: document.getElementById('btnAutoOrbit'),
    btnSandbox: document.getElementById('btnSandbox'),
    btnSurvival: document.getElementById('btnSurvival'),
    btnSubSal: document.getElementById('btnSubSal'),
    btnSubNull: document.getElementById('btnSubNull'),
    btnOpenAudit: document.getElementById('btnOpenAudit'),
    btnHudAudit: document.getElementById('btnHudAudit'),
    btnRunAudit: document.getElementById('btnRunAudit'),
    btnCopyReceipt: document.getElementById('btnCopyReceipt'),
    t1Badge: document.getElementById('t1Badge'),
    t1Metric: document.getElementById('t1Metric'),
    t5Badge: document.getElementById('t5Badge'),
    t5Metric: document.getElementById('t5Metric'),
    slViscosity: document.getElementById('slViscosity'),
    lblViscosity: document.getElementById('lblViscosity'),
    slShear: document.getElementById('slShear'),
    lblShear: document.getElementById('lblShear'),
    slDareRate: document.getElementById('slDareRate'),
    lblDareRate: document.getElementById('lblDareRate'),
    slGravity: document.getElementById('slGravity'),
    lblGravity: document.getElementById('lblGravity')
  };

  let toastTimeout = null;
  function showToast(msg) {
    ui.toast.textContent = msg;
    ui.toast.classList.add('show');
    clearTimeout(toastTimeout);
    toastTimeout = setTimeout(() => ui.toast.classList.remove('show'), 2600);
  }
  function addLog(msg, level = '') {
    const mins = String(Math.floor(state.time / 60)).padStart(2, '0');
    const secs = String(Math.floor(state.time % 60)).padStart(2, '0');
    const el = document.createElement('div');
    el.className = 'log-entry' + (level ? ' ' + level : '');
    el.textContent = `[T+${mins}:${secs}] ${msg}`;
    ui.logBox.prepend(el);
    while (ui.logBox.children.length > 40) ui.logBox.removeChild(ui.logBox.lastChild);
  }
  function switchTab(tabName) {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === tabName));
    document.querySelectorAll('.tab-pane').forEach(p => p.classList.toggle('active', p.id === `tab-${tabName}`));
    if (tabName === 'audit' && !state.lastEngineAudit) runEngineAudit(false);
  }

  // Populate Audited Magma Subject Switcher, Season Table, Monte Carlo Bars, and Receipt Vault
  function initAuditedPanels() {
    const pillsBox = document.getElementById('subjectPills');
    const tbody = document.getElementById('magmaTableBody');
    const totalLine = document.getElementById('magmaTotalLine');

    function renderSubject(sid) {
      const s = magmaData.by_id[sid];
      document.querySelectorAll('#subjectPills .pill').forEach(p => p.classList.toggle('active', p.dataset.sid === sid));
      tbody.innerHTML = '';
      s.components.forEach(c => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td><strong>${c.code}</strong> ${c.name}<div style="font-size:9px;color:#988fa8;">${c.advocacy_flag}</div></td>`
          + `<td class="mono">${c.formula}</td>`
          + `<td class="num"><strong>+${c.points.toLocaleString()}</strong></td>`
          + `<td class="mono">${c.receipt_ids.join(',')}</td>`;
        tbody.appendChild(tr);
      });
      totalLine.textContent = `TOTAL VOLCANIC INDEX (${s.name}): ${s.volcanic_index.toLocaleString()} (Rank #${s.rank})`;
    }

    magmaData.subjects_ranked.forEach(s => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pill' + (s.id === 'sal' ? ' active' : '');
      btn.dataset.sid = s.id;
      btn.textContent = `#${s.rank} ${s.name.split(' ')[0]} (${s.volcanic_index.toLocaleString()})`;
      btn.addEventListener('click', () => renderSubject(s.id));
      pillsBox.appendChild(btn);
    });
    renderSubject('sal');

    const seasonBody = document.getElementById('seasonTableBody');
    const seasonRows = [[1,16,5,5,4,5],[2,28,10,8,7,6],[3,31,10,9,7,6],[4,26,8,9,5,6],[5,26,10,8,7,7],[6,26,9,9,8,4],[7,26,9,7,7,5],[8,26,7,9,6,5],[9,26,9,9,5,4],[10,17,8,4,5,0]];
    seasonRows.forEach(r => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>S${r[0]}</td><td class="num">${r[1]}</td><td class="num">${r[2]}</td><td class="num">${r[3]}</td><td class="num">${r[4]}</td><td class="num">${r[5]}</td>`;
      seasonBody.appendChild(tr);
    });
    const tot = magmaData.season_totals_s1_s10e17;
    const trTot = document.createElement('tr');
    trTot.innerHTML = `<td><strong>Sum</strong></td><td class="num"><strong>248</strong></td><td class="num"><strong>${tot.sal}</strong></td><td class="num"><strong>${tot.murr}</strong></td><td class="num"><strong>${tot.q}</strong></td><td class="num"><strong>${tot.joe}</strong></td>`;
    seasonBody.appendChild(trTot);

    const mcBox = document.getElementById('mcBars');
    ['sal', 'murr', 'q', 'joe'].forEach(sid => {
      const pct = auditData.monte_carlo.win_rates_pct[sid];
      const cnt = auditData.monte_carlo.win_counts[sid];
      const row = document.createElement('div');
      row.className = 'jbar-row';
      row.innerHTML = `<div class="jbar-meta"><span>${auditData.subject_names[sid]}</span><span class="mono">${cnt}/${auditData.monte_carlo.draws} (${pct}%)</span></div>`
        + `<div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${sid==='sal'?'linear-gradient(90deg,#ff5a1f,#f0b44c)':'#6fd3c9'};"></div></div>`;
      mcBox.appendChild(row);
    });

    const recBox = document.getElementById('receiptList');
    receiptsList.forEach(r => {
      const card = document.createElement('div');
      card.className = 'receipt-card';
      const head = document.createElement('div');
      head.className = 'receipt-head';
      head.textContent = `${r.receipt_id} · ${r.source_title} · SHA-256: ${r.sha256}`;
      const body = document.createElement('pre');
      body.className = 'receipt-body';
      body.textContent = r.content;
      card.appendChild(head);
      card.appendChild(body);
      recBox.appendChild(card);
    });
  }

  // =========================================================================
  // 4. 3D ENGINE SELF-AUDIT (T1 NULL SUBSTRATE + T5 EULER VS RK4)
  // =========================================================================
  function mulberry32(seed) {
    let a = seed >>> 0;
    return () => {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function fnv1aHex(str) {
    let h = 0x811c9dc5;
    for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 0x01000193); }
    return (h >>> 0).toString(16).padStart(8, '0');
  }
  function erf(x) {
    const sign = x >= 0 ? 1 : -1, ax = Math.abs(x), t = 1 / (1 + 0.3275911 * ax);
    return sign * (1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-ax * ax));
  }
  function simulateEpisodeEnergy(rng, mode) {
    const salDeltas = [42, 26, 52, 30, 65, 24];
    let p = 32, totalEnergy = 0;
    const thresh = 152 + (state.viscosity - 60) * 1.6;
    for (let step = 0; step < 60; step++) {
      p = Math.max(10, Math.min(250, p + 0.25));
      if (step % 4 === 0) p = Math.min(250, p + (mode === 'sal' ? salDeltas[Math.floor(rng() * salDeltas.length)] : 20 + rng() * 39.66));
      if (p >= thresh) {
        const vf = (state.viscosity - 46) / 30;
        const vei = Math.max(1, Math.min(8, Math.round(Math.min(1.5, (p / 155) * (0.7 + vf * 0.65)) * 5.6 + vf * 1.4)));
        totalEnergy += Math.round(Math.pow(2.3, vei) * 14);
        p = Math.max(35, p - (35 + vei * 11));
      }
    }
    return totalEnergy;
  }
  function runEngineAudit(announce = true) {
    const N = 200, rngS = mulberry32(19761106), rngN = mulberry32(20261212);
    const sV = [], nV = [];
    for (let i = 0; i < N; i++) { sV.push(simulateEpisodeEnergy(rngS, 'sal')); nV.push(simulateEpisodeEnergy(rngN, 'null')); }
    const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
    const vari = (a, m) => a.reduce((x, y) => x + (y - m) * (y - m), 0) / (a.length - 1);
    const mS = mean(sV), mN = mean(nV);
    const tStat = (mS - mN) / Math.sqrt(Math.max(1e-9, vari(sV, mS) / N + vari(nV, mN) / N));
    const pVal = Math.max(0.0001, Math.min(1.0, 1 - erf(Math.abs(tStat) / Math.SQRT2)));

    const dt = 0.1, relVisc = Math.pow(1.14, state.viscosity - 52);
    const f = p => (state.dareRate * 1.7) - (1.2 + Math.max(0.05, (p * 0.085) / relVisc) * 0.25);
    let pE = 32, pR = 32, maxD = 0;
    for (let i = 0; i < 60; i++) {
      pE = Math.max(10, Math.min(250, pE + f(pE) * dt));
      const k1 = f(pR), k2 = f(pR + 0.5 * dt * k1), k3 = f(pR + 0.5 * dt * k2), k4 = f(pR + dt * k3);
      pR = Math.max(10, Math.min(250, pR + (dt / 6) * (k1 + 2 * k2 + 2 * k3 + k4)));
      maxD = Math.max(maxD, Math.abs(pE - pR));
    }
    const hash = fnv1aHex(`${pE.toFixed(4)}|${pR.toFixed(4)}|${state.viscosity}|${state.dareRate}`);
    state.lastEngineAudit = { mS: Math.round(mS), mN: Math.round(mN), tStat: Number(tStat.toFixed(2)), pVal: Number(pVal.toFixed(3)), pE, pR, maxD, hash };
    ui.t1Badge.textContent = pVal >= 0.05 ? 'NULL NOT REJECTED' : 'VARIANCE DIFF ONLY';
    ui.t1Metric.textContent = `Sal μ=${Math.round(mS)} MJ vs Null μ=${Math.round(mN)} MJ · t=${tStat.toFixed(2)}, p=${pVal.toFixed(3)} (n=200/arm)`;
    ui.t5Badge.textContent = maxD < 0.05 ? 'AGREE' : 'DRIFT';
    ui.t5Metric.textContent = `Euler=${pE.toFixed(3)} · RK4=${pR.toFixed(3)} MPa · Δmax=${maxD.toExponential(2)} · fnv=${hash}`;
    if (announce) showToast(`🔍 3D Engine Audit: T1 p=${pVal.toFixed(3)} · T5 fnv:${hash}`);
  }

  function copyAuditReceipt() {
    if (!state.lastEngineAudit) runEngineAudit(false);
    const e = state.lastEngineAudit;
    const text = [
      '# THE SAL VOLCANO PHASE 2 — AUDITED RECEIPT',
      `M1 Claim: "${magmaData.claim_m1}"`,
      `Volcanic Index ("the Boom"): ${magmaData.the_boom} (Sal) vs 1,030 (Murr), 910 (Q), 705 (Joe)`,
      `Ash Audit Verdict: ${auditData.verdict_headline}`,
      `S1-S8 Punishments (R07): Sal 33.17% vs Murr 31.22% (z=${auditData.s1_s8_significance.z_stat}, p=${auditData.s1_s8_significance.p_value})`,
      `Rank Reversals: ${auditData.reversals_where_sal_loses_rank_1.join(', ')} (incl. A5 Reddit S1-S8: Murr 62 > Sal 61)`,
      `3D Toy Self-Audit: T1 Sal=${e.mS} MJ vs Null=${e.mN} MJ (p=${e.pVal}) · T5 Euler/RK4 Δmax=${e.maxD.toExponential(2)} (fnv=${e.hash})`
    ].join('\n');
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(() => showToast('📋 Audited receipt copied!')).catch(() => {});
    }
  }

  // =========================================================================
  // 5. ERUPTION, TRIGGERS & SURVIVAL
  // =========================================================================
  function spawnFloater(emoji, label, color) {
    const a = Math.random() * Math.PI * 2, rad = 0.25 + Math.random() * 0.55;
    floaters.push({ x: Math.cos(a) * rad, y: BASE_HEIGHT + 0.15, z: Math.sin(a) * rad, vy: 0.55 + Math.random() * 0.25, emoji, label, color, life: 1.8, maxLife: 1.8 });
  }

  function triggerEruption(intensityOverride = null, reason = 'Chamber Overpressure') {
    const vf = (state.viscosity - 46) / 30;
    const rawPower = intensityOverride !== null ? intensityOverride : Math.min(1.5, (state.pressure / 155) * (0.7 + vf * 0.65));
    const vei = Math.max(1, Math.min(8, Math.round(rawPower * 5.6 + vf * 1.4)));
    state.vei = Math.max(state.vei, vei);
    state.peakVei = Math.max(state.peakVei, vei);
    state.eruptions += 1;
    state.eruptingTimer = Math.max(state.eruptingTimer, 2.2 + vei * 0.45);
    state.shake = Math.max(state.shake, 0.35 + vei * 0.16);
    state.richter = Math.min(9.0, Math.max(state.richter, 2.8 + vei * 0.72));
    if (vei >= 7) state.calderaDepth = Math.min(0.65, state.calderaDepth + 0.22);

    const energyMJ = Math.round(Math.pow(2.3, vei) * 14);
    state.score += energyMJ;
    state.pressure = Math.max(35, state.pressure - (35 + vei * 11));
    state.stability = Math.max(0, state.stability - (4 + vei * 2.2) * state.shear);
    injectPDEHotspot(0, 0, 260);

    const bombCount = Math.min(72, 16 + vei * 8);
    for (let i = 0; i < bombCount; i++) {
      const a = Math.random() * Math.PI * 2, spread = 0.28 + Math.random() * (0.68 + vf * 0.52);
      const speed = (1.65 + Math.random() * 2.15) * (0.75 + vei * 0.14);
      bombs.push({
        x: (Math.random() - 0.5) * 0.30, y: BASE_HEIGHT - 0.04, z: (Math.random() - 0.5) * 0.30,
        vx: Math.cos(a) * spread * speed * 0.62, vy: speed * (0.88 + Math.random() * 0.45), vz: Math.sin(a) * spread * speed * 0.62,
        size: 7.5 + Math.random() * 5.0, breed: vei >= 7 && Math.random() < 0.45 ? 4 : Math.floor(Math.random() * 4),
        rot: (Math.random() - 0.5) * 2.4, rotSpeed: (Math.random() - 0.5) * 9.5, trail: [], heat: 1.0, bounces: 0, life: 3.8 + Math.random() * 2.6
      });
    }
    for (let i = 0; i < 18 + vei * 5; i++) {
      plumes.push({
        x: (Math.random() - 0.5) * 0.34, y: BASE_HEIGHT - 0.08 + Math.random() * 0.25, z: (Math.random() - 0.5) * 0.34,
        vx: (Math.random() - 0.5) * 0.35, vy: 0.65 + Math.random() * (0.85 + vei * 0.18), vz: (Math.random() - 0.5) * 0.35,
        radius: 0.18 + Math.random() * 0.22, life: 3.8 + Math.random() * 2.4, maxLife: 6.2, isPrinceHerb: vei >= 7
      });
    }
    shockwaves.push({ y: BASE_HEIGHT + 0.08, r: 0.32, maxR: 2.2 + vei * 0.28, life: 1.0, color: vei >= 7 ? '#b794f4' : '#f0b44c' });
    AudioEngine.playBoom(0.65 + vei * 0.14);

    if (vei >= 7) {
      addLog(`VEI-${vei} PRINCE HERB CAT-POCALYPSE! (${reason}) +${energyMJ} MJ`, 'crit');
      showToast(`🙀 VEI-${vei} PRINCE HERB CAT-POCALYPSE! TONIGHT'S BIG LOSER!`);
      if (state.mode === 'survival' && !state.survivalEnded) endSurvival(false);
    } else {
      addLog(`VEI-${vei} Cat Eruption (${reason}) · ${bombCount} cats · +${energyMJ} MJ`, 'warn');
      showToast(`🐈 VEI-${vei} Cat Eruption! (Audited Boom: __BOOM_FMT__)`);
    }
  }

  const TRIGGERS = {
    cat: { name: 'Benjamin Cat', run() { const dP = state.substrate === 'null' ? Math.round(25 + Math.random() * 34) : 42; state.pressure = Math.min(250, state.pressure + dP); state.temperature = Math.min(1280, state.temperature + 45); state.stability = Math.max(0, state.stability - 8 * state.shear); state.richter = Math.min(9, state.richter + 2.1); state.shake = Math.max(state.shake, 0.35); injectPDEHotspot(0.6, 0.5, 220); spawnFloater(state.substrate === 'null' ? '🎲' : '🐱', state.substrate === 'null' ? `NULL +${dP}` : 'BENJAMIN CAT!', '#f0b44c'); AudioEngine.playPing('cat'); addLog(`Benjamin Cat trigger (+${dP} MPa)`, 'warn'); } },
    germ: { name: 'Germ Breach', run() { state.temperature = Math.min(1280, state.temperature + 95); state.pressure = Math.min(250, state.pressure + 26); state.richter = Math.min(9, state.richter + 1.2); injectPDEHotspot(-0.6, 0.4, 340); spawnFloater('🦠', 'GERM BREACH!', '#a3e635'); AudioEngine.playPing('warn'); addLog('Germophobia PDE spike (+95 °C)', 'warn'); } },
    bingo: { name: 'B-I-N-G-NO!', run() { state.pressure = Math.min(250, state.pressure + 52); state.temperature = Math.min(1280, state.temperature + 55); state.richter = Math.min(9, state.richter + 2.4); state.shake = Math.max(state.shake, 0.42); injectPDEHotspot(0, -0.7, 260); spawnFloater('📢', 'BINGO!!', '#f43f5e'); AudioEngine.playPing('bingo'); addLog('False BINGO yelled (+52 MPa)', 'crit'); } },
    heli: { name: 'HellCopter', run() { state.stability = Math.max(0, state.stability - 18 * state.shear); state.pressure = Math.min(250, state.pressure + 30); state.richter = Math.min(9, state.richter + 2.6); state.shake = Math.max(state.shake, 0.48); spawnFloater('🚁', 'ACROPHOBIA!', '#6fd3c9'); AudioEngine.playPing('heli'); addLog('HellCopter drop (-18% Stability)', 'warn'); } },
    wedding: { name: 'Brother-In-Loss', run() { state.pressure = Math.min(250, state.pressure + 65); state.temperature = Math.min(1280, state.temperature + 80); state.stability = Math.max(0, state.stability - 14 * state.shear); state.richter = Math.min(9, state.richter + 3.2); state.shake = Math.max(state.shake, 0.65); injectPDEHotspot(0, 0, 380); spawnFloater('💍', 'BROTHER-IN-LOSS!', '#f472b6'); AudioEngine.playPing('wedding'); AudioEngine.playBoom(0.52); addLog('Sister wedding ambush (+65 MPa)', 'crit'); } },
    sneaker: { name: 'Crease Sneaker', run() { state.viscosity = Math.min(76, state.viscosity + 6); ui.slViscosity.value = state.viscosity; ui.lblViscosity.textContent = `${state.viscosity}%`; state.pressure = Math.min(250, state.pressure + 24); state.richter = Math.min(9, state.richter + 1.4); spawnFloater('👟', 'SNEAKER CREASED!', '#fb923c'); AudioEngine.playPing('sneaker'); addLog(`Sneaker creased (${state.viscosity}% SiO₂)`, 'warn'); } },
    orange: { name: 'Orange Segment', cooldown: 4.5, run() { state.pressure = Math.max(12, state.pressure - 42); state.stability = Math.min(100, state.stability + 12); injectPDEHotspot(0, 0, -180); spawnFloater('🍊', 'ORANGE SEGMENT!', '#f0b44c'); AudioEngine.playPing('orange'); addLog('Orange segment vent relief (-42 MPa)', 'cool'); } },
    goldfish: { name: 'Freezer Goldfish', cooldown: 6.0, run() { state.temperature = Math.max(700, state.temperature - 110); state.pressure = Math.max(12, state.pressure - 22); state.stability = Math.min(100, state.stability + 8); injectPDEHotspot(0, 0, -320); spawnFloater('🧊', 'FOIL GOLDFISH SINK', '#6fd3c9'); AudioEngine.playPing('goldfish'); addLog('4-yr freezer goldfish cryo sink (-110 °C)', 'cool'); } }
  };

  function fireTrigger(key) {
    if (state.mode === 'survival' && state.survivalEnded) return;
    const t = TRIGGERS[key]; if (!t) return;
    if (state.mode === 'survival' && t.cooldown && state.cooldowns[key] > 0) { showToast(`Cooling recharging (${state.cooldowns[key].toFixed(1)}s)`); return; }
    t.run();
    if (state.mode === 'survival' && t.cooldown) state.cooldowns[key] = t.cooldown;
    if (state.pressure >= state.fractureStress) triggerEruption(null, t.name);
  }

  function setSubstrate(sub) {
    state.substrate = sub;
    ui.btnSubSal.classList.toggle('active', sub === 'sal');
    ui.btnSubNull.classList.toggle('null-active', sub === 'null');
    ui.substratePill.classList.toggle('null-seat', sub === 'null');
    ui.substratePill.textContent = sub === 'sal' ? 'SUBSTRATE: SAL VULCANO' : 'SUBSTRATE: NULL SEAT CONTROL';
    showToast(sub === 'sal' ? '🌋 Substrate: Sal Vulcano' : '🎲 Substrate: Null Seat Control');
  }

  const SURVIVAL_WAVES = [
    { key: 'cat', text: 'Wave: Q released Benjamin Cat!' },
    { key: 'bingo', text: 'Wave: Joe forced Sal to yell BINGO!' },
    { key: 'germ', text: 'Wave: Murr sneezed on the console!' },
    { key: 'heli', text: 'Wave: HellCopter altitude drop!' },
    { key: 'sneaker', text: 'Wave: Chunky sneaker creased!' },
    { key: 'wedding', text: 'Wave: Brother-In-Loss ambush!' }
  ];

  function startMode(mode) {
    state.mode = mode;
    ui.btnSandbox.classList.toggle('active', mode === 'sandbox');
    ui.btnSurvival.classList.toggle('active', mode === 'survival');
    ui.alertBanner.classList.remove('visible');
    resetSimulation(false);
    if (mode === 'survival') {
      state.survivalLeft = 60.0; state.nextWaveIn = 2.8; state.survivalEnded = false;
      ui.survivalBar.classList.add('visible');
      ui.survivalWave.textContent = 'Use Orange Segments & Freezer Goldfish to stay under VEI-7!';
      showToast('⏱️ 60s Episode Survival: Keep Sal Vulcano below VEI-7!');
    } else {
      ui.survivalBar.classList.remove('visible');
    }
  }

  function endSurvival(won) {
    state.survivalEnded = true;
    ui.alertBanner.classList.add('visible');
    ui.alertCard.classList.toggle('victory', won);
    ui.endVei.textContent = `VEI-${state.peakVei}`;
    ui.endEruptions.textContent = String(state.eruptions);
    ui.endScore.textContent = `${state.score} MJ`;
    if (won) {
      ui.alertTitle.textContent = 'SOLO EPISODE VICTORY!';
      ui.alertDesc.textContent = 'Sal survived 60 seconds without a VEI-7 Prince Herb collapse. (Audited Volcanic Index remains __BOOM_FMT__ — 64.2% advocacy.)';
      AudioEngine.playPing('bingo');
    } else {
      ui.alertTitle.textContent = "TONIGHT'S BIG LOSER!";
      ui.alertDesc.textContent = `Mount Vulcano hit VEI-${state.peakVei} with ${state.survivalLeft.toFixed(1)}s left. Prepare for another Jaden Smith thigh tattoo.`;
    }
  }

  function resetSimulation(logMsg = true) {
    state.time = 0; state.pressure = 32; state.prevPressure = 32; state.dpdt = 0;
    state.temperature = 820; state.stability = 95; state.calderaDepth = 0;
    state.vei = 0; state.peakVei = 0; state.richter = 0.4; state.eruptions = 0;
    state.score = 0; state.eruptingTimer = 0; state.shake = 0;
    state.cooldowns.orange = 0; state.cooldowns.goldfish = 0; state.survivalEnded = false;
    bombs.length = 0; plumes.length = 0; shockwaves.length = 0; floaters.length = 0;
    lavaDeposits.length = 0; state.phaseTrail.length = 0; state.seismoBuf.fill(0); resetPDE();
    ui.alertBanner.classList.remove('visible');
    if (logMsg) showToast('↺ 3D Toy reset');
  }

  // =========================================================================
  // 6. SCULPTED 3D SAL VULCANO RENDERER (FROM v5 LIFT)
  // =========================================================================
  let W = 800, H = 600, DPR = 1;
  function resizeCanvas() {
    const rect = canvas.parentElement.getBoundingClientRect();
    W = Math.max(300, Math.floor(rect.width));
    H = Math.max(300, Math.floor(rect.height));
    DPR = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = W * DPR; canvas.height = H * DPR;
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  }
  function project(x, y, z, cosAz, sinAz, cosEl, sinEl, fov, camDist, shakeX, shakeY) {
    const yc = y - 0.52;
    const rx = x * cosAz - z * sinAz;
    const rz = x * sinAz + z * cosAz;
    const ry = yc * cosEl + rz * sinEl;
    const fz = -yc * sinEl + rz * cosEl + camDist;
    if (fz <= 0.35) return null;
    const scale = fov / fz;
    return { x: W * 0.5 + rx * scale + shakeX, y: H * 0.56 - ry * scale + shakeY, z: fz, scale };
  }
  const stars = Array.from({ length: 75 }, () => ({ x: Math.random(), y: Math.random() * 0.58, s: 0.7 + Math.random() * 1.5, a: 0.25 + Math.random() * 0.65 }));

  function heatColor(tempC, diff) {
    const t = Math.max(0, Math.min(1, (tempC - 18) / 950));
    let r, g, b;
    if (t < 0.33) { const k = t / 0.33; r = 25 + k * 25; g = 35 + k * 140; b = 70 + k * 120; }
    else if (t < 0.66) { const k = (t - 0.33) / 0.33; r = 50 + k * 200; g = 175 + k * 25; b = 190 - k * 145; }
    else { const k = (t - 0.66) / 0.34; r = 250; g = 200 - k * 70; b = 45 + k * 150; }
    const shade = 0.45 + 0.55 * diff;
    return `rgb(${Math.min(255, Math.round(r * shade))},${Math.min(255, Math.round(g * shade))},${Math.min(255, Math.round(b * shade))})`;
  }

  const CAT_BREEDS = [
    { body: '#1f1d28', belly: '#f6f3ec', earIn: '#f4a5ae', eye: '#fde047', stripe: '#0d0b12', trail: 'rgba(240,180,76,0.55)' },
    { body: '#ea7a2a', belly: '#fde8cc', earIn: '#f9a8b8', eye: '#86efac', stripe: '#9a3412', trail: 'rgba(251,146,60,0.55)' },
    { body: '#f7f2ea', belly: '#ffffff', earIn: '#f4a5ae', eye: '#fbbf24', stripe: '#c2571a', trail: 'rgba(253,224,71,0.52)' },
    { body: '#14111c', belly: '#262036', earIn: '#83637a', eye: '#6fd3c9', stripe: '#07050a', trail: 'rgba(111,211,201,0.55)' },
    { body: '#b794f4', belly: '#f3e8ff', earIn: '#f9a8d4', eye: '#f0b44c', stripe: '#6b21a8', trail: 'rgba(192,132,252,0.65)' }
  ];

  function drawCatSprite(c, x, y, size, angle, breedIdx, panicked) {
    const b = CAT_BREEDS[(breedIdx || 0) % CAT_BREEDS.length];
    const s = Math.max(4.5, size);
    c.save(); c.translate(x, y); c.rotate(angle || 0);
    if (!panicked) { c.fillStyle = 'rgba(0,0,0,0.34)'; c.beginPath(); c.ellipse(0, s * 0.72, s * 0.68, s * 0.2, 0, 0, Math.PI * 2); c.fill(); }
    const wag = Math.sin(state.time * (panicked ? 15 : 4.2) + x * 0.05) * s * 0.36;
    c.strokeStyle = b.body; c.lineWidth = Math.max(1.8, s * 0.22); c.lineCap = 'round';
    c.beginPath(); c.moveTo(-s * 0.45, s * 0.16); c.quadraticCurveTo(-s * 1.08, -s * 0.12 + wag, -s * 0.90, -s * 0.76 + wag * 0.5); c.stroke();
    c.fillStyle = b.body; c.beginPath(); c.ellipse(0, s * 0.28, s * 0.68, s * 0.50, 0, 0, Math.PI * 2); c.fill();
    c.fillStyle = b.belly; c.beginPath(); c.ellipse(s * 0.08, s * 0.34, s * 0.35, s * 0.26, 0, 0, Math.PI * 2); c.fill();
    if (panicked) {
      c.strokeStyle = b.belly; c.lineWidth = Math.max(1.5, s * 0.17);
      c.beginPath();
      c.moveTo(-s * 0.42, s * 0.42); c.lineTo(-s * 0.80, s * 0.80); c.moveTo(s * 0.42, s * 0.42); c.lineTo(s * 0.80, s * 0.74);
      c.moveTo(-s * 0.18, s * 0.58); c.lineTo(-s * 0.36, s * 0.98); c.moveTo(s * 0.18, s * 0.58); c.lineTo(s * 0.36, s * 0.98); c.stroke();
    }
    c.fillStyle = b.body; c.beginPath(); c.arc(s * 0.14, -s * 0.26, s * 0.47, 0, Math.PI * 2); c.fill();
    c.beginPath(); c.moveTo(-s * 0.24, -s * 0.52); c.lineTo(-s * 0.34, -s * 1.00); c.lineTo(s * 0.04, -s * 0.66); c.closePath();
    c.moveTo(s * 0.22, -s * 0.66); c.lineTo(s * 0.58, -s * 1.00); c.lineTo(s * 0.53, -s * 0.50); c.closePath(); c.fill();
    c.fillStyle = b.earIn; c.beginPath(); c.moveTo(-s * 0.20, -s * 0.58); c.lineTo(-s * 0.27, -s * 0.86); c.lineTo(-s * 0.03, -s * 0.66); c.closePath();
    c.moveTo(s * 0.28, -s * 0.66); c.lineTo(s * 0.50, -s * 0.86); c.lineTo(s * 0.47, -s * 0.56); c.closePath(); c.fill();
    const eyeR = panicked ? s * 0.13 : s * 0.10;
    c.fillStyle = b.eye; c.beginPath(); c.arc(-s * 0.02, -s * 0.30, eyeR, 0, Math.PI * 2); c.arc(s * 0.30, -s * 0.30, eyeR, 0, Math.PI * 2); c.fill();
    c.fillStyle = '#09070d'; c.beginPath(); c.ellipse(-s * 0.02, -s * 0.30, eyeR * 0.45, eyeR * 0.78, 0, 0, Math.PI * 2); c.ellipse(s * 0.30, -s * 0.30, eyeR * 0.45, eyeR * 0.78, 0, 0, Math.PI * 2); c.fill();
    c.fillStyle = '#fb7185'; c.beginPath(); c.moveTo(s * 0.09, -s * 0.18); c.lineTo(s * 0.19, -s * 0.18); c.lineTo(s * 0.14, -s * 0.12); c.closePath(); c.fill();
    c.restore();
  }

  function render3D() {
    state.camAz += (state.targetAz - state.camAz) * 0.1;
    state.camEl += (state.targetEl - state.camEl) * 0.1;
    state.camDist += (state.targetDist - state.camDist) * 0.1;

    const cosAz = Math.cos(state.camAz), sinAz = Math.sin(state.camAz);
    const cosEl = Math.cos(state.camEl), sinEl = Math.sin(state.camEl);
    const fov = Math.min(W, H) * 0.92;
    const shakeX = (Math.random() - 0.5) * state.shake * 14;
    const shakeY = (Math.random() - 0.5) * state.shake * 14;
    const proj = (x, y, z) => project(x, y, z, cosAz, sinAz, cosEl, sinEl, fov, state.camDist, shakeX, shakeY);
    const heatNorm = Math.min(1, Math.max(0, (state.pressure - 30) / 170 + (state.eruptingTimer > 0 ? 0.35 : 0)));

    const skyGrad = ctx.createLinearGradient(0, 0, 0, H);
    skyGrad.addColorStop(0, '#080610');
    skyGrad.addColorStop(0.48, heatNorm > 0.55 ? '#261326' : '#141124');
    skyGrad.addColorStop(0.82, heatNorm > 0.55 ? '#431a18' : '#1e1930');
    skyGrad.addColorStop(1, heatNorm > 0.55 ? '#2b1214' : '#121524');
    ctx.fillStyle = skyGrad; ctx.fillRect(0, 0, W, H);

    ctx.fillStyle = '#f3ede0';
    for (let i = 0; i < stars.length; i++) {
      const st = stars[i];
      ctx.globalAlpha = st.a * (0.55 + 0.45 * Math.sin(state.time * (1.8 + (i % 5) * 0.5) + i * 2.3)) * (1 - heatNorm * 0.38);
      ctx.fillRect(st.x * W, st.y * H, st.s, st.s);
    }
    ctx.globalAlpha = 1;

    const horizY = H * 0.62;
    ctx.fillStyle = 'rgba(12, 10, 20, 0.55)';
    for (let b = 0; b < 24; b++) { const bh = 10 + ((b * 37) % 28) + (b === 11 ? 26 : 0); ctx.fillRect((b / 24) * W, horizY - bh, W / 24 + 2, bh + 8); }

    const peakP = proj(0, BASE_HEIGHT + 0.08, 0);
    if (peakP) {
      const haloR = Math.max(28, (88 + heatNorm * 165) * (peakP.scale / 120));
      const halo = ctx.createRadialGradient(peakP.x, peakP.y, 4, peakP.x, peakP.y, haloR);
      halo.addColorStop(0, state.vei >= 7 ? 'rgba(216,180,254,0.68)' : `rgba(240,180,76,${0.24 + heatNorm * 0.45})`);
      halo.addColorStop(1, 'rgba(255,60,15,0)');
      ctx.fillStyle = halo; ctx.beginPath(); ctx.arc(peakP.x, peakP.y, haloR, 0, Math.PI * 2); ctx.fill();
    }

    const faces = [];
    const keyLight = { x: 0.46, y: 0.64, z: -0.61 }, fillLight = { x: -0.68, y: 0.25, z: -0.35 }, rimLight = { x: 0, y: 0.92, z: 0.38 };
    const camDir = { x: -sinAz * cosEl, y: sinEl, z: -cosAz * cosEl };
    const mogiBloat = Math.max(0, (state.pressure - 32) / 218) * 0.15;
    const isNull = state.substrate === 'null';
    const cutStart = 0.25, cutEnd = 1.85;

    // Animated Staten Island Bay disc
    const waterPts = [], waterR = MAX_RADIUS * 1.52;
    for (let i = 0; i < SEG_THETA; i++) {
      const th = (i / SEG_THETA) * Math.PI * 2;
      const p = proj(Math.cos(th) * waterR, -0.09, Math.sin(th) * waterR);
      if (p) waterPts.push(p);
    }
    const baseP = proj(0, -0.09, 0);
    if (waterPts.length === SEG_THETA && baseP) {
      ctx.beginPath(); ctx.moveTo(waterPts[0].x, waterPts[0].y);
      for (let i = 1; i < waterPts.length; i++) ctx.lineTo(waterPts[i].x, waterPts[i].y);
      ctx.closePath();
      const wGrad = ctx.createRadialGradient(baseP.x, baseP.y, 12, baseP.x, baseP.y, waterR * baseP.scale * 0.95);
      wGrad.addColorStop(0, isNull ? 'rgba(92,56,148,0.65)' : (heatNorm > 0.5 ? 'rgba(96,48,52,0.68)' : 'rgba(32,74,96,0.66)'));
      wGrad.addColorStop(1, 'rgba(10,22,36,0.34)');
      ctx.fillStyle = wGrad; ctx.fill();
      for (let rp = 0; rp < 3; rp++) {
        const phase = (state.time * 0.32 + rp * 0.33) % 1, rr = 1.45 + phase * (waterR - 1.45);
        ctx.strokeStyle = isNull ? `rgba(183,148,244,${0.26 * (1 - phase)})` : `rgba(111,211,201,${0.26 * (1 - phase)})`;
        ctx.lineWidth = 1.1; ctx.beginPath();
        for (let i = 0; i <= SEG_THETA; i++) {
          const th = (i / SEG_THETA) * Math.PI * 2, p = proj(Math.cos(th) * rr, -0.085, Math.sin(th) * rr);
          if (!p) continue; if (i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y);
        }
        ctx.stroke();
      }
    }

    function pushQuad(v0, v1, v2, v3, fill, stroke) {
      if (!v0.p || !v1.p || !v2.p || !v3.p) return;
      faces.push({ pts: [v0.p, v1.p, v2.p, v3.p], depth: (v0.p.z + v1.p.z + v2.p.z + v3.p.z) * 0.25, fill, stroke: stroke || (state.wireframe ? 'rgba(111,211,201,0.42)' : 'rgba(12,10,18,0.16)') });
    }
    function shadeRGB(baseR, baseG, baseB, v0, v1, v3, outX, outY, outZ, specPow = 0, specStrength = 0) {
      const ux = v1.x - v0.x, uy = v1.y - v0.y, uz = v1.z - v0.z;
      const wx = v3.x - v0.x, wy = v3.y - v0.y, wz = v3.z - v0.z;
      let nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx;
      const nLen = Math.hypot(nx, ny, nz) || 1; nx /= nLen; ny /= nLen; nz /= nLen;
      if (nx * outX + ny * outY + nz * outZ < 0) { nx = -nx; ny = -ny; nz = -nz; }
      const kDot = Math.max(0, nx * keyLight.x + ny * keyLight.y + nz * keyLight.z);
      const fDot = Math.max(0, nx * fillLight.x + ny * fillLight.y + nz * fillLight.z);
      const rDot = Math.max(0, nx * rimLight.x + ny * rimLight.y + nz * rimLight.z);
      let r = baseR * (0.28 + kDot * 0.72) + baseR * fDot * 0.16 + rDot * (26 + heatNorm * 58);
      let g = baseG * (0.28 + kDot * 0.68) + (baseG + 28) * fDot * 0.18 + rDot * (16 + heatNorm * 28);
      let b = baseB * (0.28 + kDot * 0.64) + (baseB + 46) * fDot * 0.20 + rDot * (8 + (state.vei >= 7 ? 42 : 0));
      if (specStrength > 0 && kDot > 0) {
        const hx = keyLight.x + camDir.x, hy = keyLight.y + camDir.y, hz = keyLight.z + camDir.z;
        const spec = Math.pow(Math.max(0, (nx * hx + ny * hy + nz * hz) / (Math.hypot(hx, hy, hz) || 1)), specPow) * specStrength;
        r += spec * 255; g += spec * 240; b += spec * 220;
      }
      return `rgb(${Math.min(255, Math.max(0, Math.round(r)))},${Math.min(255, Math.max(0, Math.round(g)))},${Math.min(255, Math.max(0, Math.round(b)))})`;
    }
    function quadDiffOnly(v0, v1, v3, outX, outY, outZ) {
      const ux = v1.x - v0.x, uy = v1.y - v0.y, uz = v1.z - v0.z, wx = v3.x - v0.x, wy = v3.y - v0.y, wz = v3.z - v0.z;
      let nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx;
      const nLen = Math.hypot(nx, ny, nz) || 1; nx /= nLen; ny /= nLen; nz /= nLen;
      if (nx * outX + ny * outY + nz * outZ < 0) { nx = -nx; ny = -ny; nz = -nz; }
      return Math.max(0.28, Math.min(1.0, 0.34 + 0.66 * Math.max(0, nx * keyLight.x + ny * keyLight.y + nz * keyLight.z)));
    }

    // Suit torso
    const torsoRings = [{ y: -0.06, rx: 1.76, rz: 0.94 }, { y: 0.12, rx: 1.66, rz: 0.88 }, { y: 0.30, rx: 1.50, rz: 0.78 }, { y: 0.46, rx: 1.24, rz: 0.64 }, { y: 0.58, rx: 0.78, rz: 0.48 }, { y: 0.65, rx: 0.46, rz: 0.40 }];
    const torsoGrid = torsoRings.map(ring => Array.from({ length: SEG_THETA }, (_, it) => {
      const th = (it / SEG_THETA) * Math.PI * 2, x = Math.cos(th) * ring.rx, z = Math.sin(th) * ring.rz, y = ring.y + mogiBloat * 0.22;
      return { x, y, z, th, p: proj(x, y, z) };
    }));
    for (let ir = 0; ir < torsoGrid.length - 1; ir++) {
      for (let it = 0; it < SEG_THETA; it++) {
        const itN = (it + 1) % SEG_THETA, v0 = torsoGrid[ir][it], v1 = torsoGrid[ir + 1][it], v2 = torsoGrid[ir + 1][itN], v3 = torsoGrid[ir][itN];
        if (state.cutaway && v0.th >= cutStart && v0.th <= cutEnd) continue;
        const avgX = (v0.x + v1.x + v2.x + v3.x) * 0.25, avgY = (v0.y + v1.y + v2.y + v3.y) * 0.25, avgZ = (v0.z + v1.z + v2.z + v3.z) * 0.25;
        let fill;
        if (state.heatmap) fill = heatColor(samplePDE(avgX, avgZ), quadDiffOnly(v0, v1, v3, avgX, 0.2, avgZ));
        else if (isNull) fill = shadeRGB(84, 70, 122, v0, v1, v3, avgX, 0.2, avgZ, 12, 0.14);
        else {
          const isFront = avgZ < -0.22, vHalf = 0.04 + Math.max(0, Math.min(1, (avgY - 0.04) / 0.56)) * 0.30;
          if (isFront && Math.abs(avgX) < 0.155 && avgY > 0.04 && avgY < 0.58)
            fill = Math.sin(avgY * 55 + avgX * 20) > 0.55 ? shadeRGB(238, 178, 72, v0, v1, v3, avgX, 0.2, avgZ, 18, 0.22) : shadeRGB(178, 36, 46, v0, v1, v3, avgX, 0.2, avgZ, 16, 0.18);
          else if (isFront && Math.abs(avgX) < vHalf && avgY > 0.06) fill = shadeRGB(238, 232, 224, v0, v1, v3, avgX, 0.2, avgZ, 10, 0.10);
          else if (isFront && Math.abs(avgX) < vHalf + 0.16 && avgY > 0.06) fill = shadeRGB(30, 28, 42, v0, v1, v3, avgX, 0.2, avgZ, 24, 0.24);
          else fill = shadeRGB(46, 44, 62, v0, v1, v3, avgX, 0.2, avgZ, 14, 0.12);
        }
        pushQuad(v0, v1, v2, v3, fill);
      }
    }

    // Neck
    const neckRings = [{ y: 0.60, rx: 0.36, rz: 0.34 }, { y: 0.74, rx: 0.33, rz: 0.32 }, { y: 0.88, rx: 0.35, rz: 0.34 }];
    const neckGrid = neckRings.map(ring => Array.from({ length: SEG_THETA }, (_, it) => {
      const th = (it / SEG_THETA) * Math.PI * 2, x = Math.cos(th) * ring.rx, z = Math.sin(th) * ring.rz;
      return { x, y: ring.y, z, th, p: proj(x, ring.y, z) };
    }));
    for (let ir = 0; ir < neckGrid.length - 1; ir++) {
      for (let it = 0; it < SEG_THETA; it++) {
        const itN = (it + 1) % SEG_THETA, v0 = neckGrid[ir][it], v1 = neckGrid[ir + 1][it], v2 = neckGrid[ir + 1][itN], v3 = neckGrid[ir][itN];
        if (state.cutaway && v0.th >= cutStart && v0.th <= cutEnd) continue;
        const avgX = (v0.x + v1.x + v2.x + v3.x) * 0.25, avgZ = (v0.z + v1.z + v2.z + v3.z) * 0.25;
        const fill = state.heatmap ? heatColor(samplePDE(avgX * 1.6, avgZ * 1.6), quadDiffOnly(v0, v1, v3, avgX, 0, avgZ))
          : (isNull ? shadeRGB(118, 102, 158, v0, v1, v3, avgX, 0, avgZ, 12, 0.1)
            : shadeRGB(Math.min(255, 224 + heatNorm * 30), Math.max(98, 170 - heatNorm * 32), Math.max(88, 138 - heatNorm * 30), v0, v1, v3, avgX, 0, avgZ, 8, 0.06));
        pushQuad(v0, v1, v2, v3, fill);
      }
    }

    // Sculpted 3D Head + Pompadour
    const HEAD_CY = 1.35, LAT_STEPS = 20, topPhi = Math.PI * (0.37 - state.calderaDepth * 0.12);
    const headGrid = [];
    for (let il = 0; il <= LAT_STEPS; il++) {
      const phi = -Math.PI * 0.45 + (il / LAT_STEPS) * (topPhi + Math.PI * 0.45);
      const jawTaper = phi < -0.12 ? (0.82 + 0.18 * ((phi + Math.PI * 0.45) / (Math.PI * 0.33))) : 1.0;
      const cheekBoost = Math.exp(-Math.pow((phi + 0.04) / 0.24, 2)) * (0.07 + mogiBloat * 0.68);
      const baseRx = (0.61 * jawTaper + cheekBoost) * Math.cos(phi);
      const baseRz = (0.65 * jawTaper + cheekBoost * 0.65) * Math.cos(phi);
      const baseY = HEAD_CY + 0.67 * Math.sin(phi) + mogiBloat * 0.32;
      const row = [];
      for (let it = 0; it < SEG_THETA; it++) {
        const th = (it / SEG_THETA) * Math.PI * 2;
        let x = Math.cos(th) * baseRx, z = Math.sin(th) * baseRz, y = baseY;
        if (z < -0.25 && phi > 0.02 && phi < 0.22) z += Math.exp(-Math.pow(Math.min(Math.hypot(x + 0.22, y - 1.41), Math.hypot(x - 0.22, y - 1.41)) / 0.13, 2)) * 0.055;
        if (z < -0.25 && phi >= 0.20 && phi <= 0.34 && Math.abs(x) < 0.38) z -= 0.032 * Math.cos((x / 0.38) * Math.PI * 0.5);
        const hairBlend = isNull ? 0 : Math.max(Math.max(0, Math.min(1, (y - 1.56) / 0.14)), (z >= -0.14 ? Math.max(0, Math.min(1, (y - 1.20) / 0.14)) : 0));
        if (hairBlend > 0) {
          const wave = hairBlend * (0.048 + 0.018 * Math.sin(th * 9 + phi * 6) + (y > 1.68 && z < 0 ? 0.045 : 0));
          x *= (1 + wave); z *= (1 + wave);
          if (il >= LAT_STEPS - 2) y += 0.022 * Math.sin(th * 8);
        }
        if (il >= LAT_STEPS - 2 && state.calderaDepth > 0) { const f = 1 + state.calderaDepth * 0.16; x *= f; z *= f; }
        row.push({ x, y, z, th, phi, p: proj(x, y, z) });
      }
      headGrid.push(row);
    }

    for (let il = 0; il < LAT_STEPS; il++) {
      for (let it = 0; it < SEG_THETA; it++) {
        const itN = (it + 1) % SEG_THETA, v0 = headGrid[il][it], v1 = headGrid[il + 1][it], v2 = headGrid[il + 1][itN], v3 = headGrid[il][itN];
        if (state.cutaway && v0.th >= cutStart && v0.th <= cutEnd) continue;
        const avgX = (v0.x + v1.x + v2.x + v3.x) * 0.25, avgY = (v0.y + v1.y + v2.y + v3.y) * 0.25, avgZ = (v0.z + v1.z + v2.z + v3.z) * 0.25;
        let fill;
        if (state.heatmap) fill = heatColor(samplePDE(avgX * 1.8, avgZ * 1.8), quadDiffOnly(v0, v1, v3, avgX, avgY - HEAD_CY, avgZ));
        else if (isNull) fill = shadeRGB(il >= LAT_STEPS - 2 ? 172 : 132, il >= LAT_STEPS - 2 ? 130 : 114, il >= LAT_STEPS - 2 ? 236 : 172, v0, v1, v3, avgX, avgY - HEAD_CY, avgZ, 16, 0.18);
        else {
          const isFront = avgZ < -0.14;
          const isHair = avgY > 1.63 || (!isFront && avgY > 1.24) || (Math.abs(avgX) > 0.45 && avgY > 1.38) || (Math.abs(avgX) > 0.43 && avgZ < 0.08 && avgZ > -0.34 && avgY > 1.08 && avgY <= 1.44);
          const isGoatee = isFront && ((avgY < 1.06 && Math.abs(avgX) < 0.34) || (avgY >= 1.06 && avgY < 1.15 && Math.abs(avgX) < 0.22));
          if (isHair) fill = shadeRGB(46, 33, 28, v0, v1, v3, avgX, avgY - HEAD_CY, avgZ, 28, 0.28);
          else if (isGoatee) fill = shadeRGB(62, 44, 35, v0, v1, v3, avgX, avgY - HEAD_CY, avgZ, 10, 0.06);
          else {
            const blush = isFront ? Math.exp(-Math.pow(Math.min(Math.hypot(avgX + 0.28, avgY - 1.25), Math.hypot(avgX - 0.28, avgY - 1.25)) / 0.18, 2)) * (0.28 + heatNorm * 0.72) : 0;
            fill = shadeRGB(Math.min(255, 238 + heatNorm * 28 + blush * 28), Math.max(96, 188 - heatNorm * 38 - blush * 36), Math.max(86, 154 - heatNorm * 38 - blush * 34), v0, v1, v3, avgX, avgY - HEAD_CY, avgZ, 16, 0.09);
          }
        }
        pushQuad(v0, v1, v2, v3, fill);
      }
    }

    // Crown Crater Pit
    const topRow = headGrid[LAT_STEPS], centerPitP = proj(0, topRow[0].y - 0.14, 0);
    if (centerPitP) {
      for (let it = 0; it < SEG_THETA; it++) {
        const vA = topRow[it], vB = topRow[(it + 1) % SEG_THETA];
        if (!vA.p || !vB.p || (state.cutaway && vA.th >= cutStart && vA.th <= cutEnd)) continue;
        const glow = 0.55 + 0.45 * Math.sin(state.time * 5.5 + it * 0.6);
        faces.push({ pts: [vA.p, vB.p, centerPitP, centerPitP], depth: (vA.p.z + vB.p.z + centerPitP.z) / 3, fill: `rgb(${Math.round(165 + 88 * glow * Math.min(1, 0.4 + heatNorm))},${Math.round(58 + 102 * glow * heatNorm)},${Math.round(38 + (state.vei >= 7 ? 68 : 0))})`, stroke: 'rgba(240,180,76,0.22)' });
      }
    }

    // Nose & Ears (Prince Herb studs)
    const noseTip = proj(0, 1.24, -0.83), noseTop = proj(0, 1.39, -0.63), noseL = proj(-0.11, 1.21, -0.63), noseR = proj(0.11, 1.21, -0.63), noseBot = proj(0, 1.18, -0.65);
    const noseTone = isNull ? 'rgb(126,110,168)' : `rgb(${Math.min(255, Math.round((238 + heatNorm * 28) * 0.92))},${Math.round((180 - heatNorm * 36) * 0.92)},${Math.round((146 - heatNorm * 36) * 0.92)})`;
    const noseShade = isNull ? 'rgb(98,86,138)' : `rgb(${Math.min(255, Math.round((216 + heatNorm * 28) * 0.72))},${Math.round((156 - heatNorm * 34) * 0.72)},${Math.round((124 - heatNorm * 34) * 0.72)})`;
    if (noseTip && noseTop && noseL && noseR && noseBot) {
      faces.push({ pts: [noseTop, noseL, noseTip, noseTip], depth: (noseTop.z + noseL.z + noseTip.z) / 3, fill: noseTone, stroke: 'rgba(0,0,0,0.14)' });
      faces.push({ pts: [noseTop, noseTip, noseR, noseR], depth: (noseTop.z + noseR.z + noseTip.z) / 3, fill: noseTone, stroke: 'rgba(0,0,0,0.14)' });
      faces.push({ pts: [noseL, noseBot, noseR, noseTip], depth: (noseL.z + noseBot.z + noseR.z + noseTip.z) / 4, fill: noseShade, stroke: 'rgba(0,0,0,0.20)' });
    }
    [-1, 1].forEach(side => {
      const earX = side * (0.64 + mogiBloat * 0.35), earP = proj(earX, 1.32, -0.02), studP = proj(earX * 1.06, 1.21, -0.04);
      if (earP) faces.push({ type: 'ear', p: earP, studP, r: Math.max(4.5, 0.115 * earP.scale), fill: noseTone, depth: earP.z });
    });

    if (state.cutaway) {
      const chamberP = proj(0, 0.42, 0), throatTop = proj(0, 0.70 + Math.min(1, state.pressure / 160) * (BASE_HEIGHT - 0.85), 0);
      if (chamberP && throatTop) faces.push({ type: 'magmaCore', chamberP, throatTop, chamberR: (0.36 + (state.pressure / 250) * 0.28) * chamberP.scale, depth: chamberP.z - 0.18 });
    }

    faces.sort((a, b) => b.depth - a.depth);
    for (let i = 0; i < faces.length; i++) {
      const f = faces[i];
      if (f.type === 'ear') {
        ctx.save(); ctx.fillStyle = f.fill; ctx.beginPath(); ctx.ellipse(f.p.x, f.p.y, f.r * 0.65, f.r * 1.18, 0, 0, Math.PI * 2); ctx.fill();
        if (f.studP) { ctx.fillStyle = state.vei >= 7 ? '#e9d5ff' : '#fde047'; ctx.beginPath(); ctx.arc(f.studP.x, f.studP.y, Math.max(2.2, f.r * 0.28), 0, Math.PI * 2); ctx.fill(); }
        ctx.restore();
      } else if (f.type === 'magmaCore') {
        ctx.save(); ctx.strokeStyle = '#f0b44c'; ctx.lineWidth = Math.max(8, f.chamberR * 0.36); ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(f.chamberP.x, f.chamberP.y); ctx.lineTo(f.throatTop.x, f.throatTop.y); ctx.stroke();
        const rad = Math.max(14, f.chamberR * (1 + Math.sin(state.time * 6) * 0.05));
        const grad = ctx.createRadialGradient(f.chamberP.x, f.chamberP.y, rad * 0.1, f.chamberP.x, f.chamberP.y, rad);
        grad.addColorStop(0, '#fef08a'); grad.addColorStop(0.5, '#ea7a2a'); grad.addColorStop(1, 'rgba(120,42,82,0.85)');
        ctx.fillStyle = grad; ctx.beginPath(); ctx.arc(f.chamberP.x, f.chamberP.y, rad, 0, Math.PI * 2); ctx.fill(); ctx.restore();
        drawCatSprite(ctx, f.chamberP.x - rad * 0.32, f.chamberP.y + rad * 0.1, Math.max(6, rad * 0.34), -0.2, 0, true);
        drawCatSprite(ctx, f.chamberP.x + rad * 0.30, f.chamberP.y - rad * 0.08, Math.max(6, rad * 0.32), 0.25, 1, true);
      } else {
        ctx.beginPath(); ctx.moveTo(f.pts[0].x, f.pts[0].y); ctx.lineTo(f.pts[1].x, f.pts[1].y); ctx.lineTo(f.pts[2].x, f.pts[2].y); ctx.lineTo(f.pts[3].x, f.pts[3].y); ctx.closePath();
        ctx.fillStyle = f.fill; ctx.fill(); ctx.strokeStyle = f.stroke; ctx.lineWidth = state.wireframe ? 0.85 : 0.35; ctx.stroke();
      }
    }

    // Expressive Face
    const headCenterP = proj(0, HEAD_CY, 0), faceFrontP = proj(0, HEAD_CY, -0.68);
    if (headCenterP && faceFrontP && faceFrontP.z < headCenterP.z - 0.04) {
      const panicOpen = Math.min(1, heatNorm * 1.15 + (state.eruptingTimer > 0 ? 0.4 : 0));
      [-1, 1].forEach(side => {
        const eP = proj(side * 0.22, 1.41, -0.59), bIn = proj(side * 0.09, 1.51 + panicOpen * 0.04, -0.61), bOut = proj(side * 0.34, 1.54 - panicOpen * 0.03, -0.57);
        if (eP) {
          const er = Math.max(4.8, 0.078 * eP.scale);
          ctx.fillStyle = isNull ? '#d8b4fe' : '#fcfbf8'; ctx.strokeStyle = '#1b141a'; ctx.lineWidth = 1.3;
          ctx.beginPath(); ctx.ellipse(eP.x, eP.y, er * 1.12, er * (0.78 + panicOpen * 0.35), 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
          const px = eP.x + Math.sin(state.time * 13) * heatNorm * 0.014 * eP.scale;
          const py = eP.y - (0.015 + panicOpen * 0.018) * eP.scale;
          ctx.fillStyle = isNull ? '#2e1065' : '#3a2214'; ctx.beginPath(); ctx.arc(px, py, er * (0.54 - panicOpen * 0.12), 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#09070d'; ctx.beginPath(); ctx.arc(px, py, er * 0.26, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(px - er * 0.16, py - er * 0.18, Math.max(1.2, er * 0.15), 0, Math.PI * 2); ctx.fill();
        }
        if (bIn && bOut) {
          ctx.strokeStyle = isNull ? '#4c1d95' : '#221610'; ctx.lineWidth = Math.max(3, 0.042 * bIn.scale); ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(bIn.x, bIn.y); ctx.lineTo(bOut.x, bOut.y); ctx.stroke();
        }
      });
      const mP = proj(0, 1.07, -0.60);
      if (mP) {
        const mr = Math.max(5.5, 0.095 * mP.scale);
        if (panicOpen > 0.30 || state.eruptingTimer > 0) {
          const openH = mr * (0.48 + panicOpen * 0.68);
          ctx.fillStyle = '#2d0a12'; ctx.beginPath(); ctx.ellipse(mP.x, mP.y, mr * (0.88 + panicOpen * 0.35), openH, 0, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#be123c'; ctx.beginPath(); ctx.ellipse(mP.x, mP.y + openH * 0.45, mr * 0.55, openH * 0.36, 0, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#f8fafc'; ctx.fillRect(mP.x - mr * 0.56, mP.y - openH * 0.78, mr * 1.12, Math.max(2.2, mr * 0.25));
        } else {
          ctx.strokeStyle = '#3b1d1c'; ctx.lineWidth = Math.max(2.2, mr * 0.22); ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(mP.x - mr * 0.85, mP.y + mr * 0.15); ctx.quadraticCurveTo(mP.x, mP.y - mr * 0.22, mP.x + mr * 0.85, mP.y + mr * 0.15); ctx.stroke();
        }
      }
    }

    // Crown Cats, Perched Cats, Shockwaves, Plumes, Lightning, Tumbling Cats, Floaters
    for (let cIdx = 0; cIdx < 8; cIdx++) {
      const ang = (cIdx / 8) * Math.PI * 2 + state.time * 0.35, radC = cIdx % 2 === 0 ? 0.26 : 0.12;
      const cp = proj(Math.cos(ang) * radC, BASE_HEIGHT - 0.02 + Math.sin(state.time * 4.5 + cIdx * 1.7) * (0.04 + heatNorm * 0.08), Math.sin(ang) * radC);
      if (cp) drawCatSprite(ctx, cp.x, cp.y, Math.max(6.5, (0.098 + (cIdx % 3) * 0.012) * cp.scale), Math.sin(state.time * 3 + cIdx) * 0.18, cIdx % 4, state.eruptingTimer > 0 || state.pressure > 110);
    }
    lavaDeposits.forEach((d, i) => {
      const p = proj(d.x, d.y + 0.04, d.z);
      if (p) { ctx.save(); ctx.globalAlpha = Math.max(0.35, Math.min(1, d.heat + 0.25)); drawCatSprite(ctx, p.x, p.y, Math.max(6.5, 0.092 * p.scale), 0, d.breed || (i % 4), false); ctx.restore(); }
    });
    shockwaves.forEach(sw => {
      ctx.save(); ctx.strokeStyle = sw.color; ctx.globalAlpha = Math.max(0, sw.life); ctx.lineWidth = 2.5; ctx.beginPath();
      let started = false;
      for (let s = 0; s <= 32; s++) {
        const a = (s / 32) * Math.PI * 2, p = proj(Math.cos(a) * sw.r, sw.y, Math.sin(a) * sw.r);
        if (!p) continue; if (!started) { ctx.moveTo(p.x, p.y); started = true; } else ctx.lineTo(p.x, p.y);
      }
      ctx.stroke(); ctx.restore();
    });
    plumes.forEach(pl => {
      const p = proj(pl.x, pl.y, pl.z); if (!p) return;
      const alpha = Math.max(0, (pl.life / pl.maxLife) * 0.44), rad = Math.max(4, pl.radius * p.scale);
      const g = ctx.createRadialGradient(p.x, p.y, rad * 0.1, p.x, p.y, rad);
      g.addColorStop(0, pl.isPrinceHerb ? `rgba(183,148,244,${alpha})` : `rgba(222,208,196,${alpha})`);
      g.addColorStop(1, 'rgba(20,18,26,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p.x, p.y, rad, 0, Math.PI * 2); ctx.fill();
    });
    if (state.eruptingTimer > 0 && state.vei >= 5 && Math.random() < 0.22 && peakP) {
      ctx.save(); ctx.strokeStyle = state.vei >= 7 ? '#e9d5ff' : '#fef08a'; ctx.lineWidth = 2; ctx.beginPath();
      let lx = peakP.x + (Math.random() - 0.5) * 40, ly = peakP.y - 10; ctx.moveTo(lx, ly);
      for (let seg = 0; seg < 5; seg++) { lx += (Math.random() - 0.5) * 46; ly -= 18 + Math.random() * 22; ctx.lineTo(lx, ly); }
      ctx.stroke(); ctx.restore();
    }
    bombs.forEach(b => {
      const breed = CAT_BREEDS[(b.breed || 0) % CAT_BREEDS.length];
      if (b.trail && b.trail.length > 1) {
        ctx.save(); ctx.strokeStyle = breed.trail; ctx.lineWidth = 2.2; ctx.beginPath();
        let st = false;
        b.trail.forEach(pt => { const tp = proj(pt.x, pt.y, pt.z); if (tp) { if (!st) { ctx.moveTo(tp.x, tp.y); st = true; } else ctx.lineTo(tp.x, tp.y); } });
        ctx.stroke(); ctx.restore();
      }
      const p = proj(b.x, b.y, b.z);
      if (p) drawCatSprite(ctx, p.x, p.y, Math.max(6.8, (b.size * p.scale) / 94), b.rot || 0, b.breed || 0, true);
    });
    floaters.forEach(fl => {
      const p = proj(fl.x, fl.y, fl.z); if (!p) return;
      ctx.save(); ctx.globalAlpha = Math.max(0, fl.life / fl.maxLife); ctx.font = 'bold 13px system-ui, sans-serif';
      ctx.textAlign = 'center'; ctx.fillStyle = fl.color; ctx.fillText(`${fl.emoji} ${fl.label}`, p.x, p.y); ctx.restore();
    });
  }

  function renderScope() {
    const sw = seismoCanvas.width, sh = seismoCanvas.height;
    sCtx.fillStyle = '#0d0b12'; sCtx.fillRect(0, 0, sw, sh);
    if (state.scopeMode === 'seismo') {
      sCtx.strokeStyle = 'rgba(111,211,201,0.16)'; sCtx.beginPath(); sCtx.moveTo(0, sh * 0.5); sCtx.lineTo(sw, sh * 0.5); sCtx.stroke();
      sCtx.strokeStyle = state.richter >= 5 ? '#f43f5e' : (state.richter >= 3 ? '#f0b44c' : '#6fd3c9');
      sCtx.lineWidth = 1.5; sCtx.beginPath();
      for (let i = 0; i < state.seismoBuf.length; i++) {
        const x = (i / (state.seismoBuf.length - 1)) * sw, y = sh * 0.5 - state.seismoBuf[i] * (sh * 0.44);
        if (i === 0) sCtx.moveTo(x, y); else sCtx.lineTo(x, y);
      }
      sCtx.stroke();
    } else {
      sCtx.strokeStyle = 'rgba(240,180,76,0.18)'; sCtx.beginPath(); sCtx.moveTo(0, sh * 0.5); sCtx.lineTo(sw, sh * 0.5); sCtx.stroke();
      if (state.phaseTrail.length > 1) {
        sCtx.strokeStyle = '#f0b44c'; sCtx.lineWidth = 1.5; sCtx.beginPath();
        state.phaseTrail.forEach((pt, i) => {
          const x = Math.max(2, Math.min(sw - 2, (pt.p / 250) * sw)), y = Math.max(3, Math.min(sh - 3, sh * 0.5 - (pt.dp / 45) * (sh * 0.44)));
          if (i === 0) sCtx.moveTo(x, y); else sCtx.lineTo(x, y);
        });
        sCtx.stroke();
      }
    }
  }

  function updatePhysics(dt) {
    state.time += dt; state.prevPressure = state.pressure;
    if (state.autoOrbit) state.targetAz += dt * 0.22;
    state.fractureStress = Math.round(152 + (state.viscosity - 60) * 1.6);
    state.gasFraction = Math.min(0.95, Math.max(0.05, 0.08 + (state.pressure / 260) * 0.55 + ((state.temperature - 700) / 600) * 0.28));
    state.conduitFlow = Math.max(0.05, (state.pressure * 0.085) / Math.pow(1.14, state.viscosity - 52));
    const dareInflux = state.dareRate * (state.mode === 'survival' ? 3.8 : 1.7);
    const passiveVent = state.eruptingTimer > 0 ? 11.5 : (1.2 + state.conduitFlow * 0.25);
    state.pressure = Math.max(10, Math.min(250, state.pressure + (dareInflux - passiveVent) * dt));
    state.temperature += ((760 + (state.pressure / 250) * 460) - state.temperature) * 0.25 * dt;
    state.pdePeak = stepPDE(dt, state.temperature);

    if (state.pressure < 70 && state.eruptingTimer <= 0) state.stability = Math.min(100, state.stability + 2.2 * dt);
    else if (state.pressure > 130) state.stability = Math.max(0, state.stability - 1.6 * state.shear * dt);
    if (state.pressure >= state.fractureStress && state.eruptingTimer <= 0.3) triggerEruption(null, 'Chamber Overpressure > Fracture σ');
    if (state.stability <= 0.5 && state.eruptingTimer <= 0.2) { state.stability = 25; triggerEruption(1.35, 'Flatfoot Flank Collapse'); }

    if (state.eruptingTimer > 0) state.eruptingTimer = Math.max(0, state.eruptingTimer - dt);
    state.shake = Math.max(0, state.shake - dt * 0.7);
    state.richter += ((0.25 + (state.pressure / 250) * 3.6 + (100 - state.stability) * 0.025) - state.richter) * 2.2 * dt;
    for (let i = 0; i < state.seismoBuf.length - 1; i++) state.seismoBuf[i] = state.seismoBuf[i + 1];
    state.seismoBuf[state.seismoBuf.length - 1] = (Math.random() * 2 - 1) * Math.min(1, (state.richter / 8.5) + state.shake * 0.45);
    state.dpdt += (((state.pressure - state.prevPressure) / Math.max(0.001, dt)) - state.dpdt) * 0.25;
    state.phaseTrail.push({ p: state.pressure, dp: state.dpdt });
    if (state.phaseTrail.length > 140) state.phaseTrail.shift();
    AudioEngine.setRumble(Math.min(1, (state.pressure / 210) + (state.eruptingTimer > 0 ? 0.35 : 0)));

    if (state.mode === 'survival' && !state.survivalEnded) {
      state.survivalLeft = Math.max(0, state.survivalLeft - dt);
      ui.survivalTimer.textContent = `${state.survivalLeft.toFixed(1)}s`;
      state.nextWaveIn -= dt;
      if (state.nextWaveIn <= 0) {
        const w = SURVIVAL_WAVES[Math.floor(Math.random() * SURVIVAL_WAVES.length)];
        ui.survivalWave.textContent = state.substrate === 'null' ? 'Null Control Wave!' : w.text;
        fireTrigger(w.key); state.nextWaveIn = 3.2 + Math.random() * 2.4;
      }
      if (state.survivalLeft <= 0) endSurvival(true);
    }

    ['orange', 'goldfish'].forEach(k => {
      if (state.cooldowns[k] > 0) state.cooldowns[k] = Math.max(0, state.cooldowns[k] - dt);
      const btn = document.querySelector(`.trigger-btn[data-trigger="${k}"]`);
      if (btn) {
        const ov = btn.querySelector('.cd-overlay');
        if (state.mode === 'survival' && state.cooldowns[k] > 0) { btn.classList.add('on-cd'); ov.textContent = `${state.cooldowns[k].toFixed(1)}s`; }
        else btn.classList.remove('on-cd');
      }
    });

    const gScaled = state.gravity * 0.32;
    for (let i = bombs.length - 1; i >= 0; i--) {
      const b = bombs[i]; b.vy -= gScaled * dt; b.vx *= (1 - 0.14 * dt); b.vz *= (1 - 0.14 * dt);
      b.trail.push({ x: b.x, y: b.y, z: b.z }); if (b.trail.length > 6) b.trail.shift();
      b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt; b.rot += b.rotSpeed * dt; b.life -= dt;
      const r = Math.hypot(b.x, b.z), ty = volcanoHeight(r);
      if (b.y <= ty && b.vy < 0) {
        b.y = ty + 0.03;
        if (b.bounces === 0 && r < MAX_RADIUS && lavaDeposits.length < 48) { lavaDeposits.push({ x: b.x, y: ty + 0.04, z: b.z, heat: 1.0, breed: b.breed }); injectPDEHotspot(b.x, b.z, 90); }
        if (b.bounces < 2) { b.vy = -b.vy * 0.38; b.vx *= 0.65; b.vz *= 0.65; b.bounces++; } else { b.vy = 0; b.vx *= 0.4; b.vz *= 0.4; }
      }
      if (b.life <= 0) bombs.splice(i, 1);
    }
    for (let i = lavaDeposits.length - 1; i >= 0; i--) { lavaDeposits[i].heat -= dt * 0.08; if (lavaDeposits[i].heat <= 0) lavaDeposits.splice(i, 1); }
    for (let i = plumes.length - 1; i >= 0; i--) { const pl = plumes[i]; pl.x += pl.vx * dt; pl.y += pl.vy * dt; pl.z += pl.vz * dt; pl.radius += 0.14 * dt; pl.life -= dt; if (pl.life <= 0) plumes.splice(i, 1); }
    for (let i = shockwaves.length - 1; i >= 0; i--) { const sw = shockwaves[i]; sw.r += (sw.maxR - sw.r) * 3.8 * dt; sw.life -= dt * 1.25; if (sw.life <= 0) shockwaves.splice(i, 1); }
    for (let i = floaters.length - 1; i >= 0; i--) { const fl = floaters[i]; fl.y += fl.vy * dt; fl.life -= dt; if (fl.life <= 0) floaters.splice(i, 1); }
  }

  function tritSpan(v, lo, hi) { return v < lo ? '<span class="t-neg">−</span>' : (v > hi ? '<span class="t-pos">+</span>' : '<span class="t-zero">0</span>'); }
  function updateUI() {
    const pPct = Math.min(100, (state.pressure / 250) * 100);
    const tPct = Math.min(100, ((state.temperature - 700) / 580) * 100);
    const sPct = Math.max(0, Math.min(100, state.stability));
    ui.valPressure.textContent = `${Math.round(state.pressure)} MPa`; ui.barPressure.style.width = `${pPct}%`; ui.barPressure.style.background = pPct > 70 ? '#f43f5e' : (pPct > 45 ? '#f0b44c' : '#6fd3c9');
    ui.valTemp.textContent = `${Math.round(state.temperature)} °C`; ui.barTemp.style.width = `${tPct}%`; ui.barTemp.style.background = tPct > 65 ? '#ff5a1f' : '#f0b44c';
    ui.valStability.textContent = `${Math.round(state.stability)} %`; ui.barStability.style.width = `${sPct}%`; ui.barStability.style.background = sPct < 35 ? '#f43f5e' : (sPct < 65 ? '#f0b44c' : '#4ade80');
    ui.valEruptions.textContent = String(state.eruptions); ui.barEruptions.style.width = `${Math.min(100, state.eruptions * 12)}%`; ui.barEruptions.style.background = '#b794f4';
    ui.scoreReadout.textContent = String(state.score);
    ui.hudGas.textContent = `${Math.round(state.gasFraction * 100)}%`;
    ui.hudFlow.textContent = `${state.conduitFlow.toFixed(1)} m³/s`;
    ui.hudFrac.textContent = `${state.fractureStress} MPa`;
    ui.hudPde.textContent = `${Math.round(state.pdePeak)} °C`;
    ui.richterReadout.textContent = `M ${state.richter.toFixed(1)}`;
    ui.tritWord.innerHTML = tritSpan(state.pressure, 55, 115) + tritSpan(state.temperature, 840, 1020) + tritSpan(state.stability, 45, 80) + tritSpan(state.gasFraction, 0.25, 0.55) + tritSpan(state.conduitFlow, 0.6, 2.2);
    ui.tblProbReadout.textContent = `P(Loser): ${Math.min(99, Math.max(4, Math.round(14 + pPct * 0.68 + (100 - sPct) * 0.25)))}%`;
    const dispVei = state.eruptingTimer > 0 ? state.vei : Math.min(6, Math.floor(state.pressure / 36));
    ui.veiPill.textContent = `VEI-${dispVei}`;
    ui.veiPill.style.color = dispVei >= 7 ? '#b794f4' : (dispVei >= 5 ? '#f43f5e' : (dispVei >= 3 ? '#f0b44c' : '#4ade80'));
    ui.statusLabel.textContent = dispVei >= 7 ? 'PRINCE HERB SUPER-ERUPTION' : (dispVei >= 5 ? 'PLINIAN CAT BLAST' : (dispVei >= 3 ? 'HIGH ANXIETY' : 'DORMANT (MILDLY ANXIOUS)'));
  }

  // Controls & Orbit
  let dragging = false, dragDist = 0, lastX = 0, lastY = 0;
  canvas.addEventListener('pointerdown', e => { dragging = true; dragDist = 0; lastX = e.clientX; lastY = e.clientY; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => {
    if (!dragging) return;
    const dx = e.clientX - lastX, dy = e.clientY - lastY;
    dragDist += Math.hypot(dx, dy); lastX = e.clientX; lastY = e.clientY;
    state.autoOrbit = false; ui.btnAutoOrbit.classList.remove('active');
    state.targetAz -= dx * 0.008; state.targetEl = Math.max(0.12, Math.min(1.25, state.targetEl + dy * 0.007));
  });
  canvas.addEventListener('pointerup', e => {
    dragging = false;
    if (dragDist < 6) {
      const rect = canvas.getBoundingClientRect();
      injectPDEHotspot(((e.clientX - rect.left) / rect.width - 0.5) * 2.2, ((e.clientY - rect.top) / rect.height - 0.55) * 2.2, state.heatmap ? 350 : -140);
      state.pressure = Math.max(12, state.pressure - 10);
      spawnFloater('📡', state.heatmap ? 'PDE HEAT +350°C' : 'VENT -10 MPa', '#6fd3c9');
      AudioEngine.playPing('cool');
    }
    try { canvas.releasePointerCapture(e.pointerId); } catch (_) {}
  });
  canvas.addEventListener('wheel', e => { e.preventDefault(); state.targetDist = Math.max(3.1, Math.min(8.6, state.targetDist + e.deltaY * 0.003)); }, { passive: false });

  ui.btnSandbox.addEventListener('click', () => startMode('sandbox'));
  ui.btnSurvival.addEventListener('click', () => startMode('survival'));
  ui.btnSubSal.addEventListener('click', () => setSubstrate('sal'));
  ui.btnSubNull.addEventListener('click', () => setSubstrate('null'));
  ui.btnOpenAudit.addEventListener('click', () => { switchTab('audit'); runEngineAudit(true); });
  ui.btnHudAudit.addEventListener('click', () => { switchTab('audit'); runEngineAudit(false); });
  ui.btnRunAudit.addEventListener('click', () => runEngineAudit(true));
  ui.btnCopyReceipt.addEventListener('click', copyAuditReceipt);
  ui.btnHeatmap.addEventListener('click', () => { state.heatmap = !state.heatmap; ui.btnHeatmap.classList.toggle('active-toggle', state.heatmap); });
  ui.btnCutaway.addEventListener('click', () => { state.cutaway = !state.cutaway; ui.btnCutaway.classList.toggle('active-toggle', state.cutaway); if (state.cutaway) { state.targetAz = 1.05; state.targetEl = 0.36; state.autoOrbit = false; ui.btnAutoOrbit.classList.remove('active'); } });
  ui.btnWireframe.addEventListener('click', () => { state.wireframe = !state.wireframe; ui.btnWireframe.classList.toggle('active-toggle', state.wireframe); });
  ui.btnAudio.addEventListener('click', () => { const on = AudioEngine.toggle(); ui.btnAudio.textContent = on ? '🔊 Sound On' : '🔇 Sound Off'; ui.btnAudio.classList.toggle('active-toggle', on); });
  ui.btnAutoOrbit.addEventListener('click', () => { state.autoOrbit = !state.autoOrbit; ui.btnAutoOrbit.classList.toggle('active', state.autoOrbit); });
  ui.btnScopeMode.addEventListener('click', () => {
    state.scopeMode = state.scopeMode === 'seismo' ? 'phase' : 'seismo';
    ui.scopeTitle.textContent = state.scopeMode === 'seismo' ? 'SEISMOGRAPH (FLATFOOT)' : 'PHASE PORTRAIT (P vs dP/dt)';
    ui.btnScopeMode.textContent = state.scopeMode === 'seismo' ? 'Phase' : 'Seismo';
  });
  document.querySelectorAll('.cam-btn[data-cam]').forEach(btn => btn.addEventListener('click', () => {
    document.querySelectorAll('.cam-btn[data-cam]').forEach(b => b.classList.remove('active')); btn.classList.add('active');
    const pr = btn.dataset.cam;
    if (pr === 'overview') { state.targetAz = 0.24; state.targetEl = 0.22; state.targetDist = 5.0; }
    else if (pr === 'crater') { state.targetEl = 0.88; state.targetDist = 3.4; }
    else if (pr === 'cutaway') { state.cutaway = true; ui.btnCutaway.classList.add('active-toggle'); state.targetAz = 0.92; state.targetEl = 0.26; state.targetDist = 4.5; state.autoOrbit = false; ui.btnAutoOrbit.classList.remove('active'); }
    else if (pr === 'fault') { state.targetEl = 0.12; state.targetDist = 4.8; }
  }));
  document.querySelectorAll('.trigger-btn').forEach(btn => btn.addEventListener('click', () => fireTrigger(btn.dataset.trigger)));
  document.getElementById('btnForceErupt').addEventListener('click', () => triggerEruption(Math.max(0.85, state.pressure / 135), 'Manual Detonation'));
  document.getElementById('btnReset').addEventListener('click', () => state.mode === 'survival' ? startMode('survival') : resetSimulation(true));
  document.getElementById('btnAlertRestart').addEventListener('click', () => startMode('survival'));
  ui.slViscosity.addEventListener('input', e => { state.viscosity = Number(e.target.value); ui.lblViscosity.textContent = `${state.viscosity}%`; });
  ui.slShear.addEventListener('input', e => { state.shear = Number(e.target.value); ui.lblShear.textContent = `${state.shear.toFixed(1)}×`; });
  ui.slDareRate.addEventListener('input', e => { state.dareRate = Number(e.target.value); ui.lblDareRate.textContent = `${state.dareRate.toFixed(1)}×`; });
  ui.slGravity.addEventListener('input', e => { state.gravity = Number(e.target.value); ui.lblGravity.textContent = `${state.gravity.toFixed(1)} m/s²`; });
  document.querySelectorAll('.tab-btn').forEach(btn => btn.addEventListener('click', () => switchTab(btn.dataset.tab)));

  let lastTime = 0;
  function frame(now) {
    if (!lastTime) lastTime = now;
    const dt = Math.min(0.05, (now - lastTime) / 1000);
    lastTime = now;
    updatePhysics(dt);
    render3D();
    renderScope();
    updateUI();
    requestAnimationFrame(frame);
  }

  window.addEventListener('resize', () => { resizeCanvas(); render3D(); });
  window.addEventListener('load', () => {
    initAuditedPanels();
    resizeCanvas();
    runEngineAudit(false);
    addLog('Phase 2 online: Audited Magma (__BOOM_FMT__) × 3D Vulcano & Ash Audit.', 'cool');
    requestAnimationFrame(frame);
  });
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    build_eruption_html()
    print(f"ERUPTION PHASE 2 COMPLETE: wrote {ERUPTION_HTML_FILE.name}")
