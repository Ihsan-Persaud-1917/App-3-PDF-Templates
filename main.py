from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation='portrait', unit='mm', format='A4')
pdf.add_page()

pdf.set_font(family='Times', style='B', size=24)
pdf.cell(w=20, h=24, txt='Table of Contents', align='L', ln=1, border=0)

pdf.set_font(family='Times', style='B', size=12)
pdf.cell(w=10, h=12, txt='#', align='C', ln=0, border=1)
pdf.cell(w=80, h=12, txt='Topic', align='C', ln=0, border=1)
pdf.cell(w=20, h=12, txt='Pages', align='C', ln=1, border=1)

topics = pd.read_csv('topics.csv')
for index, topic in topics.iterrows():
    content_index = f"{index + 1}"
    content_topic = f"{topic['Topic']}"
    content_pages = f"{topic['Pages']}"
    
    pdf.cell(w=10, h=12, txt=content_index, align='C', ln=0, border=1)
    pdf.cell(w=80, h=12, txt=content_topic, align='L', ln=0, border=1)
    pdf.cell(w=20, h=12, txt=content_pages, align='C', ln=1, border=1)
    
for index, topic in topics.iterrows():
    pdf.add_page()
    pdf.set_font(family='Times', style='B', size=24)
    pdf.set_text_color(100, 100, 100)
    pdf.set_draw_color(100, 100, 100)
    pdf.cell(w=0, h=24, txt=topic['Topic'], align='L', ln=1, border=0)
    pdf.line(10, 27, 200, 27)
    # x = 1
    # while(x < topic['Pages']):
    #     pdf.add_page()
    #     x = x + 1

pdf.output('output.pdf')