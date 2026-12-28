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

    def test_every_symbol_has_one_plain_drawing(self):
        for symbol in self.symbols:
            drawing = ElementTree.parse(os.path.join(LIBRARY, symbol["svg"])).getroot()
            for element in drawing.iter():
                self.assertNotIn(element.tag.split("}")[-1], ("script", "foreignObject", "image", "use"), symbol["id"])
        self.assertEqual(len(os.listdir(os.path.join(LIBRARY, "svg"))), 54)

    def test_the_page_says_what_the_data_says(self):
        for symbol in self.symbols:
            text = symbol.get("minimum_response") or symbol["default_meaning"].replace(" — ", ": ")
            row = "| " + symbol["name"] + " | `" + symbol["id"] + "` | " + text + " |"
            self.assertIn(row, self.page)
        self.assertEqual(len(re.findall(r"`glyphonics\.[a-z.]+`", self.page)), 54)
        for rule in self.library["rules"]:
            self.assertIn("- " + rule, self.page)


if __name__ == "__main__":
    unittest.main()
