# -*- coding: utf-8 -*-
import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# --- Register Fonts with Turkish Character Support ---
FONT_REGULAR_PATH = '/System/Library/Fonts/Supplemental/Arial.ttf'
FONT_BOLD_PATH = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
if not os.path.exists(FONT_REGULAR_PATH):
    # Linux: Liberation Sans is metric-compatible with Arial
    FONT_REGULAR_PATH = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
    FONT_BOLD_PATH = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'

try:
    pdfmetrics.registerFont(TTFont('Arial', FONT_REGULAR_PATH))
    pdfmetrics.registerFont(TTFont('Arial-Bold', FONT_BOLD_PATH))
    font_name = 'Arial'
    font_bold = 'Arial-Bold'
except Exception as e:
    print(f"Error registering fonts: {e}. Falling back to default fonts.")
    font_name = 'Helvetica'
    font_bold = 'Helvetica-Bold'


# --- Custom Canvas Callback Functions for Headers & Footers (Midnight Elegance Theme) ---
def draw_cover(canvas, doc):
    canvas.saveState()
    # Draw background color
    canvas.setFillColor(colors.HexColor('#090D16'))
    canvas.rect(0, 0, doc.pagesize[0], doc.pagesize[1], fill=1, stroke=0)
    
    # Draw geometric design lines (Gold)
    canvas.setStrokeColor(colors.HexColor('#C5A880'))
    canvas.setLineWidth(1.5)
    canvas.line(40, 40, doc.pagesize[0] - 40, 40)
    canvas.line(40, 40, 40, doc.pagesize[1] - 40)
    canvas.line(doc.pagesize[0] - 40, 40, doc.pagesize[0] - 40, doc.pagesize[1] - 40)
    canvas.line(40, doc.pagesize[1] - 40, doc.pagesize[0] - 40, doc.pagesize[1] - 40)
    
    # Subtle decorative inner gold frame
    canvas.setLineWidth(0.5)
    canvas.line(46, 46, doc.pagesize[0] - 46, 46)
    canvas.line(46, 46, 46, doc.pagesize[1] - 46)
    canvas.line(doc.pagesize[0] - 46, 46, doc.pagesize[0] - 46, doc.pagesize[1] - 46)
    canvas.line(46, doc.pagesize[1] - 46, doc.pagesize[0] - 46, doc.pagesize[1] - 46)
    
    canvas.restoreState()

def draw_later(canvas, doc):
    canvas.saveState()
    # Header
    canvas.setFont('Arial', 8)
    canvas.setFillColor(colors.HexColor('#64748B'))
    canvas.drawString(54, doc.pagesize[1] - 36, "LEVENT POLAT HUKUK & DANIŞMANLIK")
    canvas.drawRightString(doc.pagesize[0] - 54, doc.pagesize[1] - 36, "KURUMSAL TANITIM DOSYASI")
    
    # Header line (Gold)
    canvas.setStrokeColor(colors.HexColor('#C5A880'))
    canvas.setLineWidth(0.75)
    canvas.line(54, doc.pagesize[1] - 42, doc.pagesize[0] - 54, doc.pagesize[1] - 42)
    
    # Footer line (Slate)
    canvas.setStrokeColor(colors.HexColor('#E2E8F0'))
    canvas.setLineWidth(0.5)
    canvas.line(54, 45, doc.pagesize[0] - 54, 45)
    
    # Footer
    canvas.drawString(54, 30, "Adres: Hürriyet Mah. Dr. Cemil Bengü Cad. Ata Plaza No:3 Kat:1 D:4-5 Kağıthane/İstanbul")
    canvas.drawRightString(doc.pagesize[0] - 54, 30, f"Sayfa {doc.page}")
    canvas.restoreState()


def build_corporate_pdf(output_path):
    # Set page layout margins
    doc = SimpleDocTemplate(output_path, pagesize=A4, leftMargin=54, rightMargin=54, topMargin=72, bottomMargin=72)
    
    styles = getSampleStyleSheet()
    
    # Custom typography styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=24,
        textColor=colors.HexColor('#F8FAFC'),
        leading=30,
        alignment=1, # Center
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=12,
        textColor=colors.HexColor('#C5A880'),
        leading=16,
        alignment=1, # Center
        spaceAfter=40
    )
    
    cover_meta_style = ParagraphStyle(
        'CoverMeta',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=10,
        textColor=colors.HexColor('#94A3B8'),
        leading=14,
        alignment=1, # Center
    )
    
    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=18,
        textColor=colors.HexColor('#0F172A'),
        leading=22,
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=11,
        textColor=colors.HexColor('#8A6D3B'),
        leading=14,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=9.5,
        textColor=colors.HexColor('#334155'),
        leading=14.5,
        spaceAfter=8
    )
    
    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=9,
        textColor=colors.HexColor('#334155'),
        leading=13
    )
    
    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=9.5,
        textColor=colors.HexColor('#0F172A'),
        leading=13
    )

    flowables = []

    # ==========================================
    # PAGE 1: COVER PAGE
    # ==========================================
    flowables.append(Spacer(1, 120))
    
    # Firm Title
    logo_style = ParagraphStyle(
        'CoverLogo',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=28,
        textColor=colors.HexColor('#C5A880'),
        leading=32,
        alignment=1,
        spaceAfter=6
    )
    flowables.append(Paragraph("LEVENT POLAT", logo_style))
    
    logo_sub = ParagraphStyle(
        'CoverLogoSub',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=11,
        textColor=colors.HexColor('#F8FAFC'),
        leading=14,
        alignment=1,
        spaceAfter=100
    )
    flowables.append(Paragraph("HUKUK &amp; DANIŞMANLIK", logo_sub))
    
    # Title & Subtitle
    flowables.append(Paragraph("KURUMSAL TANITIM DOSYASI<br/>VE FAALİYET ALANLARI PORTFÖYÜ", title_style))
    flowables.append(Paragraph("Çeyrek Asırlık Köklü Dava Tecrübesi ile Önleyici ve Aktif Hukuk Çözümleri", subtitle_style))
    
    flowables.append(Spacer(1, 120))
    
    # Credentials at bottom
    flowables.append(Paragraph("<b>Levent Polat Hukuk Bürosu</b><br/>Bağımsız Kurumsal Hukuk &amp; Arabuluculuk Hizmetleri", cover_meta_style))
    flowables.append(Spacer(1, 10))
    flowables.append(Paragraph("İstanbul, 2026", cover_meta_style))
    
    flowables.append(PageBreak())

    # ==========================================
    # PAGE 2: HAKKIMIZDA & VİZYON
    # ==========================================
    flowables.append(Paragraph("Hakkımızda", h1_style))
    
    p_about_1 = (
        "Hukuk Büromuz; kurulduğu günden bu yana ağırlıklı olarak özel hukuk tüzel kişilerine, banka ve finans "
        "kurumları ile sigorta sektörüne ulusal ve uluslararası standartlarda hukuki danışmanlık hizmetleri "
        "sunan bağımsız bir hukuk bürosudur. Çeyrek asırlık köklü dava tecrübesi ile çok uluslu şirketlerdeki üst düzey "
        "hukuk yöneticiliği birikimini güç birliğine dönüştüren büromuz, ticari ihtilafları doğmadan bertaraf etmeyi ve "
        "kriz anlarında şirketleri koruyan stratejiler üretmeyi temel felsefe edinmiştir."
    )
    flowables.append(Paragraph(p_about_1, body_style))
    
    p_about_2 = (
        "Uzman ekibimiz, stajyer kadromuz ve idari destek personelimiz ile müvekkillerimizin iş dünyası odaklı (business-oriented) "
        "hukuki danışmanlık beklentilerini karşılamaktayız. Çalışmalarımızda sadece mevcut uyuşmazlıkları çözmeyi değil, "
        "müvekkil şirketlerimizin ticari güvenliğini ve faaliyet sürekliliğini en üst düzeyde koruyan <b>'Önleyici Hukuk'</b> "
        "stratejilerini kurgulamayı amaçlıyoruz."
    )
    flowables.append(Paragraph(p_about_2, body_style))
    
    flowables.append(Spacer(1, 10))
    flowables.append(Paragraph("Kurumsal Vizyonumuz ve Çalışma Prensiplerimiz", h1_style))
    
    p_vision_1 = (
        "<b>• Business Odaklı Yaklaşım:</b> Büromuzun ulusal ve uluslararası dev şirketlerin yönetim kurulları nezdinde "
        "üstlendiği avukatlık ve hukuk direktörlüğü birikimi sayesinde, hukuki süreçleri yalnızca teorik mevzuat düzeyinde değil, "
        "ticari menfaatleri ve işletme lojistiğini gözeterek yönetiyoruz."
    )
    flowables.append(Paragraph(p_vision_1, body_style))
    
    p_vision_2 = (
        "<b>• Önleyici Hukuk Yönetimi:</b> Sözleşmelerin taslak aşamasından imza sürecine kadar müzakere yönetimi, risk analizlerinin "
        "düzenli raporlanması ve kurumsal evrak denetimleriyle uyuşmazlıkların ortaya çıkma olasılığını en aza indiriyoruz."
    )
    flowables.append(Paragraph(p_vision_2, body_style))
    
    p_vision_3 = (
        "<b>• Kriz Yönetimi ve Koruma Kalkanı:</b> Şirketlerin beklenmedik likidite uyuşmazlıkları ve icra tehditleriyle karşılaştığı "
        "anlarda, Konkordato Komiserliği yetkinliğimiz ve finansal yeniden yapılandırma deneyimimiz ile üretimin devamlılığını güvenceye "
        "alan yasal koruma tedbirlerini devreye alıyoruz."
    )
    flowables.append(Paragraph(p_vision_3, body_style))
    
    flowables.append(PageBreak())

    # ==========================================
    # PAGE 3: FAALİYET ALANLARIMIZ
    # ==========================================
    flowables.append(Paragraph("Temel Faaliyet Alanlarımız", h1_style))
    
    faaliyet_intro = (
        "Büromuz, kurumsal şirketlerin günlük ticari operasyonlarından kaynaklanan tüm özel hukuk ve idare hukuku "
        "uyuşmazlıklarında uzman kadrosuyla temsil ve danışmanlık hizmeti sunmaktadır:"
    )
    flowables.append(Paragraph(faaliyet_intro, body_style))
    flowables.append(Spacer(1, 5))
    
    # 2-column table for activities
    areas_data = [
        [
            Paragraph("<b>Şirketler Hukuku &amp; Danışmanlık</b>", h2_style),
            Paragraph("<b>Sözleşmeler Hukuku</b>", h2_style)
        ],
        [
            Paragraph("Şirketlerin kuruluş, birleşme, devralma, yönetim kurulu işlemleri ve genel kurul süreçlerinin yasal takibi. Hukuki risk analiz raporlarının periyodik hazırlanması ve temsil hizmetleri.", table_cell_style),
            Paragraph("Ticari sözleşmelerin hazırlanması, yabancı sözleşmelerin revizyonu, sözleşme müzakere süreçlerinin yönetimi ve yasal uyuşmazlık risklerinin bertaraf edilmesi.", table_cell_style)
        ],
        [
            Paragraph("<b>Finansal Restorasyon &amp; Konkordato</b>", h2_style),
            Paragraph("<b>İcra ve İflas Hukuku</b>", h2_style)
        ],
        [
            Paragraph("Resmi Konkordato Komiserliği yetki belgemiz ışığında; konkordato ön projelerinin komiser titizliğiyle hazırlanması, mühlet kararları ve tasdik süreçlerinin eksiksiz yönetimi.", table_cell_style),
            Paragraph("Alacak tahsili amacıyla icra takiplerinin başlatılması, borçlu malvarlığı araştırmaları, menkul, gayrimenkul ve hak alacak hacizleri, iflas davaları ve ihale fesihleri.", table_cell_style)
        ],
        [
            Paragraph("<b>İş ve Sosyal Güvenlik Hukuku</b>", h2_style),
            Paragraph("<b>Sigorta Hukuku</b>", h2_style)
        ],
        [
            Paragraph("Toplu iş sözleşmelerinin yönetimi, işe iade ve alacak davaları, iş kazalarından kaynaklanan sorumluluk davaları ve insan kaynakları süreçlerinin hukuki yapılandırılması.", table_cell_style),
            Paragraph("Rücu davaları, halefiyetten doğan uyuşmazlıklar, hasar tazminat dosyalarının takibi, tahkim komisyonu başvuruları ile deniz sigorta ve taşıma hukuku uyuşmazlıkları.", table_cell_style)
        ],
        [
            Paragraph("<b>Fikri ve Sınai Mülkiyet Hukuku</b>", h2_style),
            Paragraph("<b>Gayrimenkul &amp; İnşaat Hukuku</b>", h2_style)
        ],
        [
            Paragraph("Marka, patent, faydalı model ve endüstriyel tasarımların tescili, taklit ürün ve sınaî hak ihlali davaları, marka vekilliği işlemleri ve telif hakları korunması.", table_cell_style),
            Paragraph("Tapu ve belediye nezdinde gayrimenkul tespiti, kat karşılığı inşaat ve kentsel dönüşüm sözleşmeleri, kira tahliye davaları ve kamulaştırma bedel tespit davaları.", table_cell_style)
        ],
        [
            Paragraph("<b>İdare ve Vergi Hukuku</b>", h2_style),
            Paragraph("<b>Ticari Ceza Hukuku</b>", h2_style)
        ],
        [
            Paragraph("İdari işlemlerin iptali ve tam yargı (tazminat) davaları, idari para cezaları itirazları, kamu ihale mevzuatı uyuşmazlıkları ve kamulaştırmasız el atma davaları.", table_cell_style),
            Paragraph("Ticari ceza, icra ceza, sınaî hak ihlali ve iş kazalarından kaynaklanan cezai sorumluluk risklerine karşı soruşturma aşamasından infaza kadar savunma ve müdafilik.", table_cell_style)
        ]
    ]

    col_w = doc.width / 2.0
    t_areas = Table(areas_data, colWidths=[col_w, col_w])
    t_areas.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
    ]))
    
    flowables.append(t_areas)
    flowables.append(PageBreak())

    # ==========================================
    # PAGE 4: REFERANSLAR & İLETİŞİM
    # ==========================================
    flowables.append(Paragraph("Kurumsal Referanslarımız", h1_style))
    
    ref_intro = (
        "Büromuzun geçmişte ve günümüzde ulusal ve uluslararası ölçekte danışmanlık, avukatlık "
        "ve yöneticilik düzeyinde hizmet sunduğu prestijli kurumlardan bazıları aşağıda sunulmuştur:"
    )
    flowables.append(Paragraph(ref_intro, body_style))
    flowables.append(Spacer(1, 5))
    
    # 2-column list of references
    ref_data = [
        [
            Paragraph("<b>GIDA / CAFE SEKTÖRÜ</b>", table_header_style),
            Paragraph("<b>GAYRİMENKUL / İNŞAAT / SANAYİ</b>", table_header_style)
        ],
        [
            Paragraph("• Perfetti Van Melle Gıda San. ve Tic. A.Ş.<br/>"
                      "• Perfetti Van Melle Group B.V. (Global)<br/>"
                      "• BTA Unlu Mamuller A.Ş. (TAV Catering)<br/>"
                      "• Dem İlaç Sanayi ve Ticaret A.Ş.<br/>"
                      "• Anadolu Balıkçılık A.Ş.", table_cell_style),
            
            Paragraph("• Metro Properties Gayrimenkul Yatırım A.Ş.<br/>"
                      "• MP Gayrimenkul Yönetim Hizmetleri A.Ş.<br/>"
                      "• Bisam Cephe Yapı Sistemleri A.Ş.<br/>"
                      "• Mod Tasarım / CBN Lojistik<br/>"
                      "• Artstyle Mimarlık / Ars Mimarlık", table_cell_style)
        ],
        [
            Paragraph("<b>SİGORTA / MEDYA / KAMU SEKTÖRÜ</b>", table_header_style),
            Paragraph("<b>TURİZM / PERAKENDE / DİĞER</b>", table_header_style)
        ],
        [
            Paragraph("• Sosyal Güvenlik Kurumu (SGK)<br/>"
                      "• Türkiye Sigorta A.Ş.<br/>"
                      "• HDI Sigorta A.Ş.<br/>"
                      "• Ciner Grubu Medya ve Enerji Firmaları", table_cell_style),
            
            Paragraph("• ETS Turizm / Voyage Otelleri<br/>"
                      "• Metro AG Perakende Grubu<br/>"
                      "• British American Tobacco A.Ş.<br/>"
                      "• Int Teknoloji A.Ş.", table_cell_style)
        ]
    ]

    t_ref = Table(ref_data, colWidths=[col_w, col_w])
    t_ref.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BACKGROUND', (0,0), (0,0), colors.HexColor('#F8FAFC')),
        ('BACKGROUND', (1,0), (1,0), colors.HexColor('#F8FAFC')),
        ('BACKGROUND', (0,2), (0,2), colors.HexColor('#F8FAFC')),
        ('BACKGROUND', (1,2), (1,2), colors.HexColor('#F8FAFC')),
        ('LINEBELOW', (0,1), (-1,1), 1, colors.HexColor('#C5A880')),
        ('LINEBELOW', (0,3), (-1,3), 1, colors.HexColor('#C5A880')),
    ]))
    
    flowables.append(t_ref)
    
    flowables.append(Spacer(1, 20))
    flowables.append(Paragraph("İletişim ve Randevu Bilgileri", h1_style))
    
    contact_data = [
        [
            Paragraph("<b>Adres:</b>", body_style),
            Paragraph("Hürriyet Mah. Dr. Cemil Bengü Cad. Ata Plaza No: 3, Kat: 1, D: 4-5, 34403 Kağıthane / İstanbul", body_style)
        ],
        [
            Paragraph("<b>Telefon:</b>", body_style),
            Paragraph("0 212 660 47 07  |  Gsm: 0 532 465 23 80", body_style)
        ],
        [
            Paragraph("<b>E-Posta:</b>", body_style),
            Paragraph("avleventpolat@gmail.com  |  Web: www.leventpolat.com.tr", body_style)
        ]
    ]
    
    t_contact = Table(contact_data, colWidths=[70, doc.width - 70])
    t_contact.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#F1F5F9')),
    ]))
    flowables.append(t_contact)
    
    flowables.append(Spacer(1, 15))
    
    legal_warning_style = ParagraphStyle(
        'Warning',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=8,
        textColor=colors.HexColor('#64748B'),
        leading=11,
    )
    flowables.append(Paragraph(
        "<i>* YASAL UYARI: Bu tanıtım dosyası Türkiye Barolar Birliği'nin Reklam Yasağı Yönetmeliği (Resmi Gazete No. 25296) "
        "çerçevesinde, sadece mevcut ve potansiyel kurumsal müvekkillere büronun kurumsal yapısı, faaliyet alanları ve mesleki tecrübeleri "
        "hakkında bilgi vermek amacıyla yasal sınırlar dahilinde hazırlanmıştır.</i>", 
        legal_warning_style
    ))

    # Build PDF
    doc.build(flowables, onFirstPage=draw_cover, onLaterPages=draw_later)
    print(f"Corporate PDF Successfully generated at {output_path}")


if __name__ == "__main__":
    output_file = "assets/kurumsal_tanitim_rehberi.pdf"
    if len(sys.argv) > 1:
        output_file = sys.argv[1]
    
    # Ensure directories exist
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    build_corporate_pdf(output_file)
