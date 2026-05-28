import unittest


from app import evaluate_safety, get_status_theme, render_result


class SafetyRuleTest(unittest.TestCase):
    def test_red_for_chlorine_and_acidic_products(self):
        result = evaluate_safety(
            selected_products=["유한락스", "강력 변기세제"],
            housing="아파트",
            family="혼자 거주",
            has_pet="없음",
            cleaning_type="화장실 청소",
            label_discomfort="괜찮음",
        )

        self.assertEqual(result["level"], "RED")

    def test_yellow_for_insecticide_with_pet(self):
        result = evaluate_safety(
            selected_products=["살충제"],
            housing="아파트",
            family="혼자 거주",
            has_pet="있음",
            cleaning_type="방역",
            label_discomfort="괜찮음",
        )

        self.assertEqual(result["level"], "YELLOW")
        self.assertIn("반려동물", " ".join(result["custom_guides"]))

    def test_green_for_glass_cleaner_only(self):
        result = evaluate_safety(
            selected_products=["유리 세정제"],
            housing="아파트",
            family="혼자 거주",
            has_pet="없음",
            cleaning_type="주방 청소",
            label_discomfort="괜찮음",
        )

        self.assertEqual(result["level"], "GREEN")

    def test_status_theme_for_streamlit_cards(self):
        theme = get_status_theme("RED")

        self.assertEqual(theme["class_name"], "red")
        self.assertEqual(theme["accent"], "#dc2626")

    def test_result_markup_uses_mobile_safety_app_layout(self):
        result = evaluate_safety(
            selected_products=["유한락스", "강력 변기세제"],
            housing="아파트",
            family="혼자 거주",
            has_pet="없음",
            cleaning_type="화장실 청소",
            label_discomfort="괜찮음",
        )

        markup = render_result(result)

        self.assertIn("phone-screen", markup)
        self.assertIn("consumer-safety-header", markup)
        self.assertIn("result-visual-panel", markup)
        self.assertIn("bottom-nav", markup)


if __name__ == "__main__":
    unittest.main()
