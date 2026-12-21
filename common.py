"""Small reusable functions for accessible charts and reproducible SQL execution."""
from pathlib import Path
import sqlite3
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator
import pandas as pd

INK, TEAL, BLUE, GOLD, PAPER = "#14273B", "#0F766E", "#4472C4", "#D97706", "#F5F7FA"

def load(project):
    df = pd.read_csv(project / "data.csv")
    assert len(df) and not df.isna().any().any(), "Empty or missing records"
    return df

def run_sql(project, df):
    """Run each named query independently against an in-memory SQLite database."""
    out = project / "outputs"
    out.mkdir(exist_ok=True)
    with sqlite3.connect(":memory:") as conn:
        df.to_sql("facts", conn, index=False, if_exists="replace")
        for name, query in re.findall(r"-- name: (\w+)\n(.*?)(?=-- name:|\Z)", (project / "queries.sql").read_text(), re.S):
            result = pd.read_sql_query(query.strip(), conn)
            assert not result.empty, f"{name}: no rows"
            result.to_csv(out / f"{name}.csv", index=False)

def dashboard(project, title, subtitle, cards, panels):
    """Export a designed 2-panel analytic dashboard; panels are plotting callbacks."""
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,
                        "axes.spines.right":False,"axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,
                        "axes.titleweight":"bold","axes.titlecolor":INK,"axes.edgecolor":"#CCD5E0",
                        "axes.facecolor":"white","figure.facecolor":PAPER})
    fig = plt.figure(figsize=(13,7.3), dpi=110)
    fig.text(.055,.91,title,fontsize=25,fontweight="bold",color=INK)
    fig.text(.055,.867,subtitle,fontsize=12,color="#536779")
    for x,(label,value) in zip([.055,.365,.675],cards):
        fig.text(x,.76,label.upper(),fontsize=10,color="#536779",fontweight="bold")
        fig.text(x,.70,str(value),fontsize=23,fontweight="bold",color=TEAL)
    axes = [fig.add_axes([.065,.16,.38,.43]),fig.add_axes([.61,.16,.34,.43])]
    for ax,fn in zip(axes,panels):
        fn(ax)
        ax.grid(axis="y",alpha=.16)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    fig.text(.055,.045,"PUBLIC DATA  •  SEE SOURCE.JSON FOR PROVENANCE",color="#536779",fontsize=9)
    fig.savefig(project / "dashboard.png",bbox_inches="tight",pad_inches=.2)
    plt.close(fig)

def bar(ax, series, title, unit="", horizontal=False):
    if horizontal:
        ax.barh(series.index.astype(str),series.values,color=TEAL)
        ax.set_xlabel(unit)
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
        if unit=="USD": ax.xaxis.set_major_formatter(FuncFormatter(lambda x,_: f"{x/1000:g}k" if abs(x)>=1000 else f"{x:g}"))
    else:
        ax.bar(series.index.astype(str),series.values,color=TEAL)
        ax.set_ylabel(unit)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.tick_params(axis="x",rotation=25)
    ax.set_title(title,loc="left",pad=12)

def line(ax, series, title, unit=""):
    ax.plot(range(len(series)),series.values,color=BLUE,linewidth=2.7,marker="o",markersize=4)
    indices = list(range(0,len(series),max(1,len(series)//6)))
    ax.set_xticks(indices, [str(series.index[i]) for i in indices], rotation=25,ha="right")
    ax.set_ylabel(unit)
    if unit=="USD": ax.yaxis.set_major_formatter(FuncFormatter(lambda x,_: f"{x/1000:g}k" if abs(x)>=1000 else f"{x:g}"))
    ax.set_title(title,loc="left",pad=12)

import json
def output(project, name, table):
    out=project/"outputs"; out.mkdir(exist_ok=True)
    table.to_csv(out/(name+".csv"),index=True,float_format="%.6f")
def finish(project, title, subtitle, cards, panels, findings):
    out=project/"outputs"; out.mkdir(exist_ok=True)
    (out/"findings.json").write_text(json.dumps(findings,indent=2,ensure_ascii=False)+"\n")
    dashboard(project,title,subtitle,cards,panels)
