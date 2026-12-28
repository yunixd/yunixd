"""Render the public contribution chart on a white card."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

chart = ET.parse(sys.stdin.buffer).getroot()
width, height = int(chart.get("width")), int(chart.get("height"))
w, h = width + 32, height + 32
card = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width=str(w),
                  height=str(h), viewBox=f"0 0 {w} {h}")
ET.SubElement(card, "rect", x="0.5", y="0.5", width=str(w-1), height=str(h-1),
              rx="4.5", fill="#ffffff", stroke="#e0e0e0")
group = ET.SubElement(card, "g", transform="translate(16 16)",
                      fill="#767676", **{"font-family": "Arial, sans-serif", "font-size": "10"})
for cell in chart.findall("{*}rect"):
    color = re.search(r"fill:\s*(#[0-9a-fA-F]{6})", cell.get("style", ""))
    attrs = {k: cell.attrib[k] for k in ("x", "y", "width", "height")}
    ET.SubElement(group, "rect", fill=color[1], **attrs)
for label in chart.findall("{*}text"):
    if "display:none" in label.get("style", ""):
        continue
    ET.SubElement(group, "text", x=label.attrib["x"], y=label.attrib["y"]).text = label.text
if len(group.findall("rect")) < 365 or not group.findall("text"):
    raise ValueError("Incomplete contribution chart")
ET.indent(card)
Path("calendar.svg").write_text(ET.tostring(card, encoding="unicode") + "\n")
