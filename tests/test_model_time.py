import unittest

from model.currTimeStep import ModelTime


class TestSimulationDates(unittest.TestCase):
    def test_reversed_interval(self):
        model_time = ModelTime()
        model_time.getStartEndTimeStepsForSpinUp("2024-02-29", 1, 2)
        previous = vars(model_time).copy()
        with self.assertRaises(ValueError):
            model_time.getStartEndTimeSteps("2024-03-01", "2024-02-29")
        self.assertEqual(vars(model_time), previous)

    def test_inclusive_intervals(self):
        model_time = ModelTime()
        for start, end, days in [
            ("2024-02-29", "2024-02-29", 1),
            ("2024-02-28", "2024-03-01", 3),
            ("2023-12-31", "2024-01-01", 2),
        ]:
            model_time.getStartEndTimeSteps(start, end)
            self.assertEqual(model_time.nrOfTimeSteps, days)
            model_time.update(days)
            self.assertTrue(model_time.isLastTimeStep())
