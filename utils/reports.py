"""
Reports Generation Module
Handles Excel and PDF report creation
"""

import os
import logging
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generate Excel and PDF attendance reports"""
    
    def __init__(self, excel_dir="attendance/excel_reports", pdf_dir="attendance/pdf_reports"):
        self.excel_dir = excel_dir
        self.pdf_dir = pdf_dir
        
        # Create directories if they don't exist
        os.makedirs(self.excel_dir, exist_ok=True)
        os.makedirs(self.pdf_dir, exist_ok=True)
    
    def generate_excel(self, attendance_data, date, period, mode="auto"):
        """
        Generate Excel report
        attendance_data: list of tuples (name, roll, date, period, time, status)
        Returns: file path
        """
        try:
            # Create workbook
            wb = Workbook()
            ws = wb.active
            ws.title = "Attendance"
            
            # Add title
            ws.merge_cells('A1:F1')
            title_cell = ws['A1']
            title_cell.value = f"SMART ATTENDANCE SYSTEM - Team aegisAI"
            title_cell.font = Font(size=14, bold=True)
            title_cell.alignment = Alignment(horizontal='center', vertical='center')
            title_cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            title_cell.font = Font(size=14, bold=True, color="FFFFFF")
            
            # Add subtitle
            ws.merge_cells('A2:F2')
            subtitle_cell = ws['A2']
            # Display "Manual" for manual mode, period number for auto mode
            period_display = "Manual" if mode.lower() == "manual" else f"Period {period}"
            subtitle_cell.value = f"Date: {date} | {period_display} | Mode: {mode.upper()}"
            subtitle_cell.font = Font(size=11)
            subtitle_cell.alignment = Alignment(horizontal='center')
            
            # Add headers
            headers = ['Name', 'Roll Number', 'Date', 'Period', 'Time', 'Status']
            ws.append([])  # Empty row
            ws.append(headers)
            
            # Style headers
            header_row = ws[4]
            for cell in header_row:
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
                cell.alignment = Alignment(horizontal='center', vertical='center')
            
            # Add data (replace period timestamp with "Manual" for manual mode)
            if attendance_data:
                for record in attendance_data:
                    # record format: (name, roll, date, period, time, status)
                    name, roll, rec_date, rec_period, time, status = record
                    # Display "Manual" instead of timestamp for manual mode
                    period_display = "Manual" if mode.lower() == "manual" else rec_period
                    ws.append((name, roll, rec_date, period_display, time, status))
            else:
                ws.append(['No records found', '', '', '', '', ''])
            
            # Auto-adjust column widths
            from openpyxl.utils import get_column_letter
            for col_num in range(1, 7):  # Columns A-F (1-6)
                max_length = 0
                column_letter = get_column_letter(col_num)
                
                for row in ws.iter_rows(min_col=col_num, max_col=col_num):
                    for cell in row:
                        try:
                            if cell.value and not isinstance(cell, type(ws['A1']).__bases__[0]):  # Skip merged cells
                                cell_length = len(str(cell.value))
                                if cell_length > max_length:
                                    max_length = cell_length
                        except:
                            pass
                
                adjusted_width = min(max_length + 2, 50) if max_length > 0 else 15
                ws.column_dimensions[column_letter].width = adjusted_width
            
            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"attendance_{date.replace('-', '')}_{mode}_P{period}_{timestamp}.xlsx"
            filepath = os.path.join(self.excel_dir, filename)
            
            # Save workbook
            wb.save(filepath)
            logger.info(f"Excel report generated: {filepath}")
            
            return filepath
            
        except Exception as e:
            logger.error(f"Error generating Excel report: {e}")
            return None
    
    def generate_pdf(self, attendance_data, date, period, mode="auto"):
        """
        Generate PDF report
        attendance_data: list of tuples (name, roll, date, period, time, status)
        Returns: file path
        """
        try:
            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"attendance_{date.replace('-', '')}_{mode}_P{period}_{timestamp}.pdf"
            filepath = os.path.join(self.pdf_dir, filename)
            
            # Create PDF
            doc = SimpleDocTemplate(filepath, pagesize=A4)
            elements = []
            
            # Styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=16,
                textColor=colors.HexColor('#4472C4'),
                spaceAfter=30,
                alignment=TA_CENTER
            )
            
            # Add title
            title = Paragraph("SMART ATTENDANCE SYSTEM", title_style)
            elements.append(title)
            
            subtitle = Paragraph(f"Team aegisAI", styles['Normal'])
            subtitle.alignment = TA_CENTER
            elements.append(subtitle)
            elements.append(Spacer(1, 0.3*inch))
            
            # Add info
            period_display = "Manual" if mode.lower() == "manual" else f"Period {period}"
            info_text = f"<b>Date:</b> {date} | <b>{period_display}</b> | <b>Mode:</b> {mode.upper()}"
            info = Paragraph(info_text, styles['Normal'])
            info.alignment = TA_CENTER
            elements.append(info)
            elements.append(Spacer(1, 0.3*inch))
            
            # Create table data
            table_data = [['Name', 'Roll Number', 'Date', 'Period', 'Time', 'Status']]
            
            if attendance_data:
                for record in attendance_data:
                    # record format: (name, roll, date, period, time, status)
                    name, roll, rec_date, rec_period, time, status = record
                    # Display "Manual" instead of timestamp for manual mode
                    period_display = "Manual" if mode.lower() == "manual" else rec_period
                    table_data.append([name, roll, rec_date, period_display, time, status])
            else:
                table_data.append(['No records found', '', '', '', '', ''])
            
            # Create table
            table = Table(table_data, repeatRows=1)
            
            # Style table
            table.setStyle(TableStyle([
                # Header
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#70AD47')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                
                # Data
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F2F2F2')]),
            ]))
            
            elements.append(table)
            elements.append(Spacer(1, 0.3*inch))
            
            # Add footer
            footer_text = f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            footer = Paragraph(footer_text, styles['Normal'])
            footer.alignment = TA_CENTER
            elements.append(footer)
            
            # Build PDF
            doc.build(elements)
            logger.info(f"PDF report generated: {filepath}")
            
            return filepath
            
        except Exception as e:
            logger.error(f"Error generating PDF report: {e}")
            return None
    
    def generate_both_reports(self, attendance_data, date, period, mode="auto"):
        """
        Generate both Excel and PDF reports
        Returns: (excel_path, pdf_path)
        """
        excel_path = self.generate_excel(attendance_data, date, period, mode)
        pdf_path = self.generate_pdf(attendance_data, date, period, mode)
        
        return excel_path, pdf_path
