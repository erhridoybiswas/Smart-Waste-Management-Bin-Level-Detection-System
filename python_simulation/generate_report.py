# save as generate_report.py in outputs/
from fpdf import FPDF
import pandas as pd
import os

def generate_pdf(csv_path, pdf_path):
    df = pd.read_csv(csv_path)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Waste Bin Monitoring Report", ln=True, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", size=10)
    # Add summary
    avg_fill = df['fill_percent'].mean()
    max_fill = df['fill_percent'].max()
    alert_count = len(df[df['alert'] == 'YES'])
    pdf.cell(0, 8, f"Average Fill: {avg_fill:.1f}%", ln=True)
    pdf.cell(0, 8, f"Maximum Fill: {max_fill:.1f}%", ln=True)
    pdf.cell(0, 8, f"Number of Alerts: {alert_count}", ln=True)
    pdf.ln(5)
    # Add table header
    pdf.set_fill_color(200,220,255)
    pdf.cell(40,8,"Timestamp",1,0,'C',1)
    pdf.cell(25,8,"Dist(cm)",1,0,'C',1)
    pdf.cell(25,8,"Fill%",1,0,'C',1)
    pdf.cell(30,8,"Status",1,0,'C',1)
    pdf.cell(20,8,"Alert",1,1,'C',1)
    
    for _, row in df.tail(20).iterrows():
        pdf.cell(40,8,str(row['timestamp']),1,0)
        pdf.cell(25,8,f"{row['distance_cm']:.1f}",1,0,'C')
        pdf.cell(25,8,f"{row['fill_percent']:.1f}",1,0,'C')
        pdf.cell(30,8,row['status'],1,0,'C')
        pdf.cell(20,8,row['alert'],1,1,'C')
    
    pdf.output(pdf_path)
    print(f"Report saved to {pdf_path}")

if __name__ == "__main__":
    generate_pdf("../dashboard/bin_data.csv", "report.pdf")