# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 The Novacene Ltd
"""Checks for the experimental 0.3 symbol manifest, not runtime behaviour."""
import json
import os
import unittest
import xml.etree.ElementTree as ElementTree

from test_glyphonics import LIBRARY, ROOT, SVG, drawing_problems


class UnpledgedExtension(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(LIBRARY, "symbols.v0.2.json"), encoding="utf-8") as handle:
            cls.original = json.load(handle)
        with open(os.path.join(LIBRARY, "symbols.v0.3.json"), encoding="utf-8") as handle:
            cls.extended = json.load(handle)
        cls.symbol = cls.extended["symbols"][-1]

    def test_original_version_is_preserved(self):
        self.assertEqual(self.extended["version"], "0.3")
        self.assertEqual(len(self.extended["symbols"]), 56)
        self.assertEqual(self.extended["symbols"][:-1], self.original["symbols"])
        self.assertEqual(self.extended["functions"], self.original["functions"])
        self.assertEqual(self.extended["rules"], self.original["rules"])
        self.assertEqual(len({s["id"] for s in self.extended["symbols"]}), 56)
        self.assertEqual(len({s["svg"] for s in self.extended["symbols"]}), 56)

    def test_unpledged_is_not_authorisation(self):
        self.assertEqual(self.symbol["id"], "glyphonics.relational.unpledged")
        self.assertEqual(self.symbol["function"], "expression")
        self.assertIsNone(self.symbol["character"])
        self.assertNotIn("minimum_response", self.symbol)
        self.assertTrue({"consent", "agreement", "deadline", "obligation_to_explain",
                         "obligation_to_decide", "future_commitment", "boundary_release"}
                        <= set(self.symbol["prohibited_inferences"]))

    def test_drawing_and_documentation_agree(self):
        with open(os.path.join(LIBRARY, self.symbol["svg"]), encoding="utf-8") as handle:
            drawing = handle.read()
        self.assertEqual(drawing_problems(drawing), [])
        self.assertEqual(ElementTree.fromstring(drawing).findtext(SVG + "title"), self.symbol["name"])
        with open(os.path.join(ROOT, "docs", "glyphonics-v0.3.md"), encoding="utf-8") as handle:
            page = handle.read()
        self.assertIn(self.symbol["id"], page)
        self.assertIn(self.symbol["default_wording"], page)

    def test_receiving_protocol_remains_pinned_to_v01(self):
        with open(os.path.join(LIBRARY, "receiving.v0.1.json"), encoding="utf-8") as handle:
            protocol = json.load(handle)
        self.assertEqual(protocol["symbols"], "symbols.v0.1.json")
