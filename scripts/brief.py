"""Make a compact offline results brief from the recorded observations."""

import json
from pathlib import Path
from statistics import mean

import lab

DEST = lab.ROOT / "docs/synthesis/brief.html"


def chart(results, phase, title):
    episodes = results[phase]["QC-03"]["episodes"]
    groups = []
    for key, name in (("all", "All episodes"), ("tight", "Tight"), ("fast", "Fast"),
                      ("deferred", "Deferred")):
        rows = [r for r in episodes if key == "all" or r["condition"] == key]
        x, y = [100 * mean(r[arm] for r in rows) for arm in ("blind", "aware")]
        groups.append(f'<tr><th>{name}<small>n = {len(rows)}</small></th>'
                      f'<td><b style="width:{2*x:.3f}%"></b>{x:.2f}%</td>'
                      f'<td><b style="width:{2*y:.3f}%"></b>{y:.2f}%</td>'
                      f'<td>{y-x:+.2f}</td></tr>')
    stat = results[phase]["evaluation"]["network"]
    low, high = stat["ci95"]
    return f"""<section id="{phase}"><h2>{title}</h2>
    <p>Mean demand served by deadline. Each bar spans a scale of 0–50%.</p>
    <table><thead><tr><th>Link</th><th>Blind</th><th>Aware</th><th>Δ pp</th></tr></thead>
    <tbody>{''.join(groups)}</tbody></table>
    <p>Paired difference <strong>{stat['mean']*100:+.2f} pp</strong>
    · 95% interval {low*100:.2f} to {high*100:.2f} pp · Holm p = {stat['p_holm']:.4f}</p>
    </section>"""


def render():
    results = lab.verify()
    optics = lab.read(lab.PATHS["QP-02"] / "docs/results/optics-v2/crossover.json")
    rows = (r for r in optics["result"] if (r["angle"], r["eta"], r["rho"]) == (0.26, 0.75, 0.86))
    optical = "".join(f'<tr><th>{r["pairs"]}</th><td>{r["product_error"]:.2%}</td>'
                      f'<td>{r["singlet_error"]:.2%}</td><td>{r["relative_pair_efficiency"]:.1%}</td></tr>'
                      for r in rows)
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>QUANTUM · The cost of the last signature</title>
<style>
*{{box-sizing:border-box}} body{{margin:0 auto;padding:5vw 5vw 3rem;max-width:920px;
background:#f9f8f3;color:#132b38;font:17px/1.53 system-ui,sans-serif}} header,footer{{border-top:2px solid;
padding-top:1rem;font:600 .78rem/1.5 monospace;letter-spacing:.08em}} h1,h2{{font:normal clamp(2.4rem,6.6vw,4.4rem)/1.04 Georgia,serif;
letter-spacing:-.04em;margin:.55em 0 .4em}} h2{{font-size:clamp(1.7rem,4vw,2.4rem)}} p{{max-width:69ch}}
section,article{{margin:1rem 0 2rem;border-top:1px solid #bac9c8}} label{{display:inline-block;cursor:pointer;border:1px solid #aebebe;padding:.4rem .8rem}}
input{{position:absolute;opacity:0}}input:focus-visible+label{{outline:3px solid #b23c28}}input:checked+label{{background:#163749;color:white}}
table{{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:clamp(.8rem,2.5vw,1.02rem)}}
th,td{{text-align:left;border-bottom:1px solid #cad4d2;padding:.7rem .18rem}}small{{display:block;font-weight:400}}
b{{display:block;height:.5rem;background:#899dac;margin-bottom:.3rem}}td:nth-child(3) b{{background:#007668}}
td:last-child,strong{{font-weight:650;color:#006658}} a{{color:inherit}}
@media screen{{#first:checked~#replicate,#second:checked~#confirm{{display:none}}}}
@media print{{input,label{{display:none}} section,article{{break-inside:avoid}}}}
</style>
<header>QUANTUM &nbsp; / &nbsp; STUDIES 01–02 &nbsp; / &nbsp; 13 DEC 2026</header>
<h1>The cost of the last signature</h1>
<p>When a satellite pass looks attractive but leaves too little time to authenticate
its result, the scheduler can waste the contact. Planning for the delay helped
mostly under tight deadlines. Both strategies required the same signatures.</p>
<input type="radio" name="cohort" id="first" checked><label for="first">Confirmation</label>
<input type="radio" name="cohort" id="second"><label for="second">Replication</label>
{chart(results, "confirm", "Shared weather across stations")}
{chart(results, "replicate", "Independent station weather")}
<p>These simulated episodes use published pass yields and imposed deadline slack.
The matched blind planner ignores serialization time when choosing a station.
The aware planner did not consistently beat a simpler greedy rule.</p>
<article><h2>When does a joint measurement help?</h2>
<p>With one pair, two readouts tied. With 128 independent pairs, the ideal singlet
readout could operate at about 22% of the product probe’s coincidence efficiency
and still match its error rate in this model.</p>
<table><thead><tr><th>Pairs</th><th>Product error</th><th>Singlet error</th><th>Break-even</th></tr></thead>
<tbody>{optical}</tbody></table>
<p>The error columns assume equal detector throughput. Break-even shows relative
pair efficiency. The example uses a rotation of 0.26 radians, correlation 0.86
and per-photon efficiency 75%. This comparison changes both preparation and readout.</p>
</article><footer>SIMULATIONS · <a href="findings.md">METHODS &amp; LIMITS</a> ·
<a href="../literature/sources.md">DATA SOURCES</a></footer></html>
"""


if __name__ == "__main__":
    html = render()
    if DEST.exists() and DEST.read_text() != html:
        raise ValueError("brief differs from recorded findings")
    if not DEST.exists():
        DEST.parent.mkdir(parents=True, exist_ok=True)
        with DEST.open("x") as f:
            f.write(html)
    print("verified", DEST.name)
