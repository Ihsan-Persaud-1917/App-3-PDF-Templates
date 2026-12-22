from fpdf import FPDF
from pathlib import Path
import pandas as pd


def add_footer(pdf, global_page_count, topic=None, per_topic_page_count=None):
    pdf.set_y(-20) # cursor is 20mm above the bottom of the page
    pdf.set_text_color(1, 1, 1)
    pdf.set_font(family='Times', style='I', size=10)
    
    if topic is not None:
        pdf.cell(w=0, h=10, txt=f"{topic}: {per_topic_page_count}", align='L', ln=0, border=0)
    
    pdf.cell(w=0, h=10, txt=f"Total: {global_page_count}", align='R', ln=1, border=0)

def make_lines(pdf, line_count, line_height, offset):
    for line in range(line_count):
        vertical = (line * line_height) + offset
        pdf.set_draw_color(100, 100, 100)
        pdf.line(10, vertical, 200, vertical)
    

global_page_count = 0

output_dir = Path(__file__).parent / 'output'
output_dir.mkdir(exist_ok=True)

pdf = FPDF(orientation='portrait', unit='mm', format='A4') # A4 is 298mm tall
pdf.set_auto_page_break(auto=False, margin=0)
pdf.add_page()

pdf.set_font(family='Times', style='B', size=24)
pdf.cell(w=20, h=24, txt='Table of Contents', align='L', ln=1, border=0)

pdf.set_font(family='Times', style='B', size=12)
pdf.cell(w=10, h=12, txt='#', align='C', ln=0, border=1)
pdf.cell(w=80, h=12, txt='Topic', align='C', ln=0, border=1)
pdf.cell(w=20, h=12, txt='Pages', align='C', ln=1, border=1)

topics = pd.read_csv('topics.csv')

for index, topic in topics[0:18].iterrows(): 
    pdf.cell(w=10, h=12, txt=f"{index + 1}", align='C', ln=0, border=1)
    pdf.cell(w=80, h=12, txt=topic['Topic'], align='L', ln=0, border=1)
    pdf.cell(w=20, h=12, txt=str(topic['Pages']), align='C', ln=1, border=1)
global_page_count = global_page_count + 1
add_footer(pdf, global_page_count)

    
pdf.add_page() 
pdf.set_font(family='Times', style='B', size=12)   
for index, topic in topics[18:40].iterrows(): 
    pdf.cell(w=10, h=12, txt=f"{index + 1}", align='C', ln=0, border=1)
    pdf.cell(w=80, h=12, txt=topic['Topic'], align='L', ln=0, border=1)
    pdf.cell(w=20, h=12, txt=str(topic['Pages']), align='C', ln=1, border=1)
global_page_count = global_page_count + 1
add_footer(pdf, global_page_count)


for index, topic in topics.iterrows():
    pdf.add_page()
    per_topic_page_count = 1
    global_page_count = global_page_count + 1
    
    pdf.set_font(family='Times', style='B', size=24)
    pdf.set_text_color(100, 100, 100)
    pdf.set_draw_color(100, 100, 100)
    
    pdf.cell(w=0, h=24, txt=topic['Topic'], align='L', ln=1, border=0)
    pdf.line(10, 28, 200, 28) # millimeters of coordinates from (x1, y1) to (x2, y2)

    add_footer(pdf, global_page_count, topic['Topic'], per_topic_page_count)
    
    make_lines(pdf, 24, 10, 38)

    for page in range(topic['Pages'] - 1):
        pdf.add_page()
        global_page_count = global_page_count + 1
        per_topic_page_count = per_topic_page_count + 1
        
        add_footer(pdf, global_page_count, topic['Topic'], per_topic_page_count)
    
        make_lines(pdf, 26, 10, 18)


pdf.output(str(output_dir / 'Lined Worksheet.pdf'))