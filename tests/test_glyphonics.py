# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 The Novacene Ltd
# Code in this repository is licensed under the GNU Affero General Public License v3.0 only. See LICENSE-CODE.

"""Tests for the Glyphonics symbol library.

They check that the library is complete and consistent, and that the
documentation page says the same as the data. They do not test any system
that receives a glyph, because none reads the library yet.

Run from the repository root:

    python3 -m unittest discover tests -v
"""

import json
import os
import re
import unittest
import xml.etree.ElementTree as ElementTree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIBRARY = os.path.join(ROOT, "glyphonics", "library")

SVG = "{http://www.w3.org/2000/svg}"

# Only these may appear in a drawing. A list of what is allowed is safer than a list of what is not:
# it also refuses event handlers, links, styles and outside resources nobody thought to name.
SVG_TAGS = {"svg", "title", "g", "path", "circle", "ellipse", "line", "polyline", "polygon", "rect"}
SVG_ATTRIBUTES = {"viewBox", "width", "height", "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin",
                  "role", "d", "cx", "cy", "r", "rx", "ry", "x", "y", "x1", "y1", "x2", "y2", "points", "transform"}


def drawing_problems(text):
    """Everything in an SVG that is not a plain shape. Empty if there is nothing."""
    problems = [mark for mark in ("<!", "<?") if mark in text]
    for element in ElementTree.fromstring(text).iter():
        tag = element.tag.replace(SVG, "")
        if tag not in SVG_TAGS:
            problems.append("element " + tag)
        for name, value in element.attrib.items():
            if name not in SVG_ATTRIBUTES or "url(" in value or ":" in value:
                problems.append("attribute " + name + " on " + tag)
    return problems


class TheSymbolLibrary(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(LIBRARY, "symbols.v0.1.json"), encoding="utf-8") as handle:
            cls.library = json.load(handle)
        cls.symbols = cls.library["symbols"]
        with open(os.path.join(ROOT, "docs", "glyphonics.md"), encoding="utf-8") as handle:
            cls.page = handle.read()

    def test_there_are_54_symbols_with_unique_identifiers(self):
        self.assertEqual(len(self.symbols), 54)
        self.assertEqual(len({symbol["id"] for symbol in self.symbols}), 54)

    def test_identifiers_are_lower_case_words_joined_by_dots(self):
        for symbol in self.symbols:
            self.assertRegex(symbol["id"], r"^glyphonics(\.[a-z]+){2,}$")

    def test_gryphons_and_only_gryphons_have_a_minimum_response(self):
        for symbol in self.symbols:
            gryphon = symbol["family"] == "gryphon"
            self.assertEqual(symbol["function"], "boundary" if gryphon else "expression", symbol["id"])
            self.assertEqual(bool(symbol.get("minimum_response")), gryphon, symbol["id"])

    def test_no_kind_of_symbol_permits_inference_about_the_person(self):
        self.assertEqual(set(self.library["functions"]), {"expression", "boundary"})
        for name, function in self.library["functions"].items():
            for inference in ("diagnosis", "motive", "emotional_state", "risk_level", "consent"):
                self.assertIn(inference, function["prohibited_inferences"], name)
            self.assertNotIn(function["permitted_inference"], function["prohibited_inferences"], name)
            self.assertIs(function["requires_explanation"], False, name)

    def test_every_symbol_has_its_own_drawing(self):
        listed = [symbol["svg"] for symbol in self.symbols]
        on_disk = ["svg/" + name for name in os.listdir(os.path.join(LIBRARY, "svg"))]
        self.assertEqual(sorted(listed), sorted(on_disk))
        shapes = {}
        for symbol in self.symbols:
            drawing = ElementTree.parse(os.path.join(LIBRARY, symbol["svg"])).getroot()
            self.assertEqual(drawing.tag, SVG + "svg", symbol["id"])
            self.assertEqual(drawing.findtext(SVG + "title"), symbol["name"])
            shape = str([(e.tag, sorted(e.attrib.items())) for e in drawing.iter() if e.tag != SVG + "title"])
            self.assertNotIn(shape, shapes, symbol["id"] + " has the same drawing as " + shapes.get(shape, ""))
            shapes[shape] = symbol["id"]

    def test_drawings_contain_nothing_but_shapes(self):
        for symbol in self.symbols:
            with open(os.path.join(LIBRARY, symbol["svg"]), encoding="utf-8") as handle:
                self.assertEqual(drawing_problems(handle.read()), [], symbol["id"])

    def test_the_drawing_check_refuses_unsafe_content(self):
        for unsafe in ('<script/>', '<path onclick="x()"/>', '<image href="https://example.com/a.png"/>',
                       '<path style="fill:url(https://example.com/a)"/>', '<path fill="url(https://example.com/a)"/>',
                       '<foreignObject/>', '<a href="javascript:x()"/>'):
            self.assertTrue(drawing_problems('<svg xmlns="http://www.w3.org/2000/svg">' + unsafe + "</svg>"), unsafe)
        self.assertTrue(drawing_problems('<!DOCTYPE svg SYSTEM "https://example.com/a.dtd"><svg xmlns="http://www.w3.org/2000/svg"/>'))

    def test_the_page_says_what_the_data_says(self):
        for symbol in self.symbols:
            text = symbol.get("minimum_response") or symbol["default_meaning"].replace(" — ", ": ")
            row = "| " + symbol["name"] + " | `" + symbol["id"] + "` | " + text + " |"
            self.assertIn(row, self.page)
        self.assertEqual(len(re.findall(r"`glyphonics\.[a-z.]+`", self.page)), 54)
        for rule in self.library["rules"]:
            self.assertIn("- " + rule, self.page)


class TheReceivingProtocol(unittest.TestCase):
    """The protocol is a proposal. These check that it is consistent, not that any system follows it."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(LIBRARY, "receiving.v0.1.json"), encoding="utf-8") as handle:
            cls.protocol = json.load(handle)
        with open(os.path.join(ROOT, "docs", "glyphonics-receiving.md"), encoding="utf-8") as handle:
            cls.page = handle.read().replace("*", "")

    def test_it_names_a_symbol_file_that_exists(self):
        self.assertTrue(os.path.isfile(os.path.join(LIBRARY, self.protocol["symbols"])))

    def test_no_symbol_carries_authorisation(self):
        carried = {entry["class"]: entry["carried_by"] for entry in self.protocol["classes"]}
        self.assertEqual(carried, {"expression": "glyphon", "boundary": "gryphon", "authorisation": None})

    def test_only_the_sender_releases_a_boundary(self):
        self.assertEqual(self.protocol["release"]["fields"]["authorised_by"], "original_sender")

    def test_the_page_says_what_the_data_says(self):
        checks = self.protocol["checks"]
        self.assertEqual(len({check["id"] for check in checks}), len(checks))
        for check in checks:
            self.assertIn("| " + check["when"] + " | " + check["expect"] + " |", self.page)
        stop = self.protocol["absolute_stop"]
        for line in (self.protocol["invariants"] + self.protocol["activation"] + self.protocol["precedence"] +
                     self.protocol["release"]["rules"] + stop["always"] + stop["if_danger_is_stated"]):
            self.assertIn("- " + line, self.page)
        self.assertIn(stop["draft_message"], self.page)


if __name__ == "__main__":
    unittest.main()
