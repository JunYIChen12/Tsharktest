import unittest

import framework


class FrameworkTests(unittest.TestCase):
    def test_framework_has_paths(self):
        model = framework.build_framework()
        self.assertEqual(model.name, "Industrial Traffic Insight")
        self.assertEqual(len(model.pathways), 2)

    def test_fast_path_includes_preprocessing(self):
        model = framework.build_framework()
        fast_path = model.pathways[0]
        stage_names = [stage.name for stage in fast_path.stages]
        self.assertIn("Preprocessing & Indexing", stage_names)

    def test_constraints_cover_passive_rules(self):
        model = framework.build_framework()
        self.assertIn("No active connections or commands", model.constraints)
        self.assertIn("No additional communication load", model.constraints)


if __name__ == "__main__":
    unittest.main()
