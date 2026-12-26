"""Render saved game results without executing project code."""
from html import escape
from math import isfinite


def plot(case):
    grid = case.get("grid")
    bars = case.get("bars")
    if grid is None and bars is None:
        return ""
    if not isinstance(case.get("legend"), str) or not case["legend"].strip():
        raise ValueError("Add a legend with units")
    label = escape(case["legend"])
    if bars is not None:
        if grid is not None or not isinstance(bars, dict) or not 1 <= len(bars) <= 128:
            raise ValueError("Use one chart with 1–128 bins")
        values = [*bars.values(), case.get("scale")]
        if any(type(v) not in (float, int) or not isfinite(v) or v < 0 for v in values):
            raise ValueError("Provide nonnegative counts and chart scale")
        limit = case["scale"]
        if limit <= 0 or max(bars.values()) > limit:
            raise ValueError("Check chart scale")
        return label + "".join(f'<div>{escape(k)} <meter max="{limit}" value="{v}"></meter> {v}</div>'
                               for k, v in bars.items())
    if (not isinstance(grid, list) or not 1 <= len(grid) <= 64 or
            any(not isinstance(row, list) or not 1 <= len(row) <= 64 or len(row) != len(grid[0])
                for row in grid)):
        raise ValueError("Use a rectangular grid up to 64 by 64")
    html = []
    for row in grid:
        cells = []
        for v in row:
            if type(v) is int and 0 <= v <= 100:
                color = f"hsl(197 60% {96-v*.7}%)"
                ink = "white" if v >= 65 else "#102536"
            elif isinstance(v, str) and len(v) <= 12:
                color, ink = "#e4ebee", "#102536"
            else:
                raise ValueError("Grid cells require 0–100 intensity or short text")
            cells.append(f'<td style="background:{color};color:{ink}">{escape(str(v))}</td>')
        html.append("<tr>" + "".join(cells) + "</tr>")
    return f'<div class="gridplot"><table><caption>{label}</caption>{"".join(html)}</table></div>'


def compare(cases):
    options, panels = [], []
    for i, case in enumerate(cases):
        title = escape(case["input"])
        options.append(f'<option value="{i}">{title}</option>')
        panels.append(f'<template><h3>{title}</h3>{plot(case)}<p>{escape(case["result"])}</p>'
                      f'<p>Measured · {escape(case["performance"])}</p></template>')
    return ('<div class="compare">' + "".join(
        f'<div><label>Capture {name} <select>{"".join(options)}</select></label><div class="result"></div></div>'
        for name in ("A", "B")) + "".join(panels) + '</div>')


STYLE = """
.compare{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:20px}
.compare>div{min-width:0;overflow-wrap:anywhere}.compare select{max-width:100%;padding:.5em}
.gridplot{overflow:auto}.gridplot table{width:auto}.gridplot td{padding:.35em;text-align:center}
.result meter{width:45%}article{margin-block:2rem}code{overflow-wrap:anywhere}
"""
JS = """
for (const box of document.querySelectorAll('.compare')) {
  const panels = box.querySelectorAll('template');
  box.querySelectorAll('select').forEach((select, index) => {
    const output = box.querySelectorAll('.result')[index];
    select.selectedIndex = Math.min(index, panels.length - 1);
    const show = () => output.replaceChildren(panels[select.selectedIndex].content.cloneNode(true));
    select.addEventListener('change', show);
    show();
  });
}
"""
