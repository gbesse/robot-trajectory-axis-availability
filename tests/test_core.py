import unittest
from robot_trajectory_axis_availability import run
fixture = {'axes': ['x', 'y'], 'samples': [[0, None], [2, 4]]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'complete_rows': 1, 'axes': [{'axis': 'x', 'available': 2, 'missing': 0}, {'axis': 'y', 'available': 1, 'missing': 1}]})
    
    def test_zero_is_an_observation(self):
        self.assertEqual(run({"axes":["x"],"samples":[[0]]})["complete_rows"],1)
