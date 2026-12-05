import os
import unittest
from unittest.mock import patch

from modules.crop_doctor import analyze_crop_leaf


class CropDoctorSafetyTests(unittest.TestCase):
    def test_missing_context_prompts_before_assessment(self):
        result = analyze_crop_leaf(None, crop_name="Wheat")

        self.assertEqual(result["source"], "Context check")
        self.assertIn("growth stage", result["diagnosis"])
        self.assertIn("district and state", result["diagnosis"])

    def test_no_api_key_does_not_invent_diagnosis(self):
        with patch.dict(os.environ, {}, clear=True):
            result = analyze_crop_leaf(
                None,
                crop_name="Wheat",
                growth_stage="flowering",
                region="Nashik, Maharashtra",
                lang_code="mr",
            )

        self.assertEqual(result["source"], "Gemini API not configured")
        self.assertIn("अंदाजाने निदान", result["diagnosis"])
        self.assertNotIn("Propiconazole", result["diagnosis"])


if __name__ == "__main__":
    unittest.main()
