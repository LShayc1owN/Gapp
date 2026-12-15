"""Package original monochrome paths as an SF Symbols SVG and Xcode symbolset."""

import argparse
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET


WEIGHTS = (
    "Ultralight", "Thin", "Light", "Regular", "Medium", "Semibold",
    "Bold", "Heavy", "Black",
)
SCALES = {"S": (140, 0.783), "M": (270, 1.0), "L": (400, 1.29)}
MASTERS = ("Ultralight-S", "Regular-S", "Black-S")
COMMANDS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "Q": 4, "Z": 0}
NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"
SEGMENT = re.compile(rf"([MLHVCQZ])((?:[\s,]*{NUMBER})*)")


def path_signature(path):
    """Check the outlined path subset used by this builder."""
    if not isinstance(path, str) or not path.strip():
        raise ValueError("Each path must be a nonempty SVG path string.")
    path = path.strip()
    position = 0
    contour_open = False
    signature = []
    for segment in SEGMENT.finditer(path):
        if path[position:segment.start()].strip():
            raise ValueError("Use explicit absolute M, L, H, V, C, Q, and Z commands.")
        command, coordinates = segment.groups()
        if len(re.findall(NUMBER, coordinates)) != COMMANDS[command]:
            raise ValueError(f"Write out each {command} command with its own coordinates.")
        if (command == "M") == contour_open:
            raise ValueError("Start each contour with M and close it with Z.")
        contour_open = command != "Z"
        signature.append(command)
        position = segment.end()
    if not signature or contour_open or path[position:].strip():
        raise ValueError("Each contour must end with Z.")
    return tuple(signature)


def read_variants(source, variable):
    variants = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(variants, dict):
        raise ValueError("Provide a JSON object keyed by SF Symbols variant names.")
    layers = {}
    signatures = {}
    for name, parts in variants.items():
        weight, _, scale = name.partition("-")
        if weight not in WEIGHTS or scale not in SCALES:
            raise ValueError(f"Unknown SF Symbols variant: {name}.")
        if isinstance(parts, list):
            parts = {"body": parts[0]} if len(parts) == 1 else {
                f"part-{index}": path for index, path in enumerate(parts, start=1)
            }
        if not isinstance(parts, dict) or not parts:
            raise ValueError(f"{name} must map layer names to filled paths.")
        if any(not re.fullmatch(r"[a-z][a-z0-9-]*", layer) for layer in parts):
            raise ValueError(f"{name} layer names must use lowercase letters, digits, or hyphens.")
        try:
            signatures[name] = tuple((layer, path_signature(path)) for layer, path in parts.items())
        except ValueError as error:
            raise ValueError(f"{name}: {error}") from error
        layers[name] = parts
    required = MASTERS if variable else ("Regular-M",)
    if missing := [name for name in required if name not in variants]:
        raise ValueError("Missing variants: " + ", ".join(missing))
    if variable and len({signatures[name] for name in MASTERS}) != 1:
        raise ValueError("The three masters need matching layer names, order, and path commands.")
    return layers


def number(value):
    return f"{value:.7f}".rstrip("0").rstrip(".")


def add_guide(group, name, x1, y1, x2, y2):
    ET.SubElement(group, "line", {
        "id": name, "x1": number(x1), "y1": number(y1),
        "x2": number(x2), "y2": number(y2),
    })


def build_template(name, variants):
    # Each row aligns to a 72-unit cap-height box. A slot uses the same
    # optical center for all weights, with horizontal advance set by its guides.
    svg = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg", "version": "1.1",
        "viewBox": "0 0 1470 460",
    })
    notes = ET.SubElement(svg, "g", id="Notes")
    ET.SubElement(notes, "rect", id="artboard", x="0", y="0",
                  width="1470", height="460", fill="white")
    ET.SubElement(notes, "text", id="template-version", x="25", y="440").text = "Template v.3.0"
    ET.SubElement(notes, "text", id="descriptive-name", x="25", y="28").text = name
    guides = ET.SubElement(svg, "g", {
        "id": "Guides", "fill": "none", "stroke": "#27AAE1", "stroke-width": "0.5",
    })
    symbols = ET.SubElement(svg, "g", id="Symbols", fill="#000")
    for scale, (baseline, ratio) in SCALES.items():
        capline = baseline - 72
        add_guide(guides, f"Baseline-{scale}", 25, baseline, 1445, baseline)
        add_guide(guides, f"Capline-{scale}", 25, capline, 1445, capline)
        factor = 3.6 * ratio
        for index, weight in enumerate(WEIGHTS):
            variant = f"{weight}-{scale}"
            if variant not in variants:
                continue
            center = 115 + index * 155
            half_advance = 12 * factor
            for side, x in (("left", center - half_advance), ("right", center + half_advance)):
                add_guide(guides, f"{side}-margin-{variant}", x, capline - 15, x, baseline + 20)
            transform = (
                f"matrix({number(factor)} 0 0 {number(factor)} "
                f"{number(center - half_advance)} {number(baseline - 36 - half_advance)})"
            )
            group = ET.SubElement(symbols, "g", id=variant, transform=transform)
            for layer, path in variants[variant].items():
                ET.SubElement(group, "path", id=f"{variant}-{layer}", d=path)
    ET.indent(svg)
    return ET.ElementTree(svg)


def write_asset(catalog, name, variants):
    symbolset = catalog / f"{name}.symbolset"
    template = build_template(name, variants)
    symbolset.mkdir(parents=True)
    info = {"author": "xcode", "version": 1}
    catalog_info = catalog / "Contents.json"
    if not catalog_info.exists():
        catalog_info.write_text(json.dumps({"info": info}, indent=2) + "\n", encoding="utf-8")
    filename = f"{name}.svg"
    symbol_info = {"info": info, "symbols": [{"filename": filename, "idiom": "universal"}]}
    (symbolset / "Contents.json").write_text(json.dumps(symbol_info, indent=2) + "\n", encoding="utf-8")
    svg = symbolset / filename
    template.write(svg, encoding="utf-8", xml_declaration=True)
    return svg


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Name of the custom symbol and Xcode asset.")
    parser.add_argument("source", type=Path, help="JSON file mapping variants to closed SVG paths.")
    parser.add_argument("--catalog", type=Path, default=Path("Symbols.xcassets"))
    parser.add_argument("--variable", action="store_true", help="Require compatible interpolation masters.")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.name):
        parser.error("Use a symbol name with letters, digits, periods, underscores, or hyphens.")
    if args.catalog.suffix != ".xcassets":
        parser.error("The asset catalog path must end in .xcassets.")
    try:
        variants = read_variants(args.source, args.variable)
        svg = write_asset(args.catalog, args.name, variants)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(svg)


if __name__ == "__main__":
    main()
