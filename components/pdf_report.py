from fpdf import FPDF
import matplotlib.pyplot as plt


def clean_text(text):
    """
    Remove unsupported unicode characters for FPDF.
    """
    if text is None:
        return ""

    text = str(text)

    replacements = {
        "’": "'",
        "‘": "'",
        "“": '"',
        "”": '"',
        "–": "-",
        "—": "-",
        "•": "-",
        "…": "...",
        "₹": "Rs"
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # force latin-1 compatible
    text = text.encode("latin-1", "ignore").decode("latin-1")

    return text


def generate_pdf(
        brand,
        summary,
        recommendation,
        df):

    brand = clean_text(brand)
    summary = clean_text(summary)
    recommendation = clean_text(recommendation)

    # -----------------------------------
    # Sentiment counts
    # -----------------------------------
    positive = len(df[df["sentiment"] == "Positive"])
    neutral = len(df[df["sentiment"] == "Neutral"])
    negative = len(df[df["sentiment"] == "Negative"])
    total = len(df)

    # -----------------------------------
    # Pie Chart
    # -----------------------------------
    labels = ["Positive", "Neutral", "Negative"]
    sizes = [positive, neutral, negative]

    plt.figure(figsize=(4, 4))
    plt.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%"
    )
    plt.title("Sentiment Distribution")

    chart_file = "sentiment_chart.png"
    plt.savefig(chart_file)
    plt.close()

    # -----------------------------------
    # PDF
    # -----------------------------------
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # ========= PAGE 1 ==========
    pdf.add_page()

    pdf.set_font("Arial", "B", 18)
    pdf.cell(0, 12, "BrandPulse Report", ln=True, align="C")

    pdf.ln(8)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"Brand: {brand}", ln=True)

    pdf.ln(5)

    # Metrics
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 10, "Overview", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 8, f"Total Articles: {total}", ln=True)
    pdf.cell(0, 8, f"Positive: {positive}", ln=True)
    pdf.cell(0, 8, f"Neutral: {neutral}", ln=True)
    pdf.cell(0, 8, f"Negative: {negative}", ln=True)

    pdf.ln(10)

    # Summary
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 10, "Brand Summary", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, summary)

    pdf.ln(8)

    # Recommendations
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 10, "AI Recommendations", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, recommendation)

    # ========= PAGE 2 ==========
    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Sentiment Distribution", ln=True, align="C")

    pdf.ln(10)

    pdf.image(chart_file, x=35, w=140)

    # -----------------------------------
    filename = "BrandPulse_Report.pdf"
    pdf.output(filename)

    return filename
