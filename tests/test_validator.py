"""Pytest-discoverable unittest cases (also runnable without pytest)."""
import unittest

from app.constants.company_types import COMPANY_TYPES
from app.constants.states import STATES
from app.services.validator import validate_batch, validate_identifier, normalize

GOOD_CIN = "L17110MH1973PLC019786"
GOOD_LLP = "AAA-1234"


class ValidatorTests(unittest.TestCase):
    def check(self, value):
        return validate_identifier(value, current_year=2026)

    def assert_error(self, value, expected):
        row = self.check(value)
        self.assertFalse(row.format_valid)
        self.assertIn(expected, [error.code for error in row.errors])
        return row

    def test_listed_company(self):
        row = self.check(GOOD_CIN)
        self.assertTrue(row.format_valid)
        self.assertEqual(row.entity_type, "COMPANY")
        self.assertEqual((row.listing_status, row.state_name, row.incorporation_year,
                          row.industry_code, row.company_type_code, row.registration_number),
                         ("Listed", "Maharashtra", 1973, "17110", "PLC", "019786"))
        self.assertEqual(row.verification_status, "not_verified")

    def test_unlisted_company(self):
        self.assertEqual(self.check("U12345KA2020PLC000123").listing_status, "Unlisted")

    def test_private_company(self):
        self.assertEqual(self.check("U12345KA2020PTC000123").company_type_description, "Private limited company")

    def test_opc(self):
        self.assertTrue(self.check("U12345OR2020OPC000123").format_valid)

    def test_government(self):
        self.assertTrue(self.check("U12345DL2010GOI000123").format_valid)

    def test_nonprofit(self):
        self.assertTrue(self.check("U12345KA2019NPL000123").format_valid)

    def test_llpin(self):
        row = self.check(GOOD_LLP)
        self.assertTrue(row.format_valid)
        self.assertEqual(row.entity_type, "LLP")
        self.assertEqual((row.llpin_prefix, row.llpin_suffix), ("AAA", "1234"))
        for field in ["listing_status", "industry_code", "state_code", "state_name",
                      "incorporation_year", "company_type_code", "company_type_description", "registration_number"]:
            self.assertIsNone(getattr(row, field))

    def test_lowercase(self):
        self.assertEqual(self.check(GOOD_LLP.lower()).normalized_identifier, GOOD_LLP)
        self.assertTrue(self.check(GOOD_CIN.lower()).format_valid)

    def test_whitespace(self):
        val = f"  {GOOD_CIN.lower()}\t "
        row = self.check(val)
        self.assertEqual(row.original_input, val)
        self.assertEqual(row.normalized_identifier, GOOD_CIN)
        self.assertTrue(row.format_valid)

    def test_cin_length(self):
        row = self.assert_error(GOOD_CIN[:-1], "CIN_LENGTH")
        self.assertIsNone(row.registration_number)
        self.assert_error(GOOD_CIN + "!", "CIN_LENGTH")

    def test_listing(self):
        self.assert_error("X" + GOOD_CIN[1:], "LISTING_STATUS")

    def test_industry(self):
        self.assert_error("L17A10" + GOOD_CIN[6:], "INDUSTRY_CODE")

    def test_state_unknown(self):
        row = self.assert_error(GOOD_CIN[:6] + "XX" + GOOD_CIN[8:], "STATE_UNKNOWN")
        self.assertEqual(row.state_code, "XX")
        self.assertIsNone(row.state_name)

    def test_state_format(self):
        self.assert_error(GOOD_CIN[:6] + "M1" + GOOD_CIN[8:], "STATE_FORMAT")

    def test_year_format(self):
        self.assert_error(GOOD_CIN[:8] + "19X3" + GOOD_CIN[12:], "YEAR_FORMAT")

    def test_future_year(self):
        self.assert_error(GOOD_CIN[:8] + "2027" + GOOD_CIN[12:], "YEAR_RANGE")

    def test_zero_year(self):
        self.assert_error(GOOD_CIN[:8] + "0000" + GOOD_CIN[12:], "YEAR_RANGE")

    def test_current_year(self):
        self.assertTrue(self.check(GOOD_CIN[:8] + "2026" + GOOD_CIN[12:]).format_valid)

    def test_classification_unknown(self):
        self.assert_error(GOOD_CIN[:12] + "ZZZ" + GOOD_CIN[15:], "CLASSIFICATION_UNKNOWN")

    def test_classification_format(self):
        self.assert_error(GOOD_CIN[:12] + "P1C" + GOOD_CIN[15:], "CLASSIFICATION_FORMAT")

    def test_registration_format(self):
        self.assert_error(GOOD_CIN[:-1] + "X", "REGISTRATION_FORMAT")

    def test_llpin_prefix(self):
        self.assert_error("1AA-1234", "LLPIN_PREFIX")

    def test_missing_hyphen(self):
        row = self.assert_error("AAA1234", "LLPIN_HYPHEN")
        self.assertEqual(row.normalized_identifier, "AAA1234")
        self.assertNotIn("LLPIN_SUFFIX", [e.code for e in row.errors])

    def test_wrong_hyphen(self):
        self.assert_error("AAA_1234", "LLPIN_HYPHEN")
        self.assert_error("AAA–1234", "LLPIN_HYPHEN")

    def test_llpin_suffix(self):
        self.assert_error("AAA-12X4", "LLPIN_SUFFIX")

    def test_llpin_length(self):
        self.assert_error("AAA-123", "LLPIN_LENGTH")

    def test_multiple_errors(self):
        row = self.check("U12345XX2099ZZZ12345X")
        self.assertEqual({e.code for e in row.errors},
                         {"STATE_UNKNOWN", "YEAR_RANGE", "CLASSIFICATION_UNKNOWN", "REGISTRATION_FORMAT"})

    def test_unknown(self):
        self.assertEqual(self.assert_error("<script>alert(1)</script>", "UNKNOWN_IDENTIFIER").entity_type, "UNKNOWN")

    def test_duplicate(self):
        response = validate_batch([GOOD_LLP, " aaa-1234 "], current_year=2026)
        first, second = response.results
        self.assertIsNone(first.duplicate_of)
        self.assertEqual(second.duplicate_of, 1)
        self.assertTrue(second.format_valid)
        self.assertEqual(second.warnings[0].code, "DUPLICATE_IDENTIFIER")

    def test_mixed_batch(self):
        response = validate_batch([GOOD_CIN, "AAA1234", "?", GOOD_LLP], current_year=2026)
        self.assertEqual(response.summary.model_dump(),
                         {"total": 4, "valid": 2, "invalid": 2, "companies": 1, "llps": 2, "unknown": 1})
        self.assertEqual([r.original_input for r in response.results], [GOOD_CIN, "AAA1234", "?", GOOD_LLP])

    def test_blank_lines(self):
        response = validate_batch(["", GOOD_CIN, "   ", GOOD_LLP])
        self.assertEqual([r.index for r in response.results], [2, 4])

    def test_non_ascii(self):
        self.assert_error("AAA-１２３４", "LLPIN_SUFFIX")
        self.assert_error("ÄAA-1234", "LLPIN_PREFIX")
        self.assert_error(GOOD_CIN[:1] + "１２３４５" + GOOD_CIN[6:], "INDUSTRY_CODE")
        self.assertEqual(normalize("ß"), "ß")

    def test_unmapped_numeric_industry_not_invalid(self):
        self.assertTrue(self.check("U99999KA2020PTC000123").format_valid)

    def test_all_supported_classifications(self):
        for code in COMPANY_TYPES:
            with self.subTest(code=code):
                self.assertTrue(self.check(f"U12345KA2020{code}000123").format_valid)
        self.assertIn("CLASSIFICATION_CONTEXT", [w.code for w in self.check("U12345KA2020FLC000123").warnings])

    def test_all_supported_states(self):
        for code in STATES:
            with self.subTest(code=code):
                self.assertTrue(self.check(f"U12345{code}2020PTC000123").format_valid)

    def test_odisha_aliases(self):
        for code in ("OD", "OR"):
            with self.subTest(code=code):
                row = self.check(f"U12345{code}2020PTC000123")
                self.assertTrue(row.format_valid)
                self.assertEqual((row.state_code, row.state_name), (code, "Odisha"))

    def test_preserve_leading_zeros(self):
        row = self.check("U00001KA2020PTC000001")
        self.assertEqual((row.industry_code, row.registration_number), ("00001", "000001"))
        self.assertEqual(self.check("AAA-0001").llpin_suffix, "0001")

    def test_internal_spaces_not_removed(self):
        self.assertFalse(self.check("AAA -1234").format_valid)
