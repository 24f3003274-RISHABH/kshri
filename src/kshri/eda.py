import html
import os
import statistics
import webbrowser
from .core import DataFrame
from .crazy import roast, vibe_check, explain_like_im_5

def dashboard(df, filename="kshri_dashboard.html", open_browser=True):
    """Generate a sleek, interactive HTML EDA dashboard from a DataFrame in one line."""
    data_df = df if isinstance(df, DataFrame) else DataFrame(df)
    cols = data_df.columns
    if not cols:
        raise ValueError("Cannot generate dashboard for an empty DataFrame.")

    col_names = list(cols.keys())
    num_rows = len(next(iter(cols.values())))
    num_cols = len(col_names)
    missing_total = sum(1 for c in cols.values() for v in c if v is None)

    roast_text = html.escape(roast(data_df)).replace("\n", "<br>")
    vibe_text = html.escape(vibe_check(data_df)).replace("\n", "<br>")

    # Build column summary cards
    cards_html = []
    for name, values in cols.items():
        clean_vals = [v for v in values if v is not None]
        missing_cnt = len(values) - len(clean_vals)
        nums = [v for v in clean_vals if isinstance(v, (int, float))]

        if nums:
            avg = round(statistics.mean(nums), 2)
            med = round(statistics.median(nums), 2)
            mn, mx = min(nums), max(nums)
            insight = html.escape(explain_like_im_5(nums))
            # Mini SVG bar sparkline
            span = (mx - mn) or 1
            bars = []
            for idx, n in enumerate(nums[:30]):
                h = max(8, int(((n - mn) / span) * 45) + 8)
                bars.append(f'<rect x="{idx*10}" y="{55-h}" width="7" height="{h}" rx="2" fill="#38bdf8"/>')
            sparkline = f'<svg width="100%" height="55" viewBox="0 0 {max(1, len(nums[:30]))*10} 55">{"".join(bars)}</svg>'
            stats_html = f"""
                <div class="stat-grid">
                    <div><span>Mean</span><strong>{avg}</strong></div>
                    <div><span>Median</span><strong>{med}</strong></div>
                    <div><span>Min / Max</span><strong>{mn} / {mx}</strong></div>
                    <div><span>Missing</span><strong>{missing_cnt}</strong></div>
                </div>
                {sparkline}
                <p class="insight">{insight}</p>
            """
        else:
            unique_cnt = len(set(str(v) for v in clean_vals))
            top_val = max(set(clean_vals), key=clean_vals.count) if clean_vals else "N/A"
            stats_html = f"""
                <div class="stat-grid">
                    <div><span>Type</span><strong>Text / Categorical</strong></div>
                    <div><span>Unique</span><strong>{unique_cnt}</strong></div>
                    <div><span>Top Value</span><strong>{html.escape(str(top_val))}</strong></div>
                    <div><span>Missing</span><strong>{missing_cnt}</strong></div>
                </div>
            """

        cards_html.append(f"""
        <div class="card">
            <h3>{html.escape(str(name))}</h3>
            {stats_html}
        </div>
        """)

    # Build preview table (first 25 rows)
    header_cells = "".join(f"<th>{html.escape(str(c))}</th>" for c in col_names)
    body_rows = []
    for r in range(min(25, num_rows)):
        row_cells = []
        for c in col_names:
            val = cols[c][r]
            display = '<span class="null-tag">None</span>' if val is None else html.escape(str(val))
            row_cells.append(f"<td>{display}</td>")
        body_rows.append(f"<tr>{''.join(row_cells)}</tr>")

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Kshri EDA Dashboard</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 24px; }} h1, h2 {{ color: #f8fafc !important; }}
  .header {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1e293b; padding-bottom: 16px; margin-bottom: 24px; }}
  .badge {{ background: #38bdf8; color: #0f172a; font-weight: 700; padding: 4px 10px; border-radius: 999px; font-size: 13px; }}
  .kpi-row {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 16px; margin-bottom: 24px; }}
  .kpi {{ background: #1e293b; padding: 16px; border-radius: 12px; }}
  .kpi span {{ color: #94a3b8; font-size: 13px; }}
  .kpi h2 {{ margin: 6px 0 0; font-size: 26px; color: #38bdf8; }}
  .alerts {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; margin-bottom: 24px; }}
  .alert-box {{ background: #1e293b; border-left: 4px solid #f59e0b; padding: 16px; border-radius: 8px; line-height: 1.5; }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; margin-bottom: 28px; }}
  .card {{ background: #1e293b; padding: 18px; border-radius: 12px; }}
  .card h3 {{ margin: 0 0 12px; color: #e2e8f0; border-bottom: 1px solid #334155; padding-bottom: 8px; }}
  .stat-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 12px; }}
  .stat-grid span {{ display: block; font-size: 12px; color: #94a3b8; }}
  .insight {{ font-size: 13px; color: #cbd5e1; background: #0f172a; padding: 10px; border-radius: 8px; margin: 8px 0 0; }}
  table {{ width: 100%; border-collapse: collapse; background: #1e293b; border-radius: 12px; overflow: hidden; }}
  th, td {{ padding: 10px 14px; text-align: left; border-bottom: 1px solid #334155; font-size: 14px; }}
  th {{ background: #334155; color: #38bdf8; }}
  .null-tag {{ background: #ef444433; color: #f87171; padding: 2px 6px; border-radius: 4px; font-size: 12px; }}
</style>
</head>
<body>
  <div class="header">
    <div><h1 style="margin:0;">Kshri EDA Dashboard</h1><small style="color:#94a3b8;">Auto-generated Exploratory Data Analysis</small></div>
    <span class="badge">kshri v0.5.0</span>
  </div>
  <div class="kpi-row">
    <div class="kpi"><span>Total Rows</span><h2>{num_rows}</h2></div>
    <div class="kpi"><span>Total Columns</span><h2>{num_cols}</h2></div>
    <div class="kpi"><span>Missing Cells</span><h2>{missing_total}</h2></div>
  </div>
  <div class="alerts">
    <div class="alert-box"><strong>Kshri Roast:</strong><br>{roast_text}</div>
    <div class="alert-box" style="border-color:#38bdf8;"><strong>Vibe Check:</strong><br>{vibe_text}</div>
  </div>
  <h2>Column Analysis</h2>
  <div class="cards">{''.join(cards_html)}</div>
  <h2>Data Preview (First {min(25, num_rows)} Rows)</h2>
  <table><thead><tr>{header_cells}</tr></thead><tbody>{''.join(body_rows)}</tbody></table>
</body>
</html>"""

    out_path = os.path.abspath(filename)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page)

    print(f"Dashboard saved to: {out_path}")
    if open_browser:
        webbrowser.open(f"file://{out_path}")

    # Auto-render inline if running inside Google Colab or Jupyter
    try:
        from IPython.display import display, HTML
        display(HTML(page))
    except ImportError:
        pass

    return out_path
