import tempfile
import unittest
from pathlib import Path

import pandas as pd

from train import ensure_model_exists, load_data


class HeartDiseaseDataTests(unittest.TestCase):
    def make_frame(self, targets=(0, 1, 0, 1)):
        rows = []
        for i, target in enumerate(targets):
            rows.append({
                "Age": 40 + i, "RestingBP": 120, "Cholesterol": 200,
                "FastingBS": 0, "MaxHR": 150, "Oldpeak": 0.5,
                "Sex": "M", "ChestPainType": "ATA", "RestingECG": "Normal",
                "ExerciseAngina": "N", "ST_Slope": "Up", "HeartDisease": target,
            })
        return pd.DataFrame(rows)

    def test_rejects_dataset_with_only_one_target_class(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "heart.csv"
            self.make_frame((0, 0, 0, 0)).to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "both classes"):
                load_data(path)

    def test_rejects_class_with_only_one_row(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "heart.csv"
            self.make_frame((0, 0, 0, 1)).to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "at least two rows"):
                load_data(path)

    def test_zero_measurements_become_missing(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "heart.csv"
            frame = self.make_frame()
            frame.loc[0, "RestingBP"] = 0
            frame.loc[1, "Cholesterol"] = 0
            frame.to_csv(path, index=False)
            result = load_data(path)
            self.assertTrue(pd.isna(result.loc[0, "RestingBP"]))
            self.assertTrue(pd.isna(result.loc[1, "Cholesterol"]))

    def test_rejects_unexpected_target_labels(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "heart.csv"
            self.make_frame((0, 1, 0, 1)).assign(HeartDisease=[0, 1, 2, 1]).to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "invalid labels"):
                load_data(path)

    def test_infinite_measurements_are_treated_as_missing(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "heart.csv"
            frame = self.make_frame()
            frame["RestingBP"] = frame["RestingBP"].astype(float)
            frame.loc[0, "RestingBP"] = float("inf")
            frame.to_csv(path, index=False)
            result = load_data(path)
            self.assertTrue(pd.isna(result.loc[0, "RestingBP"]))

    def test_existing_model_is_not_retrained(self):
        with tempfile.TemporaryDirectory() as temp:
            model_path = Path(temp) / "existing.joblib"
            model_path.write_bytes(b"existing-model")
            result = ensure_model_exists(model_path)
            self.assertEqual(result, model_path)
            self.assertEqual(model_path.read_bytes(), b"existing-model")

    def test_missing_model_triggers_training(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as temp:
            model_path = Path(temp) / "generated.joblib"

            def fake_train(model_path):
                Path(model_path).write_bytes(b"trained-model")

            with patch("train.train", side_effect=fake_train) as mocked_train:
                result = ensure_model_exists(model_path)

            mocked_train.assert_called_once_with(model_path=model_path)
            self.assertTrue(result.is_file())
            self.assertEqual(result.read_bytes(), b"trained-model")


if __name__ == "__main__":
    unittest.main()
