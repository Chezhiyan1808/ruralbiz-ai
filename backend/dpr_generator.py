import io
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_pdf_dpr(query: dict, financial: dict, feasibility: dict, advisor: dict) -> io.BytesIO:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    story = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('DocTitle', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=17, leading=21, textColor=colors.HexColor('#059669'), alignment=1)
    sub_style = ParagraphStyle('DocSub', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=12, textColor=colors.HexColor('#64748b'), alignment=1)
    h2_style = ParagraphStyle('H2', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=11, leading=15, textColor=colors.HexColor('#1e293b'), spaceBefore=8, spaceAfter=5)
    body_style = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=12, textColor=colors.HexColor('#334155'))

    story.append(Paragraph("DETAILED PROJECT REPORT (DPR) & CONCESSIONAL LOAN PROPOSAL", title_style))
    story.append(Paragraph("Ministry of Social Justice & Empowerment (MoSJE) - Rural Enterprise Division", sub_style))
    story.append(Paragraph(f"Application Geography: {query.get('village')}, {query.get('taluk')} Taluk, Cuddalore District, Tamil Nadu", sub_style))
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#059669'), spaceAfter=10))

    # Section 1: Geographic Feasibility
    story.append(Paragraph("1. Enterprise Profile & Village Feasibility Catchment", h2_style))
    reach = feasibility.get('market_reach', {})
    demand = feasibility.get('market_demand', {})

    exec_data = [
        ["Proposed Activity / Sector:", query.get('category', 'Micro-Enterprise'), "Target Village / Town:", query.get('village', '')],
        ["Administrative Taluk:", query.get('taluk', 'Cuddalore'), "Census 2011 Catchment Pop:", f"{reach.get('population', 0):,} persons"],
        ["Target Households:", f"{reach.get('households', 0):,} HHs", "Estimated Buyers:", f"{reach.get('estimated_potential_customers', 0):,} buyers"],
        ["Local Commercial Hub:", demand.get('hub_catchment', 'Regional cluster'), "Competitive Intensity:", demand.get('competition_level', 'Moderate')]
    ]
    t_exec = Table(exec_data, colWidths=[130, 130, 130, 130])
    t_exec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
    ]))
    story.append(t_exec)
    story.append(Spacer(1, 8))

    # Section 2: Capital Structuring
    story.append(Paragraph("2. Financial Structuring (10% Promoter Margin Mandate)", h2_style))
    cost = financial.get('project_cost', 0)
    margin = financial.get('margin', 0)
    loan = financial.get('eligible_loan', 0)

    fin_data = [
        ["Capital Component", "Share (%)", "Amount (INR)", "Normative Guidelines"],
        ["Promoter Margin Money", "10.0%", f"INR {margin:,.2f}", "Deposited upfront by beneficiary"],
        ["SCA Concessional Term Loan", "90.0%", f"INR {loan:,.2f}", f"{financial.get('scheme_name')} ({financial.get('interest_rate')}% p.a.)"],
        ["Total Project Outlay", "100.0%", f"INR {cost:,.2f}", "Sanctioned enterprise capital base"],
        ["Repayment Tenure", "-", f"{financial.get('tenure_years')} Years", f"Includes {financial.get('moratorium_months')} Months Moratorium"],
        ["Equated Quarterly Installment", "-", f"INR {financial.get('quarterly_installment', 0):,.2f}", f"Active repayment across {financial.get('repayment_quarters')} quarters"],
        ["Est. Monthly Equivalent EMI", "-", f"INR {financial.get('monthly_emi', 0):,.2f}", "For operational cashflow management"]
    ]
    t_fin = Table(fin_data, colWidths=[140, 60, 120, 200])
    t_fin.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#059669')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ]))
    story.append(t_fin)
    story.append(Spacer(1, 8))

    # Section 3: Repayment Schedule
    story.append(Paragraph("3. Repayment Schedule & Moratorium Framework", h2_style))
    sched_rows = [["Quarter", "Opening Balance", "Principal (INR)", "Interest (INR)", "Total Installment", "Closing Balance"]]
    for s in financial.get('quarterly_schedule', [])[:6]:
        sched_rows.append([
            s.get('quarter'),
            f"{s.get('opening_balance'):,.0f}",
            f"{s.get('principal_repayment'):,.0f}",
            f"{s.get('interest_payment'):,.0f}",
            f"{s.get('installment'):,.0f}",
            f"{s.get('closing_balance'):,.0f}"
        ])
    t_sched = Table(sched_rows, colWidths=[70, 90, 90, 85, 95, 90])
    t_sched.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e293b')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 7.5),
        ('ALIGN', (1,0), (-1,-1), 'RIGHT'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
    ]))
    story.append(t_sched)
    story.append(Spacer(1, 8))

    # Section 4: Advisory & Signatures
    story.append(Paragraph("4. Strategic Market Advisory & Recommendations", h2_style))
    story.append(Paragraph(f"<b>Market Opportunity:</b> {advisor.get('business_opportunity', '')}", body_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph(f"<b>Working Capital Guidance:</b> {advisor.get('working_capital_advice', '')}", body_style))
    story.append(Spacer(1, 12))

    sig_data = [
        ["Beneficiary Signature: __________________", "DIC / SCA Officer Seal: __________________"],
        ["Date: ________________________", "Recommendation Status: Forwarded for Sanction"]
    ]
    t_sig = Table(sig_data, colWidths=[260, 260])
    t_sig.setStyle(TableStyle([('FONTSIZE', (0,0), (-1,-1), 8), ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor('#475569'))]))
    story.append(t_sig)

    doc.build(story)
    buffer.seek(0)
    return buffer