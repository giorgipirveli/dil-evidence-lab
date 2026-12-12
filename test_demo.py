"""Checks for both public exercises. Run with python -B test_demo.py."""
import importlib.util
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
def module(name, path):
    spec = importlib.util.spec_from_file_location(name, HERE / path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result
choices = module("choice_score", "dil-evidence/tests/score.py")
forecast = module("forecast_score", "forecast/score.py")
def read(path):
    return (HERE / path).read_bytes()

class Exercise(unittest.TestCase):
    def test_no_key_in_image(self):
        env = HERE / 'dil-evidence/environment'
        self.assertEqual({p.name for p in env.iterdir() if p.is_file()}, {"Dockerfile","tasks.json"})
        self.assertEqual({x["id"] for x in json.loads(read("dil-evidence/environment/tasks.json"))["items"]}, set(choices.KEY))

    def test_grader(self):
        self.assertEqual(choices.score(read("results/choices.json")), 1)
        self.assertEqual(choices.score(json.dumps({k:'A' for k in choices.KEY}).encode()), 4/12)
        a = dict(choices.KEY, Q1='A')
        self.assertEqual(choices.score(json.dumps(a).encode()), 11/12)

    def test_invalid(self):
        data = read("results/choices.json")
        for raw in (b'', b'[]', b'{}', b'{"Q1":"B",'+data[1:], data+b' '*8192,
                    json.dumps(dict(choices.KEY,F1=1)).encode(), b'\xff'):
            self.assertEqual(choices.score(raw),0)

    def test_absolute_errors(self):
        got = forecast.evaluate(json.loads(read("results/forecast.json")))
        self.assertAlmostEqual(got["mean_absolute_percentage_error"], 8.61690328)
        self.assertAlmostEqual(forecast.evaluate(forecast.TRANSFER)["mean_absolute_percentage_error"],7.43544620)
        self.assertEqual(forecast.evaluate(forecast.OBSERVED)["reward"],1)

    def test_invalid_forecasts(self):
        for v in [True, None, float('inf'), float('nan'), -1,'25']:
            with self.assertRaises(ValueError):
                forecast.evaluate(dict(forecast.OBSERVED, S8=v))

if __name__ == '__main__':
    unittest.main()
