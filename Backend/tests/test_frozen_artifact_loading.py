"""Regression tests for safe loading of the frozen model artifacts.

These tests never deserialize, retrain, or overwrite model.pkl or
shap_explainer.pkl. They verify that missing artifacts fail closed.
"""
import unittest
from unittest.mock import patch

from ml import pipeline


class TestFrozenArtifactLoading(unittest.TestCase):
    def setUp(self):
        self.original_model = pipeline._model
        self.original_explainer = pipeline._explainer
        pipeline._model = None
        pipeline._explainer = None

    def tearDown(self):
        pipeline._model = self.original_model
        pipeline._explainer = self.original_explainer

    @patch("ml.pipeline.open")
    @patch("ml.pipeline.os.path.isfile", return_value=False)
    def test_missing_model_and_explainer_fail_before_open(self, is_file, mocked_open):
        with self.assertRaisesRegex(FileNotFoundError, "model.pkl, shap_explainer.pkl"):
            pipeline._load_models()
        mocked_open.assert_not_called()

    @patch("ml.pipeline.open")
    @patch("ml.pipeline.os.path.isfile")
    def test_missing_explainer_fails_before_model_is_deserialized(self, is_file, mocked_open):
        # The model exists but the matching SHAP artifact is missing.
        is_file.side_effect = [True, False]
        with self.assertRaisesRegex(FileNotFoundError, "shap_explainer.pkl"):
            pipeline._load_models()
        mocked_open.assert_not_called()
        self.assertIsNone(pipeline._model)
        self.assertIsNone(pipeline._explainer)

    @patch("ml.pipeline.pickle.load")
    @patch("ml.pipeline.open")
    @patch("ml.pipeline.os.path.isfile", return_value=True)
    def test_failed_explainer_load_does_not_leave_partial_model_state(
        self, is_file, mocked_open, mocked_pickle_load
    ):
        mocked_pickle_load.side_effect = [object(), RuntimeError("corrupt explainer")]
        with self.assertRaisesRegex(RuntimeError, "corrupt explainer"):
            pipeline._load_models()
        self.assertIsNone(pipeline._model)
        self.assertIsNone(pipeline._explainer)
        self.assertEqual(mocked_open.call_count, 2)

    @patch("ml.pipeline.open")
    @patch("ml.pipeline.os.path.isfile", return_value=False)
    def test_missing_artifact_error_never_suggests_retraining(self, is_file, mocked_open):
        with self.assertRaises(FileNotFoundError) as caught:
            pipeline._load_models()
        message = str(caught.exception).lower()
        self.assertIn("restore", message)
        self.assertIn("do not retrain", message)
        mocked_open.assert_not_called()


if __name__ == "__main__":
    unittest.main()
