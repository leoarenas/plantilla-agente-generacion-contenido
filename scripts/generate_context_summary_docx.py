from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>
"""


RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>
"""


APP_XML = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
 xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Codex</Application>
</Properties>
"""


def core_xml(title: str) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/"
 xmlns:dcterms="http://purl.org/dc/terms/"
 xmlns:dcmitype="http://purl.org/dc/dcmitype/"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>{xml_escape(title)}</dc:title>
  <dc:creator>Codex</dc:creator>
  <cp:lastModifiedBy>Codex</cp:lastModifiedBy>
</cp:coreProperties>
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a simple DOCX context summary without external dependencies."
    )
    parser.add_argument(
        "--output",
        default="output/context-summary.docx",
        help="Output DOCX path.",
    )
    parser.add_argument(
        "--title",
        default="Resumen de contexto",
        help="Main title shown inside the generated DOCX.",
    )
    return parser.parse_args()


def xml_escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def paragraph(text: str, bold: bool = False) -> str:
    escaped = xml_escape(text)
    if bold:
        return (
            '<w:p><w:r><w:rPr><w:b/></w:rPr>'
            f'<w:t xml:space="preserve">{escaped}</w:t>'
            "</w:r></w:p>"
        )
    return f'<w:p><w:r><w:t xml:space="preserve">{escaped}</w:t></w:r></w:p>'


def build_document(title: str) -> str:
    lines = [
        paragraph(title, bold=True),
        paragraph("Proyecto: plantilla de content-engine para Codex"),
        paragraph(""),
        paragraph("1. Reglas clave", bold=True),
        paragraph("- Trabajar el sistema como repo o workspace de Codex, no como chat aislado."),
        paragraph("- Usar siempre un brief de marca reutilizable antes de producir contenido final."),
        paragraph("- Proponer 2 o 3 angulos antes de redactar por canal, salvo pedido explicito de ir directo a drafts."),
        paragraph("- Mantener revision humana antes de cualquier publicacion real."),
        paragraph("- Separar claramente fuente, angulos, drafts, review y payload de publicacion por cada corrida."),
        paragraph("- Mantener secretos fuera de git; usar archivos ejemplo y variables locales."),
        paragraph(""),
        paragraph("2. Estructura base", bold=True),
        paragraph("- Skill principal: skills/content-engine/"),
        paragraph("- Runtime local: content-engine-runtime/"),
        paragraph("- Bootstrap: skills/content-engine/scripts/bootstrap_content_engine.py"),
        paragraph("- Corridas nuevas: skills/content-engine/scripts/new_run.py"),
        paragraph("- Publicacion: skills/content-engine/scripts/publish_upload_post.py"),
        paragraph("- Instalador Windows: install-agent.ps1"),
        paragraph(""),
        paragraph("3. Proximos pasos", bold=True),
        paragraph("- Completar el brief de marca."),
        paragraph("- Cargar claves locales si se van a usar integraciones externas."),
        paragraph("- Crear una corrida nueva y trabajar source, angles, drafts y review."),
        paragraph("- Publicar solo despues de aprobacion explicita."),
    ]

    body = "".join(lines)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {body}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>
"""


def main() -> None:
    args = parse_args()
    output_path = Path(args.output).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with ZipFile(output_path, "w", compression=ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", CONTENT_TYPES)
        zf.writestr("_rels/.rels", RELS)
        zf.writestr("docProps/app.xml", APP_XML)
        zf.writestr("docProps/core.xml", core_xml(args.title))
        zf.writestr("word/document.xml", build_document(args.title))

    print(output_path)


if __name__ == "__main__":
    main()
