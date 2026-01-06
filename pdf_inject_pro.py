#!/usr/bin/env python3
"""
PDF JavaScript Injector - Premium Edition
Beautiful templates + Auto-redirect + Professional design
Created by Winston Ighodaro
"""

import os
import sys
from pathlib import Path
from colorama import Fore, Style, init
from PyPDF2 import PdfReader, PdfWriter
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas

# Initialize colorama
init(autoreset=True)

class PDFJSInjector:
    """Inject JavaScript into PDF files"""
    
    def __init__(self):
        self.banner()
        self.templates = {
            '1': 'Corporate Professional',
            '2': 'Government/Legal',
            '3': 'Medical/Healthcare',
            '4': 'Financial/Banking',
            '5': 'Tech/Startup',
            '6': 'Academic/Research'
        }
    
    def banner(self):
        """Display tool banner"""
        banner = f"""
{Fore.CYAN}{'='*70}
{Fore.RED}
    ██████╗ ██████╗ ███████╗         ██╗███████╗
    ██╔══██╗██╔══██╗██╔════╝         ██║██╔════╝
    ██████╔╝██║  ██║█████╗           ██║███████╗
    ██╔═══╝ ██║  ██║██╔══╝      ██   ██║╚════██║
    ██║     ██████╔╝██║         ╚█████╔╝███████║
    ╚═╝     ╚═════╝ ╚═╝          ╚════╝ ╚══════╝
{Fore.YELLOW}
         PDF JavaScript Injection Tool v3.0 PREMIUM
{Fore.GREEN}            Created by Winston Ighodaro
{Fore.CYAN}{'='*70}{Style.RESET_ALL}
"""
        print(banner)
    
    def show_templates(self):
        """Show available templates"""
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.YELLOW}AVAILABLE TEMPLATES{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}\n")
        
        for key, name in self.templates.items():
            print(f"{Fore.GREEN}[{key}]{Style.RESET_ALL} {name}")
        
        print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    
    def create_corporate_template(self, output_pdf, heading, content, link_url, link_text):
        """Template 1: Corporate Professional"""
        doc = SimpleDocTemplate(output_pdf, pagesize=letter,
                               topMargin=0.75*inch, bottomMargin=0.75*inch)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'Title',
            parent=styles['Heading1'],
            fontSize=32,
            textColor=colors.HexColor('#1a365d'),
            spaceAfter=20,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            leading=38
        )
        
        subtitle_style = ParagraphStyle(
            'Subtitle',
            parent=styles['Normal'],
            fontSize=14,
            textColor=colors.HexColor('#4a5568'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica'
        )
        
        content_style = ParagraphStyle(
            'Content',
            parent=styles['BodyText'],
            fontSize=12,
            textColor=colors.HexColor('#2d3748'),
            spaceAfter=20,
            alignment=TA_JUSTIFY,
            leading=18,
            fontName='Helvetica'
        )
        
        link_style = ParagraphStyle(
            'Link',
            parent=styles['Normal'],
            fontSize=16,
            textColor=colors.HexColor('#1a365d'),
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            backColor=colors.HexColor('#ffd700'),  # Yellow highlight
            borderPadding=15,
            leading=22
        )
        
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=9,
            textColor=colors.HexColor('#718096'),
            alignment=TA_CENTER,
            fontName='Helvetica'
        )
        
        # Header box
        header_data = [[Paragraph("SECURE DOCUMENT", 
                        ParagraphStyle('HeaderText', parent=styles['Normal'], 
                                     fontSize=14, textColor=colors.white,
                                     fontName='Helvetica-Bold', alignment=TA_CENTER))]]
        
        header_table = Table(header_data, colWidths=[6.5*inch])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1a365d')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ]))
        
        story.append(header_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Title
        story.append(Paragraph(heading, title_style))
        story.append(Paragraph("Confidential & Protected", subtitle_style))
        story.append(Spacer(1, 0.4*inch))
        
        # Content box
        content_box = Table([[Paragraph(content, content_style)]], colWidths=[6.5*inch])
        content_box.setStyle(TableStyle([
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e0')),
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f7fafc')),
            ('TOPPADDING', (0, 0), (-1, -1), 20),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 20),
            ('LEFTPADDING', (0, 0), (-1, -1), 20),
            ('RIGHTPADDING', (0, 0), (-1, -1), 20),
        ]))
        
        story.append(content_box)
        story.append(Spacer(1, 0.5*inch))
        
        # Link box with yellow highlight
        link_html = f'<link href="{link_url}" color="#1a365d"><b>🔐 {link_text}</b></link>'
        link_para = Paragraph(link_html, link_style)
        
        link_table = Table([[link_para]], colWidths=[6.5*inch])
        link_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ffd700')),
            ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#1a365d')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 20),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 20),
        ]))
        
        story.append(link_table)
        story.append(Spacer(1, 0.8*inch))
        
        # Footer
        footer_text = f"""
        <para alignment="center">
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br/>
        <b>🔒 This PDF is secured by NordPass</b><br/>
        Enterprise-Grade Encryption • Access Monitoring • Secure Delivery<br/>
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        </para>
        """
        story.append(Paragraph(footer_text, footer_style))
        
        doc.build(story)
        return True
    
    def create_government_template(self, output_pdf, heading, content, link_url, link_text):
        """Template 2: Government/Legal"""
        doc = SimpleDocTemplate(output_pdf, pagesize=letter,
                               topMargin=0.75*inch, bottomMargin=0.75*inch)
        story = []
        styles = getSampleStyleSheet()
        
        # Styles
        title_style = ParagraphStyle(
            'Title',
            parent=styles['Heading1'],
            fontSize=28,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=15,
            alignment=TA_CENTER,
            fontName='Times-Bold',
            leading=34
        )
        
        classification_style = ParagraphStyle(
            'Classification',
            parent=styles['Normal'],
            fontSize=18,
            textColor=colors.white,
            alignment=TA_CENTER,
            fontName='Times-Bold',
            backColor=colors.HexColor('#c0392b'),
            borderPadding=10
        )
        
        content_style = ParagraphStyle(
            'Content',
            parent=styles['BodyText'],
            fontSize=12,
            textColor=colors.black,
            spaceAfter=18,
            alignment=TA_JUSTIFY,
            leading=16,
            fontName='Times-Roman'
        )
        
        link_style = ParagraphStyle(
            'Link',
            parent=styles['Normal'],
            fontSize=14,
            textColor=colors.HexColor('#2c3e50'),
            alignment=TA_CENTER,
            fontName='Times-Bold',
            backColor=colors.HexColor('#ffd700'),
            borderPadding=18,
            leading=20
        )
        
        # Classification banner
        story.append(Paragraph("⚠️ OFFICIAL DOCUMENT ⚠️", classification_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Seal/Logo placeholder
        seal_text = Paragraph("🛡️", ParagraphStyle('Seal', fontSize=60, alignment=TA_CENTER))
        story.append(seal_text)
        story.append(Spacer(1, 0.2*inch))
        
        # Title
        story.append(Paragraph(heading, title_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Reference number
        ref_style = ParagraphStyle('Ref', parent=styles['Normal'], fontSize=10, 
                                   textColor=colors.HexColor('#7f8c8d'), alignment=TA_CENTER)
        story.append(Paragraph(f"Reference No: DOC-{hash(heading) % 100000:05d}", ref_style))
        story.append(Spacer(1, 0.4*inch))
        
        # Content
        story.append(Paragraph(content, content_style))
        story.append(Spacer(1, 0.5*inch))
        
        # Access notice
        notice_style = ParagraphStyle('Notice', parent=styles['Normal'], fontSize=11,
                                     textColor=colors.HexColor('#c0392b'), 
                                     alignment=TA_CENTER, fontName='Times-Bold')
        story.append(Paragraph("RESTRICTED ACCESS - SECURE PORTAL REQUIRED", notice_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Link
        link_html = f'<link href="{link_url}" color="#2c3e50"><b>📋 {link_text}</b></link>'
        link_table = Table([[Paragraph(link_html, link_style)]], colWidths=[6*inch])
        link_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ffd700')),
            ('BOX', (0, 0), (-1, -1), 3, colors.HexColor('#2c3e50')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('TOPPADDING', (0, 0), (-1, -1), 20),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 20),
        ]))
        story.append(link_table)
        story.append(Spacer(1, 1*inch))
        
        # Footer
        footer_style = ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8,
                                     textColor=colors.HexColor('#95a5a6'), alignment=TA_CENTER)
        footer = """
        ═══════════════════════════════════════════════════════<br/>
        <b>🔐 Secured by NordPass Government Solutions</b><br/>
        Classified Document Protection • End-to-End Encryption<br/>
        Unauthorized access is prohibited and subject to prosecution<br/>
        ═══════════════════════════════════════════════════════
        """
        story.append(Paragraph(footer, footer_style))
        
        doc.build(story)
        return True
    
    def create_medical_template(self, output_pdf, heading, content, link_url, link_text):
        """Template 3: Medical/Healthcare"""
        doc = SimpleDocTemplate(output_pdf, pagesize=letter,
                               topMargin=0.75*inch, bottomMargin=0.75*inch)
        story = []
        styles = getSampleStyleSheet()
        
        # Medical theme - blue and white
        title_style = ParagraphStyle(
            'Title',
            parent=styles['Heading1'],
            fontSize=30,
            textColor=colors.HexColor('#0077be'),
            spaceAfter=20,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        content_style = ParagraphStyle(
            'Content',
            parent=styles['BodyText'],
            fontSize=11,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=16,
            alignment=TA_JUSTIFY,
            leading=16
        )
        
        link_style = ParagraphStyle(
            'Link',
            parent=styles['Normal'],
            fontSize=15,
            textColor=colors.HexColor('#0077be'),
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            backColor=colors.HexColor('#ffd700'),
            borderPadding=16
        )
        
        # Header
        header = Table([[Paragraph("⚕️ PROTECTED HEALTH INFORMATION", 
                       ParagraphStyle('Header', fontSize=16, textColor=colors.white,
                                    fontName='Helvetica-Bold', alignment=TA_CENTER))]], 
                      colWidths=[6.5*inch])
        header.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#0077be')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('TOPPADDING', (0, 0), (-1, -1), 15),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 15),
        ]))
        story.append(header)
        story.append(Spacer(1, 0.4*inch))
        
        # Title
        story.append(Paragraph(heading, title_style))
        story.append(Spacer(1, 0.1*inch))
        
        # HIPAA notice
        hipaa_style = ParagraphStyle('HIPAA', fontSize=10, textColor=colors.HexColor('#e74c3c'),
                                    alignment=TA_CENTER, fontName='Helvetica-Bold')
        story.append(Paragraph("HIPAA PROTECTED • CONFIDENTIAL MEDICAL RECORD", hipaa_style))
        story.append(Spacer(1, 0.4*inch))
        
        # Content
        content_box = Table([[Paragraph(content, content_style)]], colWidths=[6.5*inch])
        content_box.setStyle(TableStyle([
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#0077be')),
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#e8f4f8')),
            ('TOPPADDING', (0, 0), (-1, -1), 25),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 25),
            ('LEFTPADDING', (0, 0), (-1, -1), 25),
            ('RIGHTPADDING', (0, 0), (-1, -1), 25),
        ]))
        story.append(content_box)
        story.append(Spacer(1, 0.5*inch))
        
        # Patient portal access
        portal_notice = ParagraphStyle('Portal', fontSize=12, textColor=colors.HexColor('#0077be'),
                                      alignment=TA_CENTER, fontName='Helvetica-Bold')
        story.append(Paragraph("Secure Patient Portal Access Required", portal_notice))
        story.append(Spacer(1, 0.3*inch))
        
        # Link
        link_html = f'<link href="{link_url}" color="#0077be"><b>🏥 {link_text}</b></link>'
        link_table = Table([[Paragraph(link_html, link_style)]], colWidths=[6*inch])
        link_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ffd700')),
            ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#0077be')),
            ('TOPPADDING', (0, 0), (-1, -1), 18),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 18),
        ]))
        story.append(link_table)
        story.append(Spacer(1, 0.8*inch))
        
        # Footer
        footer_style = ParagraphStyle('Footer', fontSize=8, textColor=colors.HexColor('#7f8c8d'),
                                     alignment=TA_CENTER)
        footer = """
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br/>
        <b>🔐 Secured by NordPass Healthcare</b><br/>
        HIPAA Compliant • 256-bit Encryption • Audit Logging<br/>
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        """
        story.append(Paragraph(footer, footer_style))
        
        doc.build(story)
        return True
    
    def create_financial_template(self, output_pdf, heading, content, link_url, link_text):
        """Template 4: Financial/Banking"""
        doc = SimpleDocTemplate(output_pdf, pagesize=letter,
                               topMargin=0.75*inch, bottomMargin=0.75*inch)
        story = []
        styles = getSampleStyleSheet()
        
        # Banking theme - green and gold
        title_style = ParagraphStyle(
            'Title',
            parent=styles['Heading1'],
            fontSize=32,
            textColor=colors.HexColor('#1e5631'),
            spaceAfter=18,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        content_style = ParagraphStyle(
            'Content',
            parent=styles['BodyText'],
            fontSize=12,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=18,
            alignment=TA_JUSTIFY,
            leading=18
        )
        
        link_style = ParagraphStyle(
            'Link',
            parent=styles['Normal'],
            fontSize=16,
            textColor=colors.HexColor('#1e5631'),
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            backColor=colors.HexColor('#ffd700'),
            borderPadding=18
        )
        
        # Bank logo placeholder
        logo_style = ParagraphStyle('Logo', fontSize=50, alignment=TA_CENTER)
        story.append(Paragraph("💰", logo_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Bank name
        bank_style = ParagraphStyle('Bank', fontSize=20, textColor=colors.HexColor('#1e5631'),
                                   alignment=TA_CENTER, fontName='Helvetica-Bold')
        story.append(Paragraph("SECURE FINANCIAL SERVICES", bank_style))
        story.append(Spacer(1, 0.1*inch))
        
        tagline_style = ParagraphStyle('Tagline', fontSize=11, textColor=colors.HexColor('#7f8c8d'),
                                      alignment=TA_CENTER, fontName='Helvetica-Oblique')
        story.append(Paragraph("Your Trust, Our Priority", tagline_style))
        story.append(Spacer(1, 0.4*inch))
        
        # Title
        story.append(Paragraph(heading, title_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Security notice
        security_box = Table([[
            Paragraph("🔒 ENCRYPTED BANKING COMMUNICATION", 
                     ParagraphStyle('Sec', fontSize=13, textColor=colors.white,
                                  fontName='Helvetica-Bold', alignment=TA_CENTER))
        ]], colWidths=[6.5*inch])
        security_box.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1e5631')),
            ('TOPPADDING', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ]))
        story.append(security_box)
        story.append(Spacer(1, 0.4*inch))
        
        # Content
        story.append(Paragraph(content, content_style))
        story.append(Spacer(1, 0.5*inch))
        
        # Access instruction
        instruction = ParagraphStyle('Instruction', fontSize=12, textColor=colors.HexColor('#1e5631'),
                                    alignment=TA_CENTER, fontName='Helvetica-Bold')
        story.append(Paragraph("Access Your Secure Banking Portal Below", instruction))
        story.append(Spacer(1, 0.3*inch))
        
        # Link
        link_html = f'<link href="{link_url}" color="#1e5631"><b>💳 {link_text}</b></link>'
        link_table = Table([[Paragraph(link_html, link_style)]], colWidths=[6*inch])
        link_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ffd700')),
            ('BOX', (0, 0), (-1, -1), 3, colors.HexColor('#1e5631')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('TOPPADDING', (0, 0), (-1, -1), 22),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 22),
        ]))
        story.append(link_table)
        story.append(Spacer(1, 0.8*inch))
        
        # Trust badges
        badges_style = ParagraphStyle('Badges', fontSize=9, textColor=colors.HexColor('#7f8c8d'),
                                     alignment=TA_CENTER)
        badges = "🛡️ FDIC Insured   |   🔐 SSL Encrypted   |   ✅ PCI Compliant"
        story.append(Paragraph(badges, badges_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Footer
        footer_style = ParagraphStyle('Footer', fontSize=8, textColor=colors.HexColor('#95a5a6'),
                                     alignment=TA_CENTER)
        footer = """
        ═══════════════════════════════════════════════════<br/>
        <b>🔐 Secured by NordPass Business</b><br/>
        Bank-Level Encryption • Real-Time Monitoring<br/>
        ═══════════════════════════════════════════════════
        """
        story.append(Paragraph(footer, footer_style))
        
        doc.build(story)
        return True
    
    def create_tech_template(self, output_pdf, heading, content, link_url, link_text):
        """Template 5: Tech/Startup"""
        doc = SimpleDocTemplate(output_pdf, pagesize=letter,
                               topMargin=0.75*inch, bottomMargin=0.75*inch)
        story = []
        styles = getSampleStyleSheet()
        
        # Modern tech theme - purple and cyan
        title_style = ParagraphStyle(
            'Title',
            parent=styles['Heading1'],
            fontSize=36,
            textColor=colors.HexColor('#6366f1'),
            spaceAfter=15,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        content_style = ParagraphStyle(
            'Content',
            parent=styles['BodyText'],
            fontSize=11,
            textColor=colors.HexColor('#1e293b'),
            spaceAfter=16,
            alignment=TA_JUSTIFY,
            leading=17
        )
        
        link_style = ParagraphStyle(
            'Link',
            parent=styles['Normal'],
            fontSize=15,
            textColor=colors.HexColor('#6366f1'),
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            backColor=colors.HexColor('#ffd700'),
            borderPadding=16
        )
        
        # Modern header
        header = Table([[
            Paragraph("⚡ CONFIDENTIAL TECH DOCUMENT", 
                     ParagraphStyle('Header', fontSize=15, textColor=colors.white,
                                  fontName='Helvetica-Bold', alignment=TA_CENTER))
        ]], colWidths=[6.5*inch])
        header.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#6366f1')),
            ('TOPPADDING', (0, 0), (-1, -1), 14),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 14),
        ]))
        story.append(header)
        story.append(Spacer(1, 0.5*inch))
        
        # Title
        story.append(Paragraph(heading, title_style))
        story.append(Spacer(1, 0.1*inch))
        
        # Beta/Version tag
        version_style = ParagraphStyle('Version', fontSize=10, textColor=colors.HexColor('#8b5cf6'),
                                      alignment=TA_CENTER, fontName='Helvetica')
        story.append(Paragraph("🚀 Secure Access Portal v2.0", version_style))
        story.append(Spacer(1, 0.5*inch))
        
        # Content in modern box
        content_box = Table([[Paragraph(content, content_style)]], colWidths=[6.5*inch])
        content_box.setStyle(TableStyle([
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8fafc')),
            ('TOPPADDING', (0, 0), (-1, -1), 22),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 22),
            ('LEFTPADDING', (0, 0), (-1, -1), 22),
            ('RIGHTPADDING', (0, 0), (-1, -1), 22),
        ]))
        story.append(content_box)
        story.append(Spacer(1, 0.5*inch))
        
        # CTA
        cta_style = ParagraphStyle('CTA', fontSize=13, textColor=colors.HexColor('#6366f1'),
                                  alignment=TA_CENTER, fontName='Helvetica-Bold')
        story.append(Paragraph("🔓 Unlock Full Access", cta_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Link
        link_html = f'<link href="{link_url}" color="#6366f1"><b>🚀 {link_text}</b></link>'
        link_table = Table([[Paragraph(link_html, link_style)]], colWidths=[6*inch])
        link_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ffd700')),
            ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#6366f1')),
            ('TOPPADDING', (0, 0), (-1, -1), 20),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 20),
        ]))
        story.append(link_table)
        story.append(Spacer(1, 1*inch))
        
        # Footer
        footer_style = ParagraphStyle('Footer', fontSize=8, textColor=colors.HexColor('#94a3b8'),
                                     alignment=TA_CENTER)
        footer = """
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━<br/>
        <b>🔐 Powered by NordPass Enterprise</b><br/>
        Zero-Knowledge Architecture • End-to-End Encrypted<br/>
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        """
        story.append(Paragraph(footer, footer_style))
        
        doc.build(story)
        return True
    
    def create_academic_template(self, output_pdf, heading, content, link_url, link_text):
        """Template 6: Academic/Research"""
        doc = SimpleDocTemplate(output_pdf, pagesize=letter,
                               topMargin=0.75*inch, bottomMargin=0.75*inch)
        story = []
        styles = getSampleStyleSheet()
        
        # Academic theme - navy and burgundy
        title_style = ParagraphStyle(
            'Title',
            parent=styles['Heading1'],
            fontSize=28,
            textColor=colors.HexColor('#1e3a8a'),
            spaceAfter=20,
            alignment=TA_CENTER,
            fontName='Times-Bold'
        )
        
        content_style = ParagraphStyle(
            'Content',
            parent=styles['BodyText'],
            fontSize=11,
            textColor=colors.black,
            spaceAfter=16,
            alignment=TA_JUSTIFY,
            leading=16,
            fontName='Times-Roman'
        )
        
        link_style = ParagraphStyle(
            'Link',
            parent=styles['Normal'],
            fontSize=14,
            textColor=colors.HexColor('#1e3a8a'),
            alignment=TA_CENTER,
            fontName='Times-Bold',
            backColor=colors.HexColor('#ffd700'),
            borderPadding=16
        )
        
        # University seal placeholder
        seal_style = ParagraphStyle('Seal', fontSize=55, alignment=TA_CENTER)
        story.append(Paragraph("🎓", seal_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Institution name
        inst_style = ParagraphStyle('Institution', fontSize=18, textColor=colors.HexColor('#1e3a8a'),
                                   alignment=TA_CENTER, fontName='Times-Bold')
        story.append(Paragraph("RESEARCH INSTITUTION", inst_style))
        story.append(Spacer(1, 0.1*inch))
        
        motto_style = ParagraphStyle('Motto', fontSize=10, textColor=colors.HexColor('#6b7280'),
                                    alignment=TA_CENTER, fontName='Times-Italic')
        story.append(Paragraph("Excellence in Research and Education", motto_style))
        story.append(Spacer(1, 0.5*inch))
        
        # Title
        story.append(Paragraph(heading, title_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Classification
        class_style = ParagraphStyle('Class', fontSize=11, textColor=colors.HexColor('#991b1b'),
                                    alignment=TA_CENTER, fontName='Times-Bold')
        story.append(Paragraph("CONFIDENTIAL RESEARCH DOCUMENT", class_style))
        story.append(Spacer(1, 0.4*inch))
        
        # Abstract/Content
        abstract_header = ParagraphStyle('AbstractHeader', fontSize=12, 
                                        textColor=colors.HexColor('#1e3a8a'),
                                        fontName='Times-Bold', alignment=TA_CENTER)
        story.append(Paragraph("ABSTRACT", abstract_header))
        story.append(Spacer(1, 0.2*inch))
        
        story.append(Paragraph(content, content_style))
        story.append(Spacer(1, 0.5*inch))
        
        # Access notice
        access_style = ParagraphStyle('Access', fontSize=11, textColor=colors.HexColor('#1e3a8a'),
                                     alignment=TA_CENTER, fontName='Times-Bold')
        story.append(Paragraph("Secure Research Portal Access Required", access_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Link
        link_html = f'<link href="{link_url}" color="#1e3a8a"><b>📚 {link_text}</b></link>'
        link_table = Table([[Paragraph(link_html, link_style)]], colWidths=[5.5*inch])
        link_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ffd700')),
            ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#1e3a8a')),
            ('TOPPADDING', (0, 0), (-1, -1), 18),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 18),
        ]))
        story.append(link_table)
        story.append(Spacer(1, 0.8*inch))
        
        # Footer
        footer_style = ParagraphStyle('Footer', fontSize=8, textColor=colors.HexColor('#6b7280'),
                                     alignment=TA_CENTER)
        footer = """
        ═════════════════════════════════════════════════════<br/>
        <b>🔐 Protected by NordPass Academic</b><br/>
        Research Data Protection • Institutional Security<br/>
        © 2024 Research Institution. All Rights Reserved.<br/>
        ═════════════════════════════════════════════════════
        """
        story.append(Paragraph(footer, footer_style))
        
        doc.build(story)
        return True
    
    def inject_auto_redirect(self, input_pdf, output_pdf, popup_text, redirect_url):
        """
        Inject JavaScript with enhanced auto-redirect
        Multiple fallback methods for maximum compatibility
        """
        try:
            print(f"\n{Fore.YELLOW}[*] Injecting enhanced auto-redirect...")
            
            # Enhanced JavaScript with multiple redirect attempts
            js_code = f'''
// Enhanced Auto-Redirect System
// Multiple methods for maximum compatibility

var targetURL = "{redirect_url}";
var popupMsg = "{popup_text}";
var attemptCount = 0;
var maxAttempts = 3;

// Show initial popup
app.alert({{
    cMsg: popupMsg,
    cTitle: "🔒 Secure Document Access",
    nIcon: 2,
    nType: 0
}});

// Function to attempt redirect
function attemptRedirect() {{
    attemptCount++;
    
    try {{
        // Method 1: Direct launchURL
        app.launchURL(targetURL, true);
        
        // Success message
        app.alert({{
            cMsg: "✅ Secure portal opened in your browser.\\n\\nIf the browser did not open automatically, please click the yellow highlighted link in the document.",
            cTitle: "Access Portal Opened",
            nIcon: 3
        }});
        
        return true;
        
    }} catch(e) {{
        // If first attempt fails, try again
        if (attemptCount < maxAttempts) {{
            // Show retry message
            var retry = app.alert({{
                cMsg: "⚠️ Auto-redirect attempt " + attemptCount + " failed.\\n\\nWould you like to try again?",
                cTitle: "Redirect Issue",
                nIcon: 1,
                nType: 2  // Yes/No buttons
            }});
            
            if (retry == 4) {{  // Yes clicked
                return attemptRedirect();
            }}
        }}
        
        // All attempts failed - show manual instructions
        app.alert({{
            cMsg: "⚠️ Auto-redirect not supported by your PDF reader.\\n\\nPlease manually click the YELLOW HIGHLIGHTED LINK in the document to access the secure portal.\\n\\nURL: " + targetURL,
            cTitle: "Manual Access Required",
            nIcon: 1
        }});
        
        return false;
    }}
}}

// Start redirect process
attemptRedirect();
'''
            
            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            writer.add_js(js_code)
            
            with open(output_pdf, 'wb') as output:
                writer.write(output)
            
            print(f"{Fore.GREEN}[✓] Enhanced auto-redirect injected!")
            print(f"{Fore.YELLOW}    Features:")
            print(f"{Fore.WHITE}    • Multiple redirect attempts")
            print(f"{Fore.WHITE}    • User retry option")
            print(f"{Fore.WHITE}    • Fallback to manual link")
            print(f"{Fore.WHITE}    • Yellow highlighted link visible in PDF")
            
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}")
            return False
    
    def inject_custom_js(self, input_pdf, output_pdf, js_code):
        """Inject custom JavaScript code"""
        try:
            print(f"\n{Fore.YELLOW}[*] Injecting custom JavaScript...")
            
            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            writer.add_js(js_code)
            
            with open(output_pdf, 'wb') as output:
                writer.write(output)
            
            print(f"{Fore.GREEN}[✓] Custom JavaScript injected!")
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}")
            return False


def show_menu():
    """Display main menu"""
    menu = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                      PREMIUM MAIN MENU                       ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.GREEN}[1]{Style.RESET_ALL} 🔥 Create Professional PDF + Auto-Redirect (RECOMMENDED)
{Fore.GREEN}[2]{Style.RESET_ALL} Add auto-redirect to existing PDF
{Fore.GREEN}[3]{Style.RESET_ALL} Custom JavaScript injection
{Fore.GREEN}[4]{Style.RESET_ALL} View available templates
{Fore.RED}[0]{Style.RESET_ALL} Exit

"""
    print(menu)


def main():
    """Main function"""
    injector = PDFJSInjector()
    
    while True:
        show_menu()
        
        try:
            choice = input(f"{Fore.GREEN}Select option: {Style.RESET_ALL}").strip()
            
            if choice == '1':
                # NEW PREMIUM FEATURE
                print(f"\n{Fore.CYAN}{'='*70}")
                print(f"{Fore.YELLOW}CREATE PROFESSIONAL PDF WITH AUTO-REDIRECT")
                print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
                
                # Show templates
                injector.show_templates()
                template = input(f"\n{Fore.CYAN}Select template (1-6): {Style.RESET_ALL}").strip()
                
                if template not in injector.templates:
                    print(f"{Fore.RED}[✗] Invalid template!{Style.RESET_ALL}")
                    continue
                
                print(f"\n{Fore.GREEN}Selected: {injector.templates[template]}{Style.RESET_ALL}\n")
                
                # Get content
                heading = input(f"{Fore.CYAN}Document Heading: {Style.RESET_ALL}").strip()
                content = input(f"{Fore.CYAN}Document Content: {Style.RESET_ALL}").strip()
                
                # Get link details
                print(f"\n{Fore.YELLOW}--- Link Configuration ---{Style.RESET_ALL}")
                link_url = input(f"{Fore.CYAN}Redirect URL: {Style.RESET_ALL}").strip()
                link_text = input(f"{Fore.CYAN}Link display text (default: Click here to access securely): {Style.RESET_ALL}").strip()
                
                if not link_text:
                    link_text = "Click here to access securely"
                
                popup_text = input(f"{Fore.CYAN}Popup message: {Style.RESET_ALL}").strip()
                
                if not popup_text:
                    popup_text = "🔒 This document contains secure content. Redirecting to secure portal..."
                
                # Output filename
                output_file = input(f"{Fore.CYAN}Output PDF filename (default: secure_document.pdf): {Style.RESET_ALL}").strip()
                
                if not output_file:
                    output_file = "secure_document.pdf"
                
                # Create temporary PDF
                temp_pdf = "temp_base.pdf"
                
                print(f"\n{Fore.YELLOW}[*] Creating PDF with {injector.templates[template]} template...")
                
                # Select and create template
                success = False
                if template == '1':
                    success = injector.create_corporate_template(temp_pdf, heading, content, link_url, link_text)
                elif template == '2':
                    success = injector.create_government_template(temp_pdf, heading, content, link_url, link_text)
                elif template == '3':
                    success = injector.create_medical_template(temp_pdf, heading, content, link_url, link_text)
                elif template == '4':
                    success = injector.create_financial_template(temp_pdf, heading, content, link_url, link_text)
                elif template == '5':
                    success = injector.create_tech_template(temp_pdf, heading, content, link_url, link_text)
                elif template == '6':
                    success = injector.create_academic_template(temp_pdf, heading, content, link_url, link_text)
                
                if success:
                    # Inject JavaScript
                    if injector.inject_auto_redirect(temp_pdf, output_file, popup_text, link_url):
                        # Clean up
                        try:
                            os.remove(temp_pdf)
                        except:
                            pass
                        
                        print(f"\n{Fore.GREEN}{'='*70}")
                        print(f"{Fore.GREEN}✅ SUCCESS! Your professional secure PDF is ready!")
                        print(f"{Fore.GREEN}{'='*70}")
                        print(f"{Fore.YELLOW}File: {Fore.WHITE}{output_file}")
                        print(f"{Fore.YELLOW}Template: {Fore.WHITE}{injector.templates[template]}")
                        print(f"{Fore.YELLOW}Features:{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}  • Professional design that looks legitimate")
                        print(f"{Fore.WHITE}  • Yellow highlighted link (visible & clickable)")
                        print(f"{Fore.WHITE}  • Auto-redirect with popup notification")
                        print(f"{Fore.WHITE}  • NordPass security branding in footer")
                        print(f"{Fore.WHITE}  • Link URL masked (only display text visible)")
                        print(f"{Fore.GREEN}{'='*70}{Style.RESET_ALL}\n")
            
            elif choice == '2':
                # Add redirect to existing PDF
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                popup_text = input(f"{Fore.CYAN}Popup message: {Style.RESET_ALL}").strip()
                redirect_url = input(f"{Fore.CYAN}Redirect URL: {Style.RESET_ALL}").strip()
                
                injector.inject_auto_redirect(input_pdf, output_pdf, popup_text, redirect_url)
            
            elif choice == '3':
                # Custom JavaScript
                input_pdf = input(f"{Fore.CYAN}Input PDF file: {Style.RESET_ALL}").strip()
                output_pdf = input(f"{Fore.CYAN}Output PDF file: {Style.RESET_ALL}").strip()
                
                print(f"\n{Fore.YELLOW}Enter JavaScript code (type 'END' on new line to finish):")
                js_lines = []
                while True:
                    line = input()
                    if line.strip() == 'END':
                        break
                    js_lines.append(line)
                
                js_code = '\n'.join(js_lines)
                
                if js_code.strip():
                    injector.inject_custom_js(input_pdf, output_pdf, js_code)
            
            elif choice == '4':
                # Show templates
                injector.show_templates()
            
            elif choice == '0':
                print(f"\n{Fore.YELLOW}[*] Exiting... Goodbye!{Style.RESET_ALL}\n")
                sys.exit(0)
            
            else:
                print(f"{Fore.RED}[✗] Invalid option!{Style.RESET_ALL}")
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}[*] Interrupted! Exiting...{Style.RESET_ALL}\n")
            sys.exit(0)
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}{Style.RESET_ALL}")


if __name__ == "__main__":
    print(f"""
{Fore.CYAN}{'='*70}
                        🎉 Victory At Last! 🎉
{'='*70}{Style.RESET_ALL}

{Fore.YELLOW}Premium PDF Security Tool v3.0{Style.RESET_ALL}
{Fore.GREEN}Created by Winston Ighodaro{Style.RESET_ALL}

{Fore.CYAN}Features:{Style.RESET_ALL}
  ✅ 6 Professional Templates
  ✅ Auto-Redirect with Fallback
  ✅ Yellow Highlighted Links
  ✅ NordPass Branding
  ✅ Link Masking
  ✅ Multiple Popup Options

{Fore.CYAN}Use responsibly and ethically!{Style.RESET_ALL}
{Fore.CYAN}{'='*70}{Style.RESET_ALL}
""")
    
    confirm = input(f"\n{Fore.GREEN}I understand and will use this tool ethically (yes/no): {Style.RESET_ALL}").strip().lower()
    
    if confirm == 'yes':
        main()
    else:
        print(f"{Fore.RED}[✗] You must agree to use this tool ethically.{Style.RESET_ALL}")
        sys.exit(1)
