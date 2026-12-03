from __future__ import annotations

"""Generate a synthetic mixed Arabic-English DOCX fixture for BidiCraft.

Run from the repository root:
    python tools/create_fixtures.py

The generated file is intentionally a baseline fixture, not a repaired file.
It contains no private or real student data.
"""

import struct
import tempfile
import zlib
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from docx.opc.constants import RELATIONSHIP_TYPE as RT


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "tests" / "fixtures"
OUTPUT_FILE = OUTPUT_DIR / "arabic_bilingual_baseline.docx"


def _png_chunk(kind: bytes, data: bytes) -> bytes:
    body = kind + data
    return (
        struct.pack(">I", len(data))
        + body
        + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    )


def make_test_image(path: Path, width: int = 320, height: int = 120) -> None:
    """Create a tiny decorative PNG using only the Python standard library."""
    rows = []
    for y in range(height):
        row = bytearray([0])  # PNG filter: None
        for x in range(width):
            border = x < 5 or y < 5 or x >= width - 5 or y >= height - 5
            stripe = (x // 20) % 2 == 0
            if border:
                pixel = (0, 198, 255, 255)
            elif stripe:
                pixel = (18, 48, 74, 255)
            else:
                pixel = (11, 20, 32, 255)
            row.extend(pixel)
        rows.append(bytes(row))

    raw = b"".join(rows)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
        + _png_chunk(b"IDAT", zlib.compress(raw, level=9))
        + _png_chunk(b"IEND", b"")
    )
    path.write_bytes(png)


def add_hyperlink(paragraph, text: str, url: str) -> None:
    """Add a real external hyperlink relationship to a paragraph."""
    relationship_id = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)

    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), relationship_id)

    run = OxmlElement("w:r")
    properties = OxmlElement("w:rPr")

    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    properties.append(color)

    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    properties.append(underline)

    run.append(properties)
    text_element = OxmlElement("w:t")
    text_element.text = text
    run.append(text_element)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_page_note(document, text: str) -> None:
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(2)
    paragraph.paragraph_format.space_after = Pt(5)
    run = paragraph.add_run(text)
    run.italic = True
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(100, 110, 120)


def build_fixture() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

    styles = document.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(11)
    styles["Title"].font.name = "Arial"
    styles["Title"].font.size = Pt(22)
    styles["Heading 1"].font.name = "Arial"
    styles["Heading 1"].font.size = Pt(16)
    styles["Heading 2"].font.name = "Arial"
    styles["Heading 2"].font.size = Pt(13)

    # Deliberately do not set paragraph/run RTL properties here.
    # This gives repair candidates a reproducible baseline to inspect.
    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    header.add_run("BidiCraft Test Fixture | مستند اختبار اصطناعي")

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Synthetic test document — no personal data")

    title = document.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run("اختبار المستندات ثنائية الاتجاه")
    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = subtitle.add_run("Arabic–English DOCX Baseline")
    r.bold = True
    r.font.color.rgb = RGBColor(0, 120, 160)

    add_page_note(
        document,
        "Purpose: a repeatable synthetic baseline for testing RTL/BiDi diagnosis and repair.",
    )

    document.add_heading("1. فقرة عربية تحتوي على مصطلحات إنجليزية", level=1)
    document.add_paragraph(
        "يستخدم المطور Python لبناء التطبيقات، وقد يتصل التطبيق بواجهة API "
        "ويتفاعل مع قاعدة بيانات PostgreSQL. يجب أن تبقى المصطلحات الإنجليزية "
        "في مواضعها الطبيعية داخل الجملة العربية."
    )

    document.add_heading("2. بداية الفقرة بمصطلح لاتيني", level=1)
    document.add_paragraph(
        "API هو اختصار لعبارة Application Programming Interface، "
        "ويُستخدم للتواصل بين مكونات البرامج المختلفة."
    )
    document.add_paragraph(
        "Python 3.14.5 إصدار تجريبي ضمن هذه المجموعة، بينما API v2.3 "
        "يمثل رقم إصدار افتراضياً لخدمة برمجية."
    )

    document.add_heading("3. الأرقام والروابط وعلامات الترقيم", level=1)
    document.add_paragraph(
        "تبلغ نسبة النجاح المتوقعة 98.5%، والتاريخ المرجعي هو 2026-12-03، "
        "ورقم الإصدار هو (v2.3) مع مرجع [DOCX-RTL-01]."
    )
    link_paragraph = document.add_paragraph()
    link_paragraph.add_run("رابط توثيقي تجريبي: ")
    add_hyperlink(link_paragraph, "https://example.com/bidicraft", "https://example.com/bidicraft")
    email_paragraph = document.add_paragraph()
    email_paragraph.add_run("بريد تجريبي: support@example.com")

    document.add_heading("4. قائمة مختلطة", level=1)
    for item in [
        "تثبيت Python ثم التحقق من الإصدار Python 3.14.5.",
        "فحص الاتصال باستخدام API.",
        "حفظ التقرير بصيغة DOCX.",
    ]:
        document.add_paragraph(item, style="List Bullet")

    document.add_heading("5. جدول بترتيب قراءة عربي مقصود", level=1)
    document.add_paragraph(
        "المقصود أن يكون عمود «الخاصية» أول عمود في القراءة العربية "
        "(العمود الأيمن بصرياً عند تطبيق اتجاه الجدول من اليمين إلى اليسار)."
    )
    table = document.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.rows[0].cells[0].text = "الخاصية"
    table.rows[0].cells[1].text = "القيمة"
    for key, value in [
        ("لغة المستند", "Arabic + English"),
        ("نوع الملف", "DOCX"),
        ("محرك المعالجة", "python-docx"),
    ]:
        cells = table.add_row().cells
        cells[0].text = key
        cells[1].text = value

    document.add_heading("6. صورة مضمّنة", level=1)
    document.add_paragraph(
        "الصورة التالية أصلية ومولدة لهذا الاختبار، والغرض منها التأكد "
        "من المحافظة على ملفات الوسائط والعلاقات داخل حزمة DOCX."
    )

    with tempfile.TemporaryDirectory(prefix="bidicraft_fixture_") as temp_dir:
        image_path = Path(temp_dir) / "synthetic_asset.png"
        make_test_image(image_path)
        picture_paragraph = document.add_paragraph()
        picture_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        picture_paragraph.add_run().add_picture(str(image_path), width=Inches(3.2))

    document.add_heading("7. محارف BiDi صريحة تحتاج إلى الحذر", level=1)
    document.add_paragraph(
        "هذه فقرة اصطناعية تحتوي عمداً على محارف اتجاه غير مرئية: "
        "نص عربي قبل \u2067English isolate\u2069 ثم نص عربي بعده."
    )
    document.add_paragraph(
        "Code point inventory: U+2067 (RLI), U+2069 (PDI), U+200F (RLM)."
    )
    document.add_paragraph(
        "قاعدة الاختبار: لا تحذف الأداة محارف التحكم الصريحة تلقائياً؛ "
        "يجب أن تكتشفها أو تعرضها للمراجعة إذا لم تستطع تحديد المقصود."
    )

    document.add_heading("8. ملاحظات الاختبار", level=1)
    document.add_paragraph(
        "هذا المستند لا يمثل مستنداً مصححاً. إنه خط أساس لاختبار التشخيص "
        "والإصلاح. يجب تشغيل كل أداة على نسخة مستقلة، والاحتفاظ بهذا الأصل "
        "دون تعديل."
    )

    document.core_properties.title = "BidiCraft Arabic-English DOCX Baseline"
    document.core_properties.subject = "Synthetic RTL and BiDi repair test fixture"
    document.core_properties.author = "BidiCraft Test Generator"
    document.core_properties.keywords = "BidiCraft, Arabic, English, RTL, BiDi, DOCX"

    document.save(OUTPUT_FILE)
    return OUTPUT_FILE


if __name__ == "__main__":
    output = build_fixture()
    print(f"Created: {output}")
    print(f"Size: {output.stat().st_size:,} bytes")
    print("Synthetic fixture only; no real or personal content was used.")
