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

try:
    pdfmetrics.registerFont(TTFont('Arial', FONT_REGULAR_PATH))
    pdfmetrics.registerFont(TTFont('Arial-Bold', FONT_BOLD_PATH))
    font_name = 'Arial'
    font_bold = 'Arial-Bold'
except Exception as e:
    print(f"Error registering fonts: {e}. Falling back to default fonts (Turkish characters might not render).")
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
    canvas.drawString(54, doc.pagesize[1] - 36, "POLAT & DURMUŞ HUKUK & DANIŞMANLIK")
    canvas.drawRightString(doc.pagesize[0] - 54, doc.pagesize[1] - 36, "ŞİRKETLER İÇİN KONKORDATO REHBERİ")
    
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


def build_pdf(output_path):
    # Set page layout margins using standard SimpleDocTemplate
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
        fontSize=13,
        textColor=colors.HexColor('#C5A880'),
        leading=18,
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
        fontSize=13,
        textColor=colors.HexColor('#8A6D3B'),
        leading=16,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=10,
        textColor=colors.HexColor('#334155'),
        leading=15,
        spaceAfter=8
    )
    
    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=9.5,
        textColor=colors.HexColor('#334155'),
        leading=14,
        leftIndent=15,
        spaceAfter=6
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
    flowables.append(Paragraph("POLAT &amp; DURMUŞ", logo_style))
    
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
    flowables.append(Paragraph("ŞİRKETLER İÇİN KONKORDATO SÜRECİ<br/>VE HUKUKİ YOL HARİTASI REHBERİ", title_style))
    flowables.append(Paragraph("Önleyici Hukuk ve Finansal Yeniden Yapılandırma Perspektifiyle Koruma Zırhı", subtitle_style))
    
    flowables.append(Spacer(1, 120))
    
    # Credentials at bottom
    flowables.append(Paragraph("<b>Av. Levent Polat &amp; Av. Emre Durmuş</b><br/>Resmi Konkordato Komiserleri &amp; Uzman Arabulucular", cover_meta_style))
    flowables.append(Spacer(1, 10))
    flowables.append(Paragraph("İstanbul, 2026", cover_meta_style))
    
    flowables.append(PageBreak())

    # ==========================================
    # PAGE 2: CORPORATE VISION & TRUSTEE ADVANTAGE
    # ==========================================
    flowables.append(Paragraph("Kurumsal Vizyonumuz: Önleyici Hukuk", h1_style))
    
    intro_p1 = (
        "Küresel ve bölgesel krizlerin, özellikle tedarik zincirlerini ve finansal piyasaları derinden sarsan "
        "jeopolitik çatışmaların yarattığı makroekonomik dalgalanmalar, en güçlü sanayi yatırımlarını dahi "
        "beklenmedik likidite darboğazlarına sürükleyebilmektedir. Şirketlerin karşılaştığı icra tehditleri, "
        "çoğu zaman malvarlığı yetersizliğinden değil, konjonktürel bir vade ve nakit akışı uyuşmazlığından "
        "kaynaklanmaktadır. Bu noktada hukukun sunduğu en güçlü koruma kalkanı, üretimin ve istihdamın "
        "devamlılığını merkeze alan <b>Konkordato</b> kurumudur."
    )
    flowables.append(Paragraph(intro_p1, body_style))
    
    intro_p2 = (
        "Polat &amp; Durmuş Hukuk Bürosu; özel şirketlere, banka ve finans kurumlarına ile sigorta sektörüne "
        "ulusal ve uluslararası standartlarda <b>'Önleyici ve Aktif Hukuk'</b> hizmeti sunan bağımsız bir hukuk bürosudur. "
        "Çeyrek asırlık köklü dava tecrübesi ile çok uluslu şirketlerdeki üst düzey hukuk yöneticiliği birikimini "
        "güç birliğine dönüştüren büromuz, ticari ihtilafları doğmadan bertaraf etmeyi ve kriz anlarında şirketleri "
        "koruyan stratejiler üretmeyi temel felsefe edinmiştir. Amacımız sadece dava takip etmek değil, şirketinizin "
        "maruz kaldığı hukuki ve finansal taarruzu durdurmak, üretim bantlarının kesintisiz çalışmasını sağlamak ve "
        "alacaklılarla sürdürülebilir bir ticari zeminde uzlaşmaktır."
    )
    flowables.append(Paragraph(intro_p2, body_style))
    
    flowables.append(Spacer(1, 10))
    flowables.append(Paragraph("Resmi Konkordato Komiserliği Yetkinliğimiz", h1_style))
    
    trustee_p1 = (
        "Bu süreçte şirketinizin en büyük güvencesi, her iki ortak avukatın da resmi <b>Konkordato Komiseri</b> yetkisine "
        "ve sertifikasyonuna sahip olmasıdır. Bu yetkinlik, süreci sıradan bir taraf vekili gibi değil, doğrudan "
        "'denetleyen ve karar veren merciin' perspektifiyle yönetmemizi sağlar."
    )
    flowables.append(Paragraph(trustee_p1, body_style))
    
    flowables.append(Paragraph("<b>• Komiser Gözüyle Ön Denetim:</b> Mahkemenin atayacağı komiser heyetinin projeyi hangi teknik ve hukuki kriterlere göre denetleyeceğini çok iyi biliyoruz. Şirketinizin 'Konkordato Ön Projesi', daha mahkemeye sunulmadan önce tarafımızca bir komiser titizliğiyle denetlenecek, muhtemel ret gerekçeleri önceden bertaraf edilerek onaylanması hukuken garanti altına alınacak şekilde kurgulanacaktır.", bullet_style))
    flowables.append(Paragraph("<b>• Alacaklılar Masasında Yüksek Güvenilirlik:</b> Kurumsal şirketlerle olan uzun yıllara dayalı çalışma geçmişimiz, bankalar ve sigorta şirketleri ile müzakere süreçlerinde projeye onay verilmesi için gereken kanuni çoğunluğun (İİK m.302) sağlanmasında ikna gücümüzün temelini oluşturur.", bullet_style))
    flowables.append(Paragraph("<b>• Teknik ve Hukuki Köprü:</b> Süreç boyunca mahkemenin atadığı komiser heyeti ile şirket yönetiminiz arasında hukuki köprüyü kuruyor, günlük ticari faaliyetlerin mühlet kararlarına uygun şekilde aksamadan yürümesini yasal çerçevede denetliyoruz.", bullet_style))
    
    flowables.append(PageBreak())

    # ==========================================
    # PAGE 3: 5 STAGES OF CONCORDAT
    # ==========================================
    flowables.append(Paragraph("Konkordato Süreci Hukuki Yol Haritası ve İşlem Adımları", h1_style))
    
    roadmap_intro = (
        "Konkordato süreci, şirketinizin finansal mimarisinin hukuki bir koruma zırhıyla yeniden inşa edilmesini "
        "kapsayan ve İcra ve İflas Kanunu (İİK) çerçevesinde yürütülen 5 temel aşamadan oluşmaktadır:"
    )
    flowables.append(Paragraph(roadmap_intro, body_style))
    flowables.append(Spacer(1, 5))
    
    # 5 Stages details styled inside tables
    stages_data = [
        [
            Paragraph("<b>AŞAMA 1: Ön Hazırlık, Denetim ve Konkordato Ön Projesinin İnşası (0 - 30 Gün)</b>", h2_style),
        ],
        [
            Paragraph("• <b>Mali Durum Tespiti:</b> Bağımsız denetim kuruluşları ve mali müşavirlerinizle koordineli çalışılarak şirket bilançosunun, mizanının ve nakit akış tablolarının konkordato mevzuatına (İİK m.286) uygun hale getirilmesi.<br/>"
                      "• <b>Ön Projenin Yazımı:</b> Komiserlik tecrübemiz ışığında; borçların ne oranda tenzil edileceği veya ne kadar süreyle vadelendirileceği, bu süreçte üretimin nasıl finanse edileceği gibi detayları içeren, mahkemeyi ve alacaklıları ikna edecek ana strateji belgesinin (Konkordato Ön Projesi) tarafımızca kaleme alınması.", body_style)
        ],
        [
            Paragraph("<b>AŞAMA 2: Dava İkamesi ve 'Geçici Mühlet' Kararının Alınması (1. Ay)</b>", h2_style),
        ],
        [
            Paragraph("• <b>Davanın Açılması:</b> Yetkili Asliye Ticaret Mahkemesi nezdinde davanın ikame edilmesi.<br/>"
                      "• <b>Tedbir ve İcraların Durdurulması:</b> Dava açılışı ile birlikte, şirket aleyhine başlatılmış tüm icra takiplerinin durdurulması, rehinli alacaklıların muhafaza işlemlerinin engellenmesi için acil ihtiyati tedbir kararlarının alınması.<br/>"
                      "• <b>Geçici Mühlet Alımı:</b> Mahkemece şirkete 3 aylık (gerekirse +2 ay uzatmalı) Geçici Mühlet ve koruma kalkanı verilmesi, geçici komiser heyetinin atanması.", body_style)
        ],
        [
            Paragraph("<b>AŞAMA 3: Komiser Heyeti ile Yönetim ve 'Kesin Mühlet' (3. - 15. Aylar)</b>", h2_style),
        ],
        [
            Paragraph("• <b>Mühlet Koşullarına Uyum:</b> Atanan komiser heyeti ile şirket yönetimi arasındaki hukuki diyaloğun yönetilmesi. Günlük ticari faaliyetlerin mühlet kararlarına uygunluğunun hukuki denetimi.<br/>"
                      "• <b>Kesin Mühlet Kararı:</b> Mahkemede yapılacak duruşmada, projenin başarıya ulaşma ihtimalinin raporlar ile ispatlanarak 1 yıllık (gerekirse +6 ay uzatmalı) Kesin Mühlet kararının alınması.", body_style)
        ],
        [
            Paragraph("<b>AŞAMA 4: Alacaklılar Toplantısı ve Müzakere Süreci</b>", h2_style),
        ],
        [
            Paragraph("• <b>Alacak Kayıtları ve Revizyon:</b> Alacaklıların davet edilerek alacaklarının kaydedilmesi ve komiserlik denetiminde projenin revize edilmesi.<br/>"
                      "• <b>Müzakere ve Kanuni Çoğunluk:</b> Bankalar, sigorta şirketleri ve diğer ticari alacaklılarla masaya oturularak projenin yasal kabulü için gereken kanuni çoğunluğun (İİK m.302 uyarınca alacaklı sayısı ve borç tutarı yarıdan fazlası) sağlanmasına yönelik ikna ve müzakere sürecinin yürütülmesi.", body_style)
        ],
        [
            Paragraph("<b>AŞAMA 5: Mahkemece Tasdik ve Kapanış</b>", h2_style),
        ],
        [
            Paragraph("• <b>Tasdik Duruşması:</b> Alacaklılar tarafından kabul edilen projenin, Asliye Ticaret Mahkemesi tarafından incelenmesi, komiser raporlarının sunulması ve onaylanması (Tasdik).<br/>"
                      "• <b>Uygulama ve Kapanış:</b> Tasdik kararı ile birlikte şirketin yeni yapılandırılmış borç ödeme planı çerçevesinde yasal korumalı şekilde ticari hayatına güçlü bir şekilde devam etmesi.", body_style)
        ]
    ]

    t = Table(stages_data, colWidths=[doc.width])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#F1F5F9')),
    ]))
    
    flowables.append(t)
    flowables.append(PageBreak())

    # ==========================================
    # PAGE 4: TEAM PROFILE & CONTACT DETAILS
    # ==========================================
    flowables.append(Paragraph("Uzman Kadromuz", h1_style))
    
    # Partner 1 info
    flowables.append(Paragraph("<b>Av. Levent Polat (Kurucu Ortak)</b>", h2_style))
    p1_bio = (
        "1978 doğumlu olup, 2001 yılında Marmara Üniversitesi Hukuk Fakültesi'nden mezun olmuştur. "
        "Marmara Üniversitesi Sosyal Bilimler Enstitüsü Kamu Hukuku Bölümünde Yüksek Lisans (LL.M.) "
        "öğrenimini tamamlamıştır. İstanbul Barosu üyesi olup (Sicil No: 27668), 25 yılı aşkın dava ve "
        "kurumsal hukuk danışmanlığı tecrübesine sahiptir. Adalet Bakanlığı nezdinde sicile kayıtlı resmi "
        "<b>Konkordato Komiseri</b> ve Uzman Arabulucudur (Ticaret, İş ve Tüketici Hukuku). Ayrıca Türk Patent "
        "Enstitüsü nezdinde tescilli Marka Vekilidir. İstanbul Barosu Sigorta Hukuku ve İş Hukuku komisyonlarında "
        "aktif görev almaktadır."
    )
    flowables.append(Paragraph(p1_bio, body_style))
    
    # Partner 2 info
    flowables.append(Paragraph("<b>Av. Emre Durmuş (Kurucu Ortak)</b>", h2_style))
    p2_bio = (
        "İstanbul Barosu'na kayıtlı olup, kurumsal şirketler hukuku, bankacılık ve finans hukuku ile "
        "icra ve iflas mevzuatından kaynaklanan ticari uyuşmazlıklarda uzmanlaşmıştır. Adalet Bakanlığı "
        "siciline kayıtlı resmi <b>Konkordato Komiseri</b> ve Uzman Arabulucudur. Likidite sıkışıklığı, haciz tehditleri "
        "ve borç yapılandırma krizleri ile karşı karşıya kalan üretim tesislerinin finansal rehabilitasyon süreçlerini, "
        "Konkordato Ön Projelerinin hazırlanmasını, komiser heyeti denetim süreçlerini ve alacaklı kurumlar nezdindeki "
        "yasal oylama müzakerelerini yönetmektedir."
    )
    flowables.append(Paragraph(p2_bio, body_style))
    
    flowables.append(Spacer(1, 15))
    flowables.append(Paragraph("İletişim Bilgilerimiz", h1_style))
    
    contact_data = [
        [
            Paragraph("<b>Adres:</b>", body_style),
            Paragraph("Hürriyet Mah. Dr. Cemil Bengü Cad. Ata Plaza No: 3, Kat: 1, D: 4-5, 34403 Kağıthane / İstanbul", body_style)
        ],
        [
            Paragraph("<b>Telefon:</b>", body_style),
            Paragraph("0 212 660 47 07 (Ofis)  |  0 532 465 23 80 (Mobil)", body_style)
        ],
        [
            Paragraph("<b>Faks:</b>", body_style),
            Paragraph("0 212 561 28 50", body_style)
        ],
        [
            Paragraph("<b>E-Posta:</b>", body_style),
            Paragraph("avleventpolat@gmail.com", body_style)
        ]
    ]
    
    contact_table = Table(contact_data, colWidths=[70, doc.width - 70])
    contact_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#F1F5F9')),
    ]))
    
    flowables.append(contact_table)
    
    flowables.append(Spacer(1, 25))
    
    legal_warning_style = ParagraphStyle(
        'Warning',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=8,
        textColor=colors.HexColor('#64748B'),
        leading=11,
        alignment=0,
    )
    flowables.append(Paragraph(
        "<i>* ÖNEMLİ BİLGİLENDİRME: Bu rehberde yer alan açıklamalar genel bilgilendirme niteliğinde olup, "
        "yasal tavsiye veya arabuluculuk/avukatlık taahhüdü teşkil etmez. Her şirketin mali yapısı ve yasal süreci "
        "kendi özel koşulları çerçevesinde uzman hukukçu ve mali müşavirler tarafından ayrı analiz edilmelidir.</i>", 
        legal_warning_style
    ))

    # Build PDF
    doc.build(flowables, onFirstPage=draw_cover, onLaterPages=draw_later)
    print(f"PDF Successfully generated at {output_path}")


if __name__ == "__main__":
    output_file = "assets/konkordato_sureci_rehberi.pdf"
    if len(sys.argv) > 1:
        output_file = sys.argv[1]
    
    # Ensure directories exist
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    build_pdf(output_file)
