# -*- coding: utf-8 -*-
"""
Generador de los dos exámenes prácticos enfocados y directos:
1. Ejercicio1_Pseudocodigo_a_Diagrama.docx:
   Dado el pseudocódigo -> Generar el diagrama de flujo ANSI equivalente.
2. Ejercicio2_Diagrama_a_Pseudocodigo.docx:
   Dado el diagrama ANSI -> Generar el pseudocódigo estructurado equivalente.

Ambos con formato oficial de examen (cabecera alumno, enunciado único y directo,
espacio de trabajo, rúbrica de calificación sobre 10 puntos con CEs y solución del profesor).
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

HEX_PRIMARY = "2D8A4E"       # Verde institucional (#2d8a4e)
HEX_PRIMARY_DARK = "1B5E33"  # Verde oscuro
HEX_SECONDARY = "1E293B"     # Slate 800
HEX_BG_LIGHT = "F0FDF4"      # Verde menta suave (#f0fdf4)
HEX_BG_ALT = "F8FAFC"        # Fondo neutro suave (#f8fafc)
HEX_BORDER = "CBD5E1"        # Borde gris suave (#cbd5e1)

RGB_PRIMARY = RGBColor(0x2D, 0x8A, 0x4E)
RGB_DARK = RGBColor(0x1B, 0x5E, 0x33)
RGB_SECONDARY = RGBColor(0x1E, 0x29, 0x3B)
RGB_MUTED = RGBColor(0x64, 0x74, 0x8B)

WIN_FONTS = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts')
FONT_SEGOE = os.path.join(WIN_FONTS, 'segoeui.ttf')
FONT_SEGOE_BOLD = os.path.join(WIN_FONTS, 'segoeuib.ttf')
FONT_CONSOLAS = os.path.join(WIN_FONTS, 'consola.ttf')

def set_cell_background(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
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
        s.top_margin = Inches(0.6)
        s.bottom_margin = Inches(0.6)
        s.left_margin = Inches(0.75)
        s.right_margin = Inches(0.75)
        
        # Header
        header = s.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run(f"CFGS DAM 0485 · Programación · {title_text}")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGB_MUTED

        # Footer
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
    
    widths = [Inches(3.8), Inches(1.8), Inches(1.4)]
    labels = ["Apellidos y Nombre: .............................................................", "Fecha: ......................", "Calificación: /10.00"]
    for j in range(3):
        cell = table.cell(0, j)
        cell.width = widths[j]
        set_cell_margins(cell, 80, 80, 100, 100)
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
    cell.width = Inches(7.0)
    set_cell_background(cell, "F8FAFC")
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    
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
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGB_SECONDARY

# -------------------------------------------------------------
# Documento 1: Pseudocódigo -> Diagrama de Flujo
# -------------------------------------------------------------
def build_doc_ejercicio1(doc_path, img_diagram_path):
    doc = Document()
    add_header_footer(doc, "Examen Práctico UD01 · De Pseudocódigo a Diagrama")

    add_student_box(doc)

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(14)
    p_title.paragraph_format.space_after = Pt(2)
    r = p_title.add_run("EXAMEN PRÁCTICO: DE PSEUDOCÓDIGO A DIAGRAMA ANSI")
    r.font.name = "Calibri"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = RGB_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(10)
    r2 = p_sub.add_run("Unidad 1: Introducción a la Programación | Duración: 50 minutos | Calificación: 10,00 puntos")
    r2.font.name = "Calibri"
    r2.font.size = Pt(10)
    r2.font.color.rgb = RGB_MUTED

    # Enunciado Directo
    p_enunc = doc.add_paragraph()
    p_enunc.paragraph_format.space_before = Pt(4)
    p_enunc.paragraph_format.space_after = Pt(6)
    r_e = p_enunc.add_run(
        "ENUNCIADO DEL EJERCICIO:\n"
        "Dado el siguiente código en pseudocódigo formal de PSeInt para el control de aforo y venta de localidades 'FestControl', "
        "diseña y dibuja el DIAGRAMA DE FLUJO ANSI EQUIVALENTE aplicando con rigor la simbología normalizada de la norma ANSI X3.5 "
        "(Sección 7.2 de la Unidad 1): óvalos para terminales (Inicio/Fin), paralelogramos para entrada/salida (Leer/Escribir), "
        "rectángulos para procesos y asignaciones (\u2190), rombos para decisiones booleanas con ramas SÍ/NO rotuladas, "
        "y flechas continuas de flujo que cierren adecuadamente el bucle iterativo."
    )
    r_e.font.name = "Calibri"
    r_e.font.size = Pt(10)

    # Bloque de Pseudocódigo
    pseudocode = [
        "Algoritmo FestControl",
        "    Definir aforoMax, entradasVendidas, edad Como Entero",
        "    Definir precioBase, precioFinal, totalRecaudado Como Real",
        "    Definir continuar Como Caracter",
        "",
        "    Escribir '=== CONTROL DE ACCESO FESTCONTROL ==='",
        "    Escribir 'Introduzca el aforo maximo de la sala:'",
        "    Leer aforoMax",
        "    Escribir 'Introduzca el precio base de la entrada (EUR):'",
        "    Leer precioBase",
        "",
        "    entradasVendidas \u2190 0",
        "    totalRecaudado \u2190 0.0",
        "    continuar \u2190 'S'",
        "",
        "    Mientras (entradasVendidas < aforoMax) Y (continuar = 'S') Hacer",
        "        Escribir 'Introduzca la edad del asistente:'",
        "        Leer edad",
        "",
        "        Si edad < 18 Entonces",
        "            Escribir 'Acceso denegado: menores de edad no permitidos.'",
        "        SiNo",
        "            Si edad >= 65 Entonces",
        "                precioFinal \u2190 precioBase * 0.50",
        "                Escribir 'Descuento Senior aplicado (50%). Precio: ', precioFinal, ' EUR'",
        "            SiNo",
        "                precioFinal \u2190 precioBase",
        "                Escribir 'Entrada estandar. Precio: ', precioFinal, ' EUR'",
        "            FinSi",
        "",
        "            entradasVendidas \u2190 entradasVendidas + 1",
        "            totalRecaudado \u2190 totalRecaudado + precioFinal",
        "        FinSi",
        "",
        "        Si entradasVendidas < aforoMax Entonces",
        "            Escribir 'Desea registrar otra entrada? (S/N):'",
        "            Leer continuar",
        "        SiNo",
        "            Escribir 'Aforo completo alcanzado.'",
        "        FinSi",
        "    FinMientras",
        "",
        "    Escribir '=== RESUMEN DE TAQUILLA ==='",
        "    Escribir 'Entradas totales vendidas: ', entradasVendidas",
        "    Escribir 'Recaudacion total acumulada: ', totalRecaudado, ' EUR'",
        "FinAlgoritmo"
    ]
    add_code_block(doc, pseudocode)

    # Rúbrica de Calificación
    p_r_title = doc.add_paragraph()
    p_r_title.paragraph_format.space_before = Pt(10)
    p_r_title.paragraph_format.space_after = Pt(2)
    r_rt = p_r_title.add_run("RÚBRICA DE CALIFICACIÓN (0 A 10 PUNTOS)")
    r_rt.font.name = "Calibri"
    r_rt.font.size = Pt(11)
    r_rt.font.bold = True
    r_rt.font.color.rgb = RGB_PRIMARY

    t_rub = doc.add_table(rows=5, cols=4)
    t_rub.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_rub)
    headers_rub = ["Aspecto Evaluado", "Criterios", "Indicadores de Logro", "Puntuación"]
    for j, h in enumerate(headers_rub):
        cell = t_rub.cell(0, j)
        set_cell_background(cell, HEX_PRIMARY)
        set_cell_margins(cell, 60, 60, 80, 80)
        p_h = cell.paragraphs[0]
        p_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_h.add_run(h)
        run.font.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    rub_data = [
        ("1. Simbología ANSI X3.5", "CE 1.a", "Uso riguroso de óvalos (terminal), paralelogramos (E/S), rectángulos (procesos) y rombos (decisiones).", "2,50 pts"),
        ("2. Estructura y Flujo Lógico", "CE 1.a, 1.j", "Secuencia top-down ordenada, inicialización de variables previa y líneas de flujo con flechas sin cruces erráticos.", "2,50 pts"),
        ("3. Bucle Mientras y Decisiones", "CE 1.a, 1.g", "Rombo del bucle con retorno cerrado correctamente. Decisiones anidadas con ramas SÍ y NO claramente rotuladas.", "3,00 pts"),
        ("4. Fidelidad al Pseudocódigo", "CE 1.g, 1.j", "Representa al 100% las operaciones de entrada/salida, los incrementos de contadores/acumuladores y el resumen final.", "2,00 pts")
    ]
    for i, r_row in enumerate(rub_data, start=1):
        for j in range(4):
            cell = t_rub.cell(i, j)
            set_cell_margins(cell, 50, 50, 80, 80)
            if i % 2 == 1:
                set_cell_background(cell, HEX_BG_ALT)
            p_c = cell.paragraphs[0]
            if j == 3:
                p_c.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                r_pt = p_c.add_run(r_row[j])
                r_pt.font.bold = True
                r_pt.font.color.rgb = RGB_PRIMARY
            else:
                p_c.add_run(r_row[j])

    # Salto de página para el espacio de trabajo del alumno
    doc.add_page_break()
    p_area = doc.add_paragraph()
    p_area.paragraph_format.space_before = Pt(0)
    p_area.paragraph_format.space_after = Pt(6)
    r_area = p_area.add_run("ESPACIO DE TRABAJO PARA EL ALUMNADO: DIBUJO DEL DIAGRAMA DE FLUJO ANSI")
    r_area.font.name = "Calibri"
    r_area.font.size = Pt(11)
    r_area.font.bold = True
    r_area.font.color.rgb = RGB_PRIMARY

    # Gran recuadro de trabajo
    t_box = doc.add_table(rows=1, cols=1)
    t_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_box = t_box.cell(0, 0)
    cell_box.width = Inches(7.0)
    set_cell_background(cell_box, "FAFAFA")
    set_cell_margins(cell_box, 140, 140, 140, 140)
    tcPr = cell_box._tc.get_or_add_tcPr()
    borders_box = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:left w:val="single" w:sz="8" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:top w:val="single" w:sz="8" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:right w:val="single" w:sz="8" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="{HEX_BORDER}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders_box)
    p_in = cell_box.paragraphs[0]
    p_in.paragraph_format.line_spacing = Pt(28)
    p_in.add_run("// Dibuja aquí el diagrama de flujo normalizado con regla o a mano alzada respetando las formas ANSI X3.5\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n").font.color.rgb = RGB_MUTED

    # Salto de página para la SOLUCIÓN DEL PROFESOR
    doc.add_page_break()
    p_sol = doc.add_paragraph()
    p_sol.paragraph_format.space_before = Pt(4)
    p_sol.paragraph_format.space_after = Pt(4)
    r_sol = p_sol.add_run("SOLUCIÓN OFICIAL DE REFERENCIA (GUÍA DEL PROFESOR)")
    r_sol.font.name = "Calibri"
    r_sol.font.size = Pt(13)
    r_sol.font.bold = True
    r_sol.font.color.rgb = RGB_PRIMARY

    p_sol_desc = doc.add_paragraph()
    p_sol_desc.paragraph_format.space_after = Pt(8)
    p_sol_desc.add_run(
        "Diagrama de flujo oficial resuelto según la norma ANSI X3.5. "
        "Verifica que el alumno haya empleado los óvalos para Inicio/Fin, paralelogramos para operaciones de entrada/salida, "
        "rectángulos para asignaciones (←) y rombos para las bifurcaciones con el lazo cerrado de retorno del Mientras."
    )

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    doc.add_picture(img_diagram_path, width=Inches(5.4))

    doc.save(doc_path)
    print(f"Documento 1 generado: {doc_path}")

# -------------------------------------------------------------
# Documento 2: Diagrama de Flujo -> Pseudocódigo
# -------------------------------------------------------------
def build_doc_ejercicio2(doc_path, img_diagram_path):
    doc = Document()
    add_header_footer(doc, "Examen Práctico UD01 · De Diagrama a Pseudocódigo")

    add_student_box(doc)

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(14)
    p_title.paragraph_format.space_after = Pt(2)
    r = p_title.add_run("EXAMEN PRÁCTICO: DE DIAGRAMA ANSI A PSEUDOCÓDIGO")
    r.font.name = "Calibri"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = RGB_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(10)
    r2 = p_sub.add_run("Unidad 1: Introducción a la Programación | Duración: 50 minutos | Calificación: 10,00 puntos")
    r2.font.name = "Calibri"
    r2.font.size = Pt(10)
    r2.font.color.rgb = RGB_MUTED

    # Enunciado Directo
    p_enunc = doc.add_paragraph()
    p_enunc.paragraph_format.space_before = Pt(4)
    p_enunc.paragraph_format.space_after = Pt(6)
    r_e = p_enunc.add_run(
        "ENUNCIADO DEL EJERCICIO:\n"
        "Dado el siguiente DIAGRAMA DE FLUJO ANSI para el tasador logístico de envíos 'LogistiCheck', "
        "escribe en el espacio pautado el ALGORITMO EN PSEUDOCÓDIGO EQUIVALENTE para resolver el problema, "
        "aplicando rigurosamente las convenciones de pseudocódigo estructurado con PSeInt (Secciones 7.3, 8 y 9 de la Unidad 1): "
        "declaración formal de variables con 'Definir ... Como Tipo', lectura de datos con 'Leer', visualización con 'Escribir', "
        "asignación direccional con flecha '\u2190' y estructuras de selección 'Si ... Entonces ... SiNo ... FinSi' con sangrado estricto."
    )
    r_e.font.name = "Calibri"
    r_e.font.size = Pt(10)

    # Diagrama Gráfico
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(6)
    doc.add_picture(img_diagram_path, width=Inches(5.0))

    # Rúbrica de Calificación
    p_r_title = doc.add_paragraph()
    p_r_title.paragraph_format.space_before = Pt(8)
    p_r_title.paragraph_format.space_after = Pt(2)
    r_rt = p_r_title.add_run("RÚBRICA DE CALIFICACIÓN (0 A 10 PUNTOS)")
    r_rt.font.name = "Calibri"
    r_rt.font.size = Pt(11)
    r_rt.font.bold = True
    r_rt.font.color.rgb = RGB_PRIMARY

    t_rub = doc.add_table(rows=5, cols=4)
    t_rub.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_rub)
    headers_rub = ["Aspecto Evaluado", "Criterios", "Indicadores de Logro", "Puntuación"]
    for j, h in enumerate(headers_rub):
        cell = t_rub.cell(0, j)
        set_cell_background(cell, HEX_PRIMARY)
        set_cell_margins(cell, 60, 60, 80, 80)
        p_h = cell.paragraphs[0]
        p_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_h.add_run(h)
        run.font.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    rub_data_2 = [
        ("1. Estructura y Variables", "CE 1.a, 1.d", "Cabecera Algoritmo/FinAlgoritmo y declaración exacta con 'Definir ... Como Tipo' (Real y Caracter).", "2,00 pts"),
        ("2. Operaciones de Entrada/Salida", "CE 1.j", "Lectura correcta de magnitudes ('Leer peso, distancia', 'Leer esSocio') y mensajes informativos con 'Escribir'.", "2,00 pts"),
        ("3. Asignaciones y Operaciones", "CE 1.g", "Asignación direccional con flecha (\u2190), precedencia en fórmulas y cálculo exacto de subtotales y descuentos.", "2,50 pts"),
        ("4. Estructuras de Selección", "CE 1.a, 1.g", "Traducción fiel de los 4 rombos de decisión a sentencias 'Si-SiNo-FinSi' bien anidadas y con sangrado formal.", "3,50 pts")
    ]
    for i, r_row in enumerate(rub_data_2, start=1):
        for j in range(4):
            cell = t_rub.cell(i, j)
            set_cell_margins(cell, 50, 50, 80, 80)
            if i % 2 == 1:
                set_cell_background(cell, HEX_BG_ALT)
            p_c = cell.paragraphs[0]
            if j == 3:
                p_c.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                r_pt = p_c.add_run(r_row[j])
                r_pt.font.bold = True
                r_pt.font.color.rgb = RGB_PRIMARY
            else:
                p_c.add_run(r_row[j])

    # Salto de página para el espacio de trabajo del alumno
    doc.add_page_break()
    p_area = doc.add_paragraph()
    p_area.paragraph_format.space_before = Pt(0)
    p_area.paragraph_format.space_after = Pt(6)
    r_area = p_area.add_run("ESPACIO DE TRABAJO PARA EL ALUMNADO: REDACCIÓN DEL PSEUDOCÓDIGO (PSEINT)")
    r_area.font.name = "Calibri"
    r_area.font.size = Pt(11)
    r_area.font.bold = True
    r_area.font.color.rgb = RGB_PRIMARY

    # Cuadro pautado para redactar
    t_box = doc.add_table(rows=1, cols=1)
    t_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_box = t_box.cell(0, 0)
    cell_box.width = Inches(7.0)
    set_cell_background(cell_box, "FAFAFA")
    set_cell_margins(cell_box, 140, 140, 140, 140)
    tcPr = cell_box._tc.get_or_add_tcPr()
    borders_box = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:left w:val="single" w:sz="12" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'  <w:top w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:right w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders_box)
    p_in = cell_box.paragraphs[0]
    p_in.paragraph_format.line_spacing = Pt(24)
    p_in.add_run("Algoritmo LogistiCheck\n    // Escribe aquí el pseudocódigo formal respetando la indentación de bloques (4 espacios)\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nFinAlgoritmo").font.color.rgb = RGB_MUTED

    # Salto de página para la SOLUCIÓN DEL PROFESOR
    doc.add_page_break()
    p_sol = doc.add_paragraph()
    p_sol.paragraph_format.space_before = Pt(4)
    p_sol.paragraph_format.space_after = Pt(4)
    r_sol = p_sol.add_run("SOLUCIÓN OFICIAL DE REFERENCIA (GUÍA DEL PROFESOR)")
    r_sol.font.name = "Calibri"
    r_sol.font.size = Pt(13)
    r_sol.font.bold = True
    r_sol.font.color.rgb = RGB_PRIMARY

    p_sol_desc = doc.add_paragraph()
    p_sol_desc.paragraph_format.space_after = Pt(8)
    p_sol_desc.add_run(
        "Pseudocódigo estructurado canónico en sintaxis estricta PSeInt correspondiente de forma unívoca al diagrama de flujo. "
        "Verifica que el alumno declare las variables de tipos Real y Caracter, emplee asignaciones con flecha (\u2190) "
        "y anide correctamente las bifurcaciones condicionales cerradas con FinSi."
    )

    sol_pseudocode = [
        "Algoritmo LogistiCheck",
        "    Definir peso, distancia Como Real",
        "    Definir tarifaBase, recargoPeso, costeKm, subtotal, descuento, totalPagar Como Real",
        "    Definir esSocio Como Caracter",
        "",
        "    Escribir '=== SISTEMA DE TARIFICACION LOGISTICHECK ==='",
        "    Escribir 'Introduzca el peso del paquete en kg:'",
        "    Leer peso",
        "    Escribir 'Introduzca la distancia del envio en km:'",
        "    Leer distancia",
        "",
        "    // 1. Validacion inicial de datos de entrada (Decision 1 del diagrama)",
        "    Si (peso <= 0) O (distancia <= 0) Entonces",
        "        Escribir 'Error: Los datos del envio no son validos.'",
        "    SiNo",
        "        tarifaBase \u2190 5.0",
        "",
        "        // 2. Evaluacion de recargo por sobrepeso (> 10 kg) (Decision 2)",
        "        Si peso > 10 Entonces",
        "            recargoPeso \u2190 (peso - 10) * 1.50",
        "        SiNo",
        "            recargoPeso \u2190 0.0",
        "        FinSi",
        "",
        "        // 3. Evaluacion de coste por kilometraje (Decision 3)",
        "        Si distancia > 100 Entonces",
        "            costeKm \u2190 distancia * 0.20",
        "        SiNo",
        "            costeKm \u2190 distancia * 0.10",
        "        FinSi",
        "",
        "        subtotal \u2190 tarifaBase + recargoPeso + costeKm",
        "",
        "        // 4. Comprobacion de cliente socio (Decision 4)",
        "        Escribir 'El cliente dispone de membresia de socio? (S/N):'",
        "        Leer esSocio",
        "",
        "        Si (esSocio = 'S') O (esSocio = 's') Entonces",
        "            descuento \u2190 subtotal * 0.15",
        "        SiNo",
        "            descuento \u2190 0.0",
        "        FinSi",
        "",
        "        totalPagar \u2190 subtotal - descuento",
        "",
        "        // 5. Desglose final de facturacion (Salida en paralelogramo)",
        "        Escribir '--------------------------------------'",
        "        Escribir 'Subtotal del envio: ', subtotal, ' EUR'",
        "        Escribir 'Descuento aplicado: ', descuento, ' EUR'",
        "        Escribir 'TOTAL A PAGAR:      ', totalPagar, ' EUR'",
        "        Escribir '--------------------------------------'",
        "    FinSi",
        "FinAlgoritmo"
    ]
    add_code_block(doc, sol_pseudocode)

    doc.save(doc_path)
    print(f"Documento 2 generado: {doc_path}")

def main():
    img_dir = os.path.join("Docs", "Examenes", "img")
    os.makedirs(img_dir, exist_ok=True)

    img_diag_logisti = os.path.join(img_dir, "diagrama_logisticheck.png")
    img_diag_fest = os.path.join(img_dir, "diagrama_festcontrol.png")

    doc_ej1 = os.path.join("Docs", "Examenes", "Ejercicio1_Pseudocodigo_a_Diagrama.docx")
    doc_ej2 = os.path.join("Docs", "Examenes", "Ejercicio2_Diagrama_a_Pseudocodigo.docx")

    build_doc_ejercicio1(doc_ej1, img_diag_fest)
    build_doc_ejercicio2(doc_ej2, img_diag_logisti)

    print("\nAmbos exámenes en formato limpio y enfocado generados correctamente.")

if __name__ == "__main__":
    main()
