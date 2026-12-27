"""Standard-library unit tests for the synthetic street-inspection example."""

import unittest

from inspection import CAP, CEDAR, ELM, Summary, compare_cedar_to_elm, summarize


class InspectionSensitivityTest(unittest.TestCase):
    def test_cedar_and_elm_exact_summaries(self) -> None:
        self.assertEqual(
            summarize(CEDAR, CAP),
            Summary(observed=2, scheduled=4, observed_mean=3.0, lower=1.5, upper=4.5),
        )
        self.assertEqual(
            summarize(ELM, CAP),
            Summary(observed=4, scheduled=4, observed_mean=2.0, lower=2.0, upper=2.0),
        )

    def test_missed_visits_differ_from_observed_zeros(self) -> None:
        missed = summarize((4, 2, None, None), CAP)
        zeros = summarize((4, 2, 0, 0), CAP)
        elm = summarize(ELM, CAP)

        self.assertEqual(missed.observed, 2)
        self.assertEqual(missed.observed_mean, 3.0)
        self.assertGreater(missed.observed_mean, elm.observed_mean)
        self.assertLess(missed.lower, elm.lower)
        self.assertGreater(missed.upper, elm.upper)

        self.assertEqual(zeros.observed, 4)
        self.assertEqual(zeros.observed_mean, 1.5)
        self.assertEqual((zeros.lower, zeros.upper), (1.5, 1.5))
        self.assertLess(zeros.upper, elm.lower)

    def test_all_missed_visits_have_no_observed_mean_and_full_width_bounds(self) -> None:
        result = summarize((None, None), CAP)
        self.assertEqual(result.observed, 0)
        self.assertEqual(result.scheduled, 2)
        self.assertIsNone(result.observed_mean)
        self.assertEqual((result.lower, result.upper), (0.0, float(CAP)))

    def test_compare_cedar_to_elm_enumerates_all_scenarios(self) -> None:
        counts = compare_cedar_to_elm(CAP)
        self.assertEqual(counts, {"below": 3, "equal": 3, "above": 43})
        self.assertEqual(sum(counts.values()), (CAP + 1) ** 2)

        smaller = compare_cedar_to_elm(cap=4)
        self.assertEqual(sum(smaller.values()), 25)
        self.assertEqual(smaller, {"below": 3, "equal": 3, "above": 19})

    def test_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            summarize((), CAP)
        for bad_cap in (-1, True, 2.5, "6"):
            with self.assertRaises(ValueError):
                summarize(ELM, bad_cap)  # type: ignore[arg-type]
        for bad_visits in (
            (CAP + 1,),
            (-1,),
            (True,),
            (1.5,),
            ("1",),
        ):
            with self.assertRaises(ValueError):
                summarize(bad_visits, CAP)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
