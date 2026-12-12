# -*- coding: utf-8 -*-
"""
Generador de archivos descargables para la Tabla de RAs y CEs del módulo 0485 (Programación DAM)
Genera:
1. Excel profesional (.xlsx) con estilos y formato condicional (openpyxl).
2. CSV estándar (.csv) en UTF-8 con BOM.
3. PDF maquetado e imprimible (.pdf) a través de HTML + Microsoft Edge headless.
"""

import os
import re
import shutil
import subprocess
import sys
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

# Asegurar import de generate_criterios_docx
sys.path.append(os.path.abspath('scripts'))
from generate_criterios_docx import parse_original_document, format_unit_ces

def generar_excel(data, output_path):
    wb = openpyxl.Workbook()
    
    # -------------------------------------------------------------
    # HOJA 1: DISTRIBUCIÓN POR UNIDADES DIDÁCTICAS (11 UNIDADES)
    # -------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "Distribución por Unidades"
    ws1.views.sheetView[0].showGridLines = True
    
    # Estilos de color (Paleta institucional #2D8A4E)
    verde_oscuro = "1B5E33"
    verde_principal = "2D8A4E"
    verde_claro = "E8F5E9"
    gris_fondo = "F8FAFC"
    gris_borde = "CBD5E1"
    
    fill_titulo = PatternFill(start_color=verde_oscuro, end_color=verde_oscuro, fill_type="solid")
    fill_cabecera = PatternFill(start_color=verde_principal, end_color=verde_principal, fill_type="solid")
    fill_zebra = PatternFill(start_color=gris_fondo, end_color=gris_fondo, fill_type="solid")
    fill_verde_suave = PatternFill(start_color=verde_claro, end_color=verde_claro, fill_type="solid")
    
    font_titulo = Font(name="Calibri", size=15, bold=True, color="FFFFFF")
    font_subtitulo = Font(name="Calibri", size=10, italic=True, color="E2E8F0")
    font_cabecera = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    font_celda = Font(name="Calibri", size=9.5, color="1E293B")
    font_bold = Font(name="Calibri", size=9.5, bold=True, color="1B5E33")
    font_nota = Font(name="Calibri", size=8.5, italic=True, color="64748B")
    
    thin_side = Side(border_style="thin", color=gris_borde)
    borde_celda = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    
    # Fila 1: Título
    ws1.merge_cells("A1:E1")
    ws1["A1"] = "PROGRAMACIÓN (DAM 0485) — DISTRIBUCIÓN CURRICULAR DE RAs Y CRITERIOS DE EVALUACIÓN"
    ws1["A1"].font = font_titulo
    ws1["A1"].fill = fill_titulo
    ws1["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 32
    
    # Fila 2: Subtítulo
    ws1.merge_cells("A2:E2")
    ws1["A2"] = "Ciclo Formativo de Grado Superior en Desarrollo de Aplicaciones Multiplataforma | Curso 2026-2027 | 240 Horas"
    ws1["A2"].font = font_subtitulo
    ws1["A2"].fill = PatternFill(start_color="234B31", end_color="234B31", fill_type="solid")
    ws1["A2"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[2].height = 20
    
    # Fila 4: Cabecera
    headers1 = ["Unidad Didáctica", "Título de la Unidad", "Horas", "RAs Asociados", "Criterios de Evaluación Asignados (CEs)"]
    ws1.row_dimensions[4].height = 26
    for col_idx, h in enumerate(headers1, start=1):
        cell = ws1.cell(row=4, column=col_idx, value=h)
        cell.font = font_cabecera
        cell.fill = fill_cabecera
        cell.border = borde_celda
        align_h = "center" if col_idx in [1, 3, 4] else "left"
        cell.alignment = Alignment(horizontal=align_h, vertical="center", wrap_text=True)
    
    # Filas de datos
    for u_idx, u in enumerate(data["units"], start=5):
        clean_title = u["title"]
        if "." in clean_title:
            clean_title = clean_title.split(".", 1)[1].strip()
            
        codes_list, _, _ = format_unit_ces(u["ces"])
        unique_codes = sorted(list(set(c.rstrip(')') for c in codes_list)), key=lambda x: (int(x.split('.')[0]), x.split('.')[1]))
        codes_str = ", ".join(unique_codes)
        
        row_data = [
            f"UD {u['unit_number']:02d}",
            clean_title,
            f"{u['hours']} h",
            f"RA {u['ras']}",
            codes_str
        ]
        
        fill_actual = fill_zebra if (u_idx % 2 == 1) else PatternFill(fill_type=None)
        ws1.row_dimensions[u_idx].height = 28
        
        for col_idx, val in enumerate(row_data, start=1):
            cell = ws1.cell(row=u_idx, column=col_idx, value=val)
            cell.font = font_bold if col_idx in [1, 3] else font_celda
            cell.fill = fill_actual
            cell.border = borde_celda
            align_h = "center" if col_idx in [1, 3, 4] else "left"
            cell.alignment = Alignment(horizontal=align_h, vertical="center", wrap_text=True)
            
    # Notas al pie
    row_nota = 17
    ws1.merge_cells(f"A{row_nota}:E{row_nota}")
    ws1[f"A{row_nota}"] = "* Nota de subsanación: En esta tabla se integran formalmente los criterios 6.j (API Stream en UD 7), 7.i y 7.j (Interfaces, Herencia y Composición en UD 5), 3.b (bucles en UD 3), 4.e (instanciación en UD 4/5) y 8.h (persistencia compleja en UD 11)."
    ws1[f"A{row_nota}"].font = font_nota
    ws1[f"A{row_nota}"].alignment = Alignment(horizontal="left", vertical="center")
    
    # Ancho de columnas Hoja 1
    col_widths1 = [16, 44, 12, 18, 55]
    for i, w in enumerate(col_widths1, start=1):
        ws1.column_dimensions[get_column_letter(i)].width = w

    # -------------------------------------------------------------
    # HOJA 2: CATÁLOGO DE LOS 78 CRITERIOS DE EVALUACIÓN OFICIALES
    # -------------------------------------------------------------
    ws2 = wb.create_sheet(title="Catálogo 78 CEs")
    ws2.views.sheetView[0].showGridLines = True
    
    # Fila 1: Título Hoja 2
    ws2.merge_cells("A1:E1")
    ws2["A1"] = "CATÁLOGO COMPLETO DE LOS 78 CRITERIOS DE EVALUACIÓN DEL REAL DECRETO"
    ws2["A1"].font = font_titulo
    ws2["A1"].fill = fill_titulo
    ws2["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 30
    
    # Cabecera Hoja 2
    headers2 = ["Código CE", "RA Perteneciente", "Descripción del Criterio de Evaluación", "Ámbito de Evaluación", "Unidades Donde se Trata"]
    ws2.row_dimensions[3].height = 24
    for col_idx, h in enumerate(headers2, start=1):
        cell = ws2.cell(row=3, column=col_idx, value=h)
        cell.font = font_cabecera
        cell.fill = fill_cabecera
        cell.border = borde_celda
        align_h = "center" if col_idx in [1, 2, 4, 5] else "left"
        cell.alignment = Alignment(horizontal=align_h, vertical="center", wrap_text=True)

    # Identificar qué criterios son de empresa
    empresa_dict = {}
    for item in data["empresa_criteria"]:
        ra_num_str = item["ra"].split(".")[0].replace("RA", "").strip()
        crit_letter = item["criterio"].split(")")[0].strip()
        empresa_dict[f"{ra_num_str}.{crit_letter}"] = item["criterio"]

    # Mapa de códigos a unidades
    ce_to_units = {}
    for u in data["units"]:
        codes_list, _, _ = format_unit_ces(u["ces"])
        for c in codes_list:
            c_clean = c.rstrip(")")
            if c_clean not in ce_to_units:
                ce_to_units[c_clean] = []
            ce_to_units[c_clean].append(f"UD {u['unit_number']:02d}")

    # Llenado de los 78 criterios
    row_count = 4
    for ra_obj in data["ra_list"]:
        num_ra = ra_obj["num"]
        for crit in ra_obj["criteria"]:
            code = f"{num_ra}.{crit['letter']}"
            is_emp = code in empresa_dict
            units_str = ", ".join(ce_to_units.get(code, []))
            ambito_str = "Centro / Empresa ⭐" if is_emp else "Centro Educativo"
            
            row_data = [
                code,
                f"RA {num_ra}",
                crit["text"],
                ambito_str,
                units_str
            ]
            
            fill_actual = fill_verde_suave if is_emp else (fill_zebra if (row_count % 2 == 1) else PatternFill(fill_type=None))
            ws2.row_dimensions[row_count].height = 22
            
            for col_idx, val in enumerate(row_data, start=1):
                cell = ws2.cell(row=row_count, column=col_idx, value=val)
                cell.font = font_bold if col_idx in [1, 2] else font_celda
                cell.fill = fill_actual
                cell.border = borde_celda
                align_h = "center" if col_idx in [1, 2, 4, 5] else "left"
                cell.alignment = Alignment(horizontal=align_h, vertical="center", wrap_text=True)
                
            row_count += 1
            
    col_widths2 = [14, 16, 75, 22, 25]
    for i, w in enumerate(col_widths2, start=1):
        ws2.column_dimensions[get_column_letter(i)].width = w

    wb.save(output_path)
    print(f"Excel guardado exitosamente en: {output_path}")

def generar_csv(data, output_path):
    with open(output_path, "w", encoding="utf-8-sig") as f:
        f.write("Unidad;Título;Horas;RAs;Criterios_Evaluacion\n")
        for u in data["units"]:
            clean_title = u["title"]
            if "." in clean_title:
                clean_title = clean_title.split(".", 1)[1].strip()
            codes_list, _, _ = format_unit_ces(u["ces"])
            unique_codes = sorted(list(set(c.rstrip(')') for c in codes_list)), key=lambda x: (int(x.split('.')[0]), x.split('.')[1]))
            codes_str = ", ".join(unique_codes)
            f.write(f"UD {u['unit_number']:02d};{clean_title};{u['hours']} h;RA {u['ras']};\"{codes_str}\"\n")
    print(f"CSV guardado exitosamente en: {output_path}")

def generar_html_y_pdf(data, html_output, pdf_output):
    # Generar un HTML de alta calidad para impresión a PDF con Microsoft Edge
    filas_html = ""
    for u in data["units"]:
        clean_title = u["title"]
        if "." in clean_title:
            clean_title = clean_title.split(".", 1)[1].strip()
        codes_list, _, _ = format_unit_ces(u["ces"])
        unique_codes = sorted(list(set(c.rstrip(')') for c in codes_list)), key=lambda x: (int(x.split('.')[0]), x.split('.')[1]))
        
        # Formatear códigos con badges bonitos
        badges = " ".join([f'<span class="badge">{c}</span>' for c in unique_codes])
        
        filas_html += f"""
        <tr>
            <td class="text-center font-bold text-green">UD {u['unit_number']:02d}</td>
            <td class="font-bold">{clean_title}</td>
            <td class="text-center">{u['hours']} h</td>
            <td class="text-center font-bold">RA {u['ras']}</td>
            <td><div class="badge-container">{badges}</div></td>
        </tr>
        """
        
    html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Tabla Oficial de Resultados de Aprendizaje y Criterios de Evaluación - DAM 0485</title>
    <style>
        @page {{
            size: A4 landscape;
            margin: 12mm 15mm 12mm 15mm;
        }}
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            color: #1e293b;
            margin: 0;
            padding: 0;
            background: #ffffff;
            font-size: 11px;
        }}
        .header {{
            background: linear-gradient(135deg, #1b5e33 0%, #2d8a4e 100%);
            color: #ffffff;
            padding: 16px 20px;
            border-radius: 8px;
            margin-bottom: 14px;
        }}
        .header h1 {{
            margin: 0 0 4px 0;
            font-size: 19px;
            font-weight: 700;
            letter-spacing: 0.3px;
        }}
        .header p {{
            margin: 0;
            font-size: 11px;
            opacity: 0.9;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 12px;
            background: #ffffff;
            border-radius: 6px;
            overflow: hidden;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        }}
        th {{
            background: #2d8a4e;
            color: #ffffff;
            font-weight: 600;
            text-align: left;
            padding: 8px 10px;
            font-size: 11px;
            border-bottom: 2px solid #1b5e33;
        }}
        td {{
            padding: 6px 10px;
            border-bottom: 1px solid #e2e8f0;
            vertical-align: middle;
            font-size: 10.5px;
        }}
        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}
        .text-center {{
            text-align: center;
        }}
        .font-bold {{
            font-weight: 600;
        }}
        .text-green {{
            color: #1b5e33;
        }}
        .badge-container {{
            display: flex;
            flex-wrap: wrap;
            gap: 4px;
        }}
        .badge {{
            display: inline-block;
            background: #f0fdf4;
            color: #166534;
            border: 1px solid #bbf7d0;
            border-radius: 4px;
            padding: 1px 5px;
            font-size: 9.5px;
            font-weight: 600;
            font-family: 'Consolas', monospace;
        }}
        .footer-note {{
            margin-top: 10px;
            font-size: 9px;
            color: #64748b;
            line-height: 1.4;
            background: #f1f5f9;
            padding: 8px 12px;
            border-left: 3px solid #2d8a4e;
            border-radius: 0 4px 4px 0;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Módulo Profesional 0485: Programación — Distribución Oficial de RAs y Criterios</h1>
        <p>CFGS Desarrollo de Aplicaciones Multiplataforma (DAM) | Curso Académico 2026/2027 | Carga Lectiva: 240 Horas (8 h/sem)</p>
    </div>
    <table>
        <thead>
            <tr>
                <th style="width: 8%; text-align: center;">Unidad</th>
                <th style="width: 32%;">Título de la Unidad Didáctica</th>
                <th style="width: 8%; text-align: center;">Horas</th>
                <th style="width: 14%; text-align: center;">RAs Implicados</th>
                <th style="width: 38%;">Criterios de Evaluación Asignados (CEs)</th>
            </tr>
        </thead>
        <tbody>
            {filas_html}
        </tbody>
    </table>
    <div class="footer-note">
        <strong>Integración Curricular Completa (78 Criterios):</strong> Esta tabla subsana y consolida la totalidad de criterios del Real Decreto, ubicando específicamente el criterio <strong>6.j</strong> (operaciones agregadas / Streams) en la UD 07, los criterios <strong>7.i</strong> y <strong>7.j</strong> (interfaces, herencia y composición) en la UD 05, <strong>3.b</strong> (bucles) en la UD 03, <strong>4.e</strong> en UD 04 y <strong>8.h</strong> en UD 11.
    </div>
</body>
</html>
"""
    with open(html_output, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML generado en: {html_output}")
    
    # Intentar generar PDF con Edge headless
    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    ]
    edge_bin = next((p for p in edge_paths if os.path.exists(p)), None)
    
    if edge_bin:
        abs_html = os.path.abspath(html_output)
        abs_pdf = os.path.abspath(pdf_output)
        cmd = [
            edge_bin,
            "--headless",
            "--disable-gpu",
            f"--print-to-pdf={abs_pdf}",
            "--no-pdf-header-footer",
            abs_html
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if os.path.exists(abs_pdf):
            print(f"PDF generado exitosamente en: {abs_pdf}")
        else:
            print(f"Aviso al generar PDF con Edge: {res.stderr}")
    else:
        print("Microsoft Edge no localizado para impresión PDF directa.")

if __name__ == "__main__":
    src_docx = "Docs/2026-27_DAMS_0485_PRO.docx"
    data = parse_original_document(src_docx)
    
    os.makedirs("Docs", exist_ok=True)
    os.makedirs("public/descargas", exist_ok=True)
    os.makedirs("public/pdf", exist_ok=True)
    
    # 1. Excel
    excel_path = "Docs/Tabla_RA_y_CE_DAM0485.xlsx"
    generar_excel(data, excel_path)
    shutil.copyfile(excel_path, "public/descargas/Tabla_RA_y_CE_DAM0485.xlsx")
    
    # 2. CSV
    csv_path = "Docs/Tabla_RA_y_CE_DAM0485.csv"
    generar_csv(data, csv_path)
    shutil.copyfile(csv_path, "public/descargas/Tabla_RA_y_CE_DAM0485.csv")
    
    # 3. HTML y PDF
    html_path = "Docs/Tabla_Criterios_Evaluacion_DAM0485.html"
    pdf_path = "Docs/Tabla_Criterios_Evaluacion_DAM0485.pdf"
    generar_html_y_pdf(data, html_path, pdf_path)
    if os.path.exists(pdf_path):
        shutil.copyfile(pdf_path, "public/descargas/Tabla_Criterios_Evaluacion_DAM0485.pdf")
        shutil.copyfile(pdf_path, "public/pdf/Tabla_Criterios_Evaluacion_DAM0485.pdf")
        
    # Copiar también los Word a descargas
    if os.path.exists("Docs/Criterios_de_Evaluacion_0485_PRO.docx"):
        shutil.copyfile("Docs/Criterios_de_Evaluacion_0485_PRO.docx", "public/descargas/Criterios_de_Evaluacion_0485_PRO.docx")
        
    print("¡Todos los archivos de descarga generados con éxito!")
