from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer


def generate_pdf(market_data, generation_time, output_path, candidate_name):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=landscape(A4),
        rightMargin=25,
        leftMargin=25,
        topMargin=30,
        bottomMargin=30,
    )

    styles = getSampleStyleSheet()
    elements = []

    title = Paragraph("World Top 10 Markets Snapshot", styles["Title"])
    elements.append(title)
    elements.append(Spacer(1, 12))

    subtitle = Paragraph(f"Generated at: {generation_time}", styles["Normal"])
    elements.append(subtitle)

    candidate = Paragraph(f"Candidate: {candidate_name}", styles["Normal"])
    elements.append(candidate)
    elements.append(Spacer(1, 10))

    note = Paragraph(
        "Definition: In this project, the top 10 world markets are represented by major global stock market indices across North America, Europe, and Asia. "
        "Live market data is retrieved through yfinance where available. If the data source is rate-limited or unavailable, the system uses clearly labelled mock fallback data for local development.",
        styles["Normal"]
    )
    elements.append(note)
    elements.append(Spacer(1, 18))

    table_data = [
        [
            "Rank",
            "Market",
            "Region",
            "Index",
            "Ticker",
            "Latest Level",
            "Daily Change",
            "Daily Change %",
            "Data Status",
        ]
    ]

    for row in market_data:
        table_data.append([
            row["rank"],
            row["market"],
            row["region"],
            row["index_name"],
            row["ticker"],
            row["latest_level"],
            row["daily_change"],
            row["daily_change_pct"],
            row["data_status"],
        ])

    table = Table(
        table_data,
        repeatRows=1,
        colWidths=[35, 90, 90, 120, 75, 80, 80, 80, 90],
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 18))

    limitation = Paragraph(
        "Compliance note: This PDF is generated for recruitment exercise demonstration purposes. Market data availability, freshness, and rate limits depend on the third-party data source.",
        styles["Normal"]
    )
    elements.append(limitation)

    doc.build(elements)