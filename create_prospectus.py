#!/usr/bin/env python3
"""
Generate the final David Nass Investment Prospectus PDF
"""

from fpdf import FPDF

# --- Brand Guidelines ---
PRIMARY_COLOR = (26, 54, 93)       # Navy Blue
ACCENT_COLOR = (184, 134, 11)      # Gold/Bronze
TEXT_COLOR = (45, 55, 72)          # Charcoal Gray
LIGHT_GRAY = (226, 232, 240)

FONT_FAMILY = "Montserrat"

# --- PDF Class with Header/Footer ---
class ProspectusPDF(FPDF):
    def header(self):
        self.set_y(10)
        self.set_x(-30)
        self.image("/home/ubuntu/david_nash_prospectus/assets/david_nass_logo_final.png", w=25)
        self.ln(20)

    def footer(self):
        self.set_y(-15)
        self.set_font(FONT_FAMILY, 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
        self.set_x(-50)
        self.cell(0, 10, 'David Nass | Investment Prospectus', 0, 0, 'R')

# --- Main PDF Generation ---
def create_prospectus():
    pdf = ProspectusPDF('P', 'mm', 'A4')
    pdf.add_font(FONT_FAMILY, '', '/home/ubuntu/david_nash_prospectus/fonts/Montserrat-Regular.ttf', uni=True)
    pdf.add_font(FONT_FAMILY, 'B', '/home/ubuntu/david_nash_prospectus/fonts/Montserrat-Bold.ttf', uni=True)
    pdf.add_font(FONT_FAMILY, 'I', '/home/ubuntu/david_nash_prospectus/fonts/Montserrat-Italic.ttf', uni=True)
    pdf.add_font(FONT_FAMILY, 'BI', '/home/ubuntu/david_nash_prospectus/fonts/Montserrat-BoldItalic.ttf', uni=True)

    # --- Title Page ---
    pdf.add_page()
    pdf.set_fill_color(*PRIMARY_COLOR)
    pdf.rect(0, 0, 210, 297, 'F')
    pdf.set_y(80)
    pdf.image("/home/ubuntu/david_nash_prospectus/assets/david_nass_logo_final.png", x=30, y=60, w=150)
    pdf.set_y(120)
    pdf.set_font(FONT_FAMILY, 'B', 36)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 20, "Investment Prospectus", 0, 1, 'C')
    pdf.set_font(FONT_FAMILY, '', 18)
    pdf.cell(0, 10, "Strategy & Vision 2026", 0, 1, 'C')
    pdf.set_y(250)
    pdf.set_font(FONT_FAMILY, '', 12)
    pdf.cell(0, 10, "www.davidnass.de | dave@davidnass.de | +49 175 2281813", 0, 1, 'C')

    # --- Content Pages ---
    pdf.add_page()
    pdf.set_text_color(*TEXT_COLOR)

    with open('/home/ubuntu/david_nash_prospectus/prospectus_english.txt', 'r', encoding='utf-8') as f:
        content = f.read()

    # Simple content processing (replace with more sophisticated parsing as needed)
    lines = content.split('\n')
    for line in lines:
        line = line.strip()
        if not line:
            continue

        if line.isupper() and len(line) < 50: # Likely a heading
            pdf.set_font(FONT_FAMILY, 'B', 18)
            pdf.set_text_color(*PRIMARY_COLOR)
            pdf.multi_cell(0, 10, line, 0, 'L')
            pdf.ln(5)
        elif line.startswith('- '): # Bullet points
            pdf.set_font(FONT_FAMILY, '', 11)
            pdf.set_text_color(*TEXT_COLOR)
            pdf.multi_cell(0, 7, f'\t\t\u2022 {line[2:]}', 0, 'L')
            pdf.ln(2)
        else: # Regular paragraph
            pdf.set_font(FONT_FAMILY, '', 11)
            pdf.set_text_color(*TEXT_COLOR)
            pdf.multi_cell(0, 7, line, 0, 'L')
            pdf.ln(3)

    # --- Save PDF ---
    pdf.output('/home/ubuntu/david_nash_prospectus/David_Nass_Investment_Prospectus.pdf')
    print("PDF generated successfully!")

if __name__ == '__main__':
    create_prospectus()
