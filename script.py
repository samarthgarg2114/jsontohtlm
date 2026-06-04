import json
from jinja2 import Template
import pdfkit

# LOAD JSON
with open("data.json") as f:
    data = json.load(f)

subject = data["subject_land"]

# -------- BUILD COMPARABLE TABLE --------
rows = ""
for c in data["comparables_summary"]:
    rows += f"""
    <tr>
        <td>{c['id']}</td>
        <td>{c['date']}</td>
        <td>{c['address']}</td>
        <td>{c['value_bhd']}</td>
        <td>{c['rate_per_sft']}</td>
    </tr>
    """

# -------- BUILD DETAILED PAGES --------
detailed_html = ""

for comp in data["comparables_detailed"]:
    detailed_html += f"""
    <div class="section">
        <h3>Comparable Land Details</h3>

        <table class="table">
            <tr><th>Field</th><th>Value</th></tr>
            <tr><td>Parcel</td><td>{comp['parcel_number']}</td></tr>
            <tr><td>Address</td><td>{comp['address']}</td></tr>
            <tr><td>Area</td><td>{comp['land_area_sqm']}</td></tr>
            <tr><td>Value</td><td>{comp['value_bhd']}</td></tr>
            <tr><td>Rate</td><td>{comp['rate_per_sft']}</td></tr>
            <tr><td>Date</td><td>{comp['valuation_date']}</td></tr>
        </table>
    </div>

    <div class="page-break"></div>
    """

# -------- LOAD TEMPLATE --------
with open("template.html") as f:
    template = Template(f.read())

# -------- RENDER HTML --------
html = template.render(
    parcel_number=subject["parcel_number"],
    address=subject["address"],
    zoning=subject["zoning"],
    land_area=subject["land_area_sqm"],
    corners=subject["corners"],
    open_sides=subject["open_sides"],
    indicative_value=subject["indicative_value"] or "Unavailable",
    rate=subject["rate_per_sft"] or "Unavailable",
    comparables_rows=rows,
    detailed_blocks=detailed_html
)

# SAVE HTML
with open("output.html", "w") as f:
    f.write(html)

# CONVERT TO PDF
pdfkit.from_file("output.html", "final.pdf")

print("✅ PDF GENERATED SUCCESSFULLY")