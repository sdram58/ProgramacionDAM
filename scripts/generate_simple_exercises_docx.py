# -*- coding: utf-8 -*-
"""
Generador de los dos ejercicios de examen simples (10 minutos, 0.50 puntos):
1. Ejercicio1_Pseudocodigo_a_Diagrama.docx:
   Dado pseudocódigo de descuento simple (12 líneas) -> Dibujar diagrama ANSI.
2. Ejercicio2_Diagrama_a_Pseudocodigo.docx:
   Dado diagrama ANSI de tarifa de parking -> Escribir pseudocódigo simple PSeInt.

Formato:
- 1 página para la pregunta de examen del alumno con espacio de respuesta y rúbrica de 0.50 pts.
- 1 página para la solución oficial del docente.
"""

import os
from PIL import Image, ImageDraw, ImageFont
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

HEX_PRIMARY = "2D8A4E"       # Verde institucional
HEX_SECONDARY = "1E293B"     # Slate 800
HEX_BG_LIGHT = "F0FDF4"      # Verde menta suave
HEX_BG_ALT = "F8FAFC"        # Fondo suave
HEX_BORDER = "CBD5E1"        # Borde gris suave

RGB_PRIMARY = RGBColor(0x2D, 0x8A, 0x4E)
RGB_SECONDARY = RGBColor(0x1E, 0x29, 0x3B)
RGB_MUTED = RGBColor(0x64, 0x74, 0x8B)

WIN_FONTS = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts')
FONT_SEGOE = os.path.join(WIN_FONTS, 'segoeui.ttf')
FONT_SEGOE_BOLD = os.path.join(WIN_FONTS, 'segoeuib.ttf')

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

def set_cell_background(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'  <w:top w:w="{top}" w:type="dxa"/>'
        f'  <w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'  <w:left w:w="{left}" w:type="dxa"/>'
        f'  <w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="D1D5DB", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'  <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def add_header_footer(doc, title_text):
    for s in doc.sections:
        s.top_margin = Inches(0.5)
        s.bottom_margin = Inches(0.5)
        s.left_margin = Inches(0.7)
        s.right_margin = Inches(0.7)
        
        header = s.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run(f"CFGS DAM 0485 · Programación · {title_text}")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGB_MUTED

        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("IES Tecnológico · Departamento de Informática · Módulo Programación (0485)")
        frun.font.name = "Calibri"
        frun.font.size = Pt(8)
        frun.font.color.rgb = RGB_MUTED

def add_student_box(doc):
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table, color="94A3B8", sz="6")
    
    widths = [Inches(3.8), Inches(1.8), Inches(1.5)]
    labels = ["Apellidos y Nombre: .............................................................", "Fecha: ......................", "Nota: ...... / 0,50 pts"]
    for j in range(3):
        cell = table.cell(0, j)
        cell.width = widths[j]
        set_cell_margins(cell, 60, 60, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(labels[j])
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        if j == 2:
            r.font.bold = True
            r.font.color.rgb = RGB_PRIMARY

def add_code_block(doc, code_lines):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    cell = table.cell(0, 0)
    cell.width = Inches(7.1)
    set_cell_background(cell, "F8FAFC")
    set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:left w:val="single" w:sz="16" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'  <w:top w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:right w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    first = True
    for line in code_lines:
        if first:
            p = cell.paragraphs[0]
            first = False
        else:
            p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = Pt(12)
        r = p.add_run(line)
        r.font.name = "Consolas"
        r.font.size = Pt(9.0)
        r.font.color.rgb = RGB_SECONDARY

# -------------------------------------------------------------
# Dibujo de Diagramas Simples con Pillow
# -------------------------------------------------------------
def draw_centered_text(draw, box, text, font, fill=(30, 41, 59)):
    x1, y1, x2, y2 = box
    cx = (x1 + x2) // 2
    cy = (y1 + y2) // 2
    lines = text.split("\n")
    line_height = font.size + 4
    total_h = len(lines) * line_height
    start_y = cy - (total_h // 2) + 2

    for i, line in enumerate(lines):
        bbox = font.getbbox(line)
        w = bbox[2] - bbox[0]
        x = cx - (w // 2)
        y = start_y + (i * line_height)
        draw.text((x, y), line, font=font, fill=fill)

def draw_oval(draw, box, fill, outline, width=2, text="", font=None):
    x1, y1, x2, y2 = box
    r = (y2 - y1) // 2
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)
    if text and font:
        draw_centered_text(draw, box, text, font)

def draw_rect(draw, box, fill, outline, width=2, text="", font=None):
    draw.rectangle(box, fill=fill, outline=outline, width=width)
    if text and font:
        draw_centered_text(draw, box, text, font)

def draw_parallelogram(draw, box, fill, outline, width=2, text="", font=None, slant=18):
    x1, y1, x2, y2 = box
    poly = [(x1 + slant, y1), (x2, y1), (x2 - slant, y2), (x1, y2)]
    draw.polygon(poly, fill=fill)
    draw.line(poly + [poly[0]], fill=outline, width=width)
    if text and font:
        draw_centered_text(draw, box, text, font)

def draw_diamond(draw, box, fill, outline, width=2, text="", font=None):
    x1, y1, x2, y2 = box
    cx = (x1 + x2) // 2
    cy = (y1 + y2) // 2
    poly = [(cx, y1), (x2, cy), (cx, y2), (x1, cy)]
    draw.polygon(poly, fill=fill)
    draw.line(poly + [poly[0]], fill=outline, width=width)
    if text and font:
        draw_centered_text(draw, box, text, font)

def draw_arrow(draw, points, color=(71, 85, 105), width=2, arrow_dir='down', arrow_size=6, label=None, label_pos=None, font=None):
    draw.line(points, fill=color, width=width)
    lx, ly = points[-1]
    if arrow_dir == 'down':
        draw.polygon([(lx, ly), (lx - arrow_size, ly - arrow_size*2), (lx + arrow_size, ly - arrow_size*2)], fill=color)
    elif arrow_dir == 'left':
        draw.polygon([(lx, ly), (lx + arrow_size*2, ly - arrow_size), (lx + arrow_size*2, ly + arrow_size)], fill=color)
    elif arrow_dir == 'right':
        draw.polygon([(lx, ly), (lx - arrow_size*2, ly - arrow_size), (lx - arrow_size*2, ly + arrow_size)], fill=color)
    if label and label_pos and font:
        draw.text(label_pos, label, fill=(15, 23, 42), font=font)

def create_simple_parking_diagram(output_path):
    """Diagrama simple de tarifa de parking (para Ejercicio 2)"""
    W, H = 700, 580
    im = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(im)

    font_main = get_font(FONT_SEGOE_BOLD, 14)
    font_text = get_font(FONT_SEGOE, 13)
    font_lbl = get_font(FONT_SEGOE_BOLD, 13)

    c_term_bg, c_term_bd = (220, 252, 231), (22, 163, 74)
    c_io_bg, c_io_bd = (224, 242, 254), (2, 132, 199)
    c_proc_bg, c_proc_bd = (254, 243, 199), (217, 119, 6)
    c_dec_bg, c_dec_bd = (243, 232, 255), (147, 51, 234)
    c_arrow = (71, 85, 105)

    CX = 350

    # 1. Inicio
    draw_oval(draw, (CX-65, 20, CX+65, 58), c_term_bg, c_term_bd, 2, "INICIO", font_main)
    draw_arrow(draw, [(CX, 58), (CX, 88)], c_arrow, 2, 'down')

    # 2. Leer horas
    draw_parallelogram(draw, (CX-110, 88, CX+110, 132), c_io_bg, c_io_bd, 2, "Leer horas", font_text)
    draw_arrow(draw, [(CX, 132), (CX, 165)], c_arrow, 2, 'down')

    # 3. Decision: horas <= 2 ?
    draw_diamond(draw, (CX-110, 165, CX+110, 235), c_dec_bg, c_dec_bd, 2, "horas <= 2 ?", font_text)

    # SI (Izquierda) -> importe <- 3.0
    draw_arrow(draw, [(CX-110, 200), (190, 200), (190, 260)], c_arrow, 2, 'down', label="SÍ", label_pos=(CX-140, 180), font=font_lbl)
    draw_rect(draw, (110, 260, 270, 305), c_proc_bg, c_proc_bd, 2, "importe \u2190 3.0", font_text)
    draw_arrow(draw, [(190, 305), (190, 345), (CX, 345)], c_arrow, 2, 'right')

    # NO (Derecha) -> importe <- 3.0 + (horas - 2) * 1.50
    draw_arrow(draw, [(CX+110, 200), (510, 200), (510, 260)], c_arrow, 2, 'down', label="NO", label_pos=(CX+120, 180), font=font_lbl)
    draw_rect(draw, (390, 260, 630, 305), c_proc_bg, c_proc_bd, 2, "importe \u2190 3.0 +\n(horas - 2) * 1.50", font_text)
    draw_arrow(draw, [(510, 305), (510, 345), (CX, 345)], c_arrow, 2, 'left')

    # 4. Join -> Mostrar importe
    draw_arrow(draw, [(CX, 345), (CX, 375)], c_arrow, 2, 'down')
    draw_parallelogram(draw, (CX-120, 375, CX+120, 420), c_io_bg, c_io_bd, 2, "Escribir importe", font_text)
    draw_arrow(draw, [(CX, 420), (CX, 455)], c_arrow, 2, 'down')

    # 5. Fin
    draw_oval(draw, (CX-65, 455, CX+65, 495), c_term_bg, c_term_bd, 2, "FIN", font_main)

    im.save(output_path, "PNG", dpi=(150, 150))
    print(f"Diagrama simple parking generado: {output_path}")

def create_simple_descuento_diagram(output_path):
    """Diagrama simple de descuento comercial (para Solución Ejercicio 1)"""
    W, H = 700, 580
    im = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(im)

    font_main = get_font(FONT_SEGOE_BOLD, 14)
    font_text = get_font(FONT_SEGOE, 13)
    font_lbl = get_font(FONT_SEGOE_BOLD, 13)

    c_term_bg, c_term_bd = (220, 252, 231), (22, 163, 74)
    c_io_bg, c_io_bd = (224, 242, 254), (2, 132, 199)
    c_proc_bg, c_proc_bd = (254, 243, 199), (217, 119, 6)
    c_dec_bg, c_dec_bd = (243, 232, 255), (147, 51, 234)
    c_arrow = (71, 85, 105)

    CX = 350

    # 1. Inicio
    draw_oval(draw, (CX-65, 20, CX+65, 58), c_term_bg, c_term_bd, 2, "INICIO", font_main)
    draw_arrow(draw, [(CX, 58), (CX, 88)], c_arrow, 2, 'down')

    # 2. Leer totalCompra
    draw_parallelogram(draw, (CX-120, 88, CX+120, 132), c_io_bg, c_io_bd, 2, "Leer totalCompra", font_text)
    draw_arrow(draw, [(CX, 132), (CX, 165)], c_arrow, 2, 'down')

    # 3. Decision: totalCompra >= 100 ?
    draw_diamond(draw, (CX-130, 165, CX+130, 235), c_dec_bg, c_dec_bd, 2, "totalCompra >= 100 ?", font_text)

    # SI (Izquierda) -> rebaja y totalPagar
    draw_arrow(draw, [(CX-130, 200), (190, 200), (190, 255)], c_arrow, 2, 'down', label="SÍ", label_pos=(CX-160, 180), font=font_lbl)
    draw_rect(draw, (70, 255, 310, 310), c_proc_bg, c_proc_bd, 2, "rebaja \u2190 totalCompra * 0.10\ntotalPagar \u2190 totalCompra - rebaja", font_text)
    draw_arrow(draw, [(190, 310), (190, 345), (CX, 345)], c_arrow, 2, 'right')

    # NO (Derecha) -> rebaja 0 y totalPagar
    draw_arrow(draw, [(CX+130, 200), (510, 200), (510, 255)], c_arrow, 2, 'down', label="NO", label_pos=(CX+140, 180), font=font_lbl)
    draw_rect(draw, (400, 255, 620, 310), c_proc_bg, c_proc_bd, 2, "rebaja \u2190 0.0\ntotalPagar \u2190 totalCompra", font_text)
    draw_arrow(draw, [(510, 310), (510, 345), (CX, 345)], c_arrow, 2, 'left')

    # 4. Join -> Mostrar totalPagar
    draw_arrow(draw, [(CX, 345), (CX, 375)], c_arrow, 2, 'down')
    draw_parallelogram(draw, (CX-130, 375, CX+130, 420), c_io_bg, c_io_bd, 2, "Escribir totalPagar", font_text)
    draw_arrow(draw, [(CX, 420), (CX, 455)], c_arrow, 2, 'down')

    # 5. Fin
    draw_oval(draw, (CX-65, 455, CX+65, 495), c_term_bg, c_term_bd, 2, "FIN", font_main)

    im.save(output_path, "PNG", dpi=(150, 150))
    print(f"Diagrama simple descuento generado: {output_path}")

# -------------------------------------------------------------
# Documento 1 (Simple: Pseudocódigo -> Diagrama)
# -------------------------------------------------------------
def build_simple_doc1(doc_path, img_diagram_path):
    doc = Document()
    add_header_footer(doc, "Cuestión Práctica 1 · Diagrama de Flujo")
    add_student_box(doc)

    # Título
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(2)
    r = p_title.add_run("CUESTIÓN PRÁCTICA: DE PSEUDOCÓDIGO A DIAGRAMA ANSI")
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGB_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(8)
    r2 = p_sub.add_run("Unidad 1 · Tiempo estimado: 10 minutos · Puntuación: 0,50 puntos")
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = RGB_MUTED

    # Enunciado directo
    p_e = doc.add_paragraph()
    p_e.paragraph_format.space_after = Pt(6)
    r_e = p_e.add_run(
        "ENUNCIADO (0,50 puntos):\n"
        "Dado el siguiente código en pseudocódigo (cálculo de descuento comercial del 10% si la compra alcanza 100 €), "
        "dibuja en el espacio inferior el DIAGRAMA DE FLUJO ANSI EQUIVALENTE, utilizando los símbolos normalizados: "
        "óvalo (Inicio/Fin), paralelogramo (Leer/Escribir), rectángulo (procesos \u2190) y rombo (decisión con ramas SÍ y NO):"
    )
    r_e.font.name = "Calibri"
    r_e.font.size = Pt(9.5)

    code = [
        "Algoritmo DescuentoComercial",
        "    Definir totalCompra, rebaja, totalPagar Como Real",
        "    Leer totalCompra",
        "    Si totalCompra >= 100 Entonces",
        "        rebaja \u2190 totalCompra * 0.10",
        "        totalPagar \u2190 totalCompra - rebaja",
        "    SiNo",
        "        rebaja \u2190 0.0",
        "        totalPagar \u2190 totalCompra",
        "    FinSi",
        "    Escribir totalPagar",
        "FinAlgoritmo"
    ]
    add_code_block(doc, code)

    # Espacio para dibujar (recuadro)
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(8)
    p_sp.paragraph_format.space_after = Pt(4)
    r_sp = p_sp.add_run("Espacio de respuesta (dibuja aquí el diagrama de flujo):")
    r_sp.font.bold = True
    r_sp.font.size = Pt(9.5)
    r_sp.font.color.rgb = RGB_PRIMARY

    t_box = doc.add_table(rows=1, cols=1)
    t_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_box = t_box.cell(0, 0)
    cell_box.width = Inches(7.1)
    set_cell_background(cell_box, "FAFAFA")
    set_cell_margins(cell_box, 100, 100, 100, 100)
    tcPr = cell_box._tc.get_or_add_tcPr()
    borders_box = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:left w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:right w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders_box)
    p_in = cell_box.paragraphs[0]
    p_in.paragraph_format.line_spacing = Pt(22)
    p_in.add_run("// Dibuja aquí el diagrama con formas ANSI: óvalos, paralelogramos, rectángulo y rombo\n\n\n\n\n\n\n\n\n\n\n\n").font.color.rgb = RGB_MUTED

    # Rúbrica concisa de 0.50 pts
    p_rub = doc.add_paragraph()
    p_rub.paragraph_format.space_before = Pt(6)
    p_rub.paragraph_format.space_after = Pt(2)
    r_rb = p_rub.add_run("Rúbrica de corrección (Total: 0,50 puntos):")
    r_rb.font.size = Pt(9)
    r_rb.font.bold = True
    r_rb.font.color.rgb = RGB_PRIMARY

    t_r = doc.add_table(rows=4, cols=3)
    t_r.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_r)
    headers = ["Criterio Evaluado", "Descripción del Indicador", "Nota"]
    for j, h in enumerate(headers):
        cell = t_r.cell(0, j)
        set_cell_background(cell, HEX_PRIMARY)
        set_cell_margins(cell, 40, 40, 60, 60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.font.bold = True
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    items = [
        ("Simbología ANSI [CE 1.a]", "Uso correcto de óvalos, paralelogramos, rectángulos y rombo.", "0,15 pts"),
        ("Bifurcación y flujo [CE 1.a, 1.g]", "Rombo con condición 'totalCompra >= 100' y ramas SÍ/NO rotuladas.", "0,20 pts"),
        ("Operaciones E/S [CE 1.j]", "Lectura inicial ('Leer totalCompra') y salida ('Escribir totalPagar').", "0,15 pts")
    ]
    for i, it in enumerate(items, start=1):
        for j in range(3):
            cell = t_r.cell(i, j)
            set_cell_margins(cell, 30, 30, 50, 50)
            if i % 2 == 1:
                set_cell_background(cell, HEX_BG_ALT)
            p = cell.paragraphs[0]
            if j == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                r = p.add_run(it[j])
                r.font.bold = True
                r.font.color.rgb = RGB_PRIMARY
            else:
                p.add_run(it[j]).font.size = Pt(8)

    # Página 2: Solución del Profesor
    doc.add_page_break()
    p_s = doc.add_paragraph()
    r_s = p_s.add_run("SOLUCIÓN OFICIAL PARA EL DOCENTE")
    r_s.font.size = Pt(12)
    r_s.font.bold = True
    r_s.font.color.rgb = RGB_PRIMARY

    doc.add_paragraph("Diagrama de flujo ANSI oficial correspondiente al pseudocódigo DescuentoComercial:").paragraph_format.space_after = Pt(6)

    p_im = doc.add_paragraph()
    p_im.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_picture(img_diagram_path, width=Inches(4.5))

    doc.save(doc_path)
    print(f"Documento 1 simple generado: {doc_path}")

# -------------------------------------------------------------
# Documento 2 (Simple: Diagrama -> Pseudocódigo)
# -------------------------------------------------------------
def build_simple_doc2(doc_path, img_diagram_path):
    doc = Document()
    add_header_footer(doc, "Cuestión Práctica 2 · Pseudocódigo")
    add_student_box(doc)

    # Título
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(2)
    r = p_title.add_run("CUESTIÓN PRÁCTICA: DE DIAGRAMA ANSI A PSEUDOCÓDIGO")
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGB_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(8)
    r2 = p_sub.add_run("Unidad 1 · Tiempo estimado: 10 minutos · Puntuación: 0,50 puntos")
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = RGB_MUTED

    # Enunciado directo
    p_e = doc.add_paragraph()
    p_e.paragraph_format.space_after = Pt(6)
    r_e = p_e.add_run(
        "ENUNCIADO (0,50 puntos):\n"
        "Dado el siguiente DIAGRAMA DE FLUJO ANSI (cálculo de tarifa de parking: 3 € las primeras 2 horas y 1.50 € cada hora adicional), "
        "escribe en el espacio de respuesta el ALGORITMO EN PSEUDOCÓDIGO EQUIVALENTE con sintaxis formal PSeInt "
        "(declaración de variables con 'Definir', 'Leer', 'Escribir', asignación '\u2190' y estructura 'Si ... Entonces ... SiNo ... FinSi'):"
    )
    r_e.font.name = "Calibri"
    r_e.font.size = Pt(9.5)

    # Imagen del diagrama simple
    p_im = doc.add_paragraph()
    p_im.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_im.paragraph_format.space_before = Pt(2)
    p_im.paragraph_format.space_after = Pt(4)
    doc.add_picture(img_diagram_path, width=Inches(3.8))

    # Espacio para redactar pseudocódigo
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(4)
    p_sp.paragraph_format.space_after = Pt(2)
    r_sp = p_sp.add_run("Espacio de respuesta (escribe aquí el pseudocódigo en PSeInt):")
    r_sp.font.bold = True
    r_sp.font.size = Pt(9.5)
    r_sp.font.color.rgb = RGB_PRIMARY

    t_box = doc.add_table(rows=1, cols=1)
    t_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_box = t_box.cell(0, 0)
    cell_box.width = Inches(7.1)
    set_cell_background(cell_box, "FAFAFA")
    set_cell_margins(cell_box, 80, 80, 100, 100)
    tcPr = cell_box._tc.get_or_add_tcPr()
    borders_box = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:left w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:right w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{HEX_BORDER}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders_box)
    p_in = cell_box.paragraphs[0]
    p_in.paragraph_format.line_spacing = Pt(18)
    p_in.add_run("Algoritmo TarifaParking\n    // Escribe aquí las instrucciones en PSeInt (declaraciones, lectura, Si-SiNo, salida)\n\n\n\n\n\n\n\n\nFinAlgoritmo").font.color.rgb = RGB_MUTED

    # Rúbrica concisa de 0.50 pts
    p_rub = doc.add_paragraph()
    p_rub.paragraph_format.space_before = Pt(6)
    p_rub.paragraph_format.space_after = Pt(2)
    r_rb = p_rub.add_run("Rúbrica de corrección (Total: 0,50 puntos):")
    r_rb.font.size = Pt(9)
    r_rb.font.bold = True
    r_rb.font.color.rgb = RGB_PRIMARY

    t_r = doc.add_table(rows=4, cols=3)
    t_r.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_r)
    headers = ["Criterio Evaluado", "Descripción del Indicador", "Nota"]
    for j, h in enumerate(headers):
        cell = t_r.cell(0, j)
        set_cell_background(cell, HEX_PRIMARY)
        set_cell_margins(cell, 40, 40, 60, 60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.font.bold = True
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    items = [
        ("Estructura y variables [CE 1.a, 1.d]", "Cabecera Algoritmo/FinAlgoritmo y 'Definir horas, importe Como Real'.", "0,15 pts"),
        ("Entrada y Salida [CE 1.j]", "Uso correcto de 'Leer horas' y 'Escribir importe'.", "0,15 pts"),
        ("Condicional y cálculo [CE 1.a, 1.g]", "Sentencia 'Si horas <= 2 Entonces ... SiNo ... FinSi' y asignaciones (\u2190).", "0,20 pts")
    ]
    for i, it in enumerate(items, start=1):
        for j in range(3):
            cell = t_r.cell(i, j)
            set_cell_margins(cell, 30, 30, 50, 50)
            if i % 2 == 1:
                set_cell_background(cell, HEX_BG_ALT)
            p = cell.paragraphs[0]
            if j == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                r = p.add_run(it[j])
                r.font.bold = True
                r.font.color.rgb = RGB_PRIMARY
            else:
                p.add_run(it[j]).font.size = Pt(8)

    # Página 2: Solución del Profesor
    doc.add_page_break()
    p_s = doc.add_paragraph()
    r_s = p_s.add_run("SOLUCIÓN OFICIAL PARA EL DOCENTE")
    r_s.font.size = Pt(12)
    r_s.font.bold = True
    r_s.font.color.rgb = RGB_PRIMARY

    doc.add_paragraph("Pseudocódigo PSeInt canónico correspondiente al diagrama TarifaParking:").paragraph_format.space_after = Pt(6)

    sol_code = [
        "Algoritmo TarifaParking",
        "    Definir horas, importe Como Real",
        "    Leer horas",
        "    Si horas <= 2 Entonces",
        "        importe \u2190 3.0",
        "    SiNo",
        "        importe \u2190 3.0 + (horas - 2) * 1.50",
        "    FinSi",
        "    Escribir importe",
        "FinAlgoritmo"
    ]
    add_code_block(doc, sol_code)

    doc.save(doc_path)
    print(f"Documento 2 simple generado: {doc_path}")

def main():
    img_dir = os.path.join("Docs", "Examenes", "img")
    os.makedirs(img_dir, exist_ok=True)

    img_descuento = os.path.join(img_dir, "diagrama_simple_descuento.png")
    img_parking = os.path.join(img_dir, "diagrama_simple_parking.png")

    create_simple_descuento_diagram(img_descuento)
    create_simple_parking_diagram(img_parking)

    doc_ej1 = os.path.join("Docs", "Examenes", "Ejercicio1_Pseudocodigo_a_Diagrama.docx")
    doc_ej2 = os.path.join("Docs", "Examenes", "Ejercicio2_Diagrama_a_Pseudocodigo.docx")

    build_simple_doc1(doc_ej1, img_descuento)
    build_simple_doc2(doc_ej2, img_parking)

    print("\nEjercicios simples de examen (0.50 pts, 10 min) generados correctamente.")

if __name__ == "__main__":
    main()
