import random
import unittest
from xml.etree import ElementTree as ET

from robot_sim import simulate, trajectory_svg


class SimulationTests(unittest.TestCase):
    def run_sim(self, obstacle):
        return list(simulate(obstacle, random.Random(7)))

    def test_course_baseline(self):
        states = self.run_sim(None)
        self.assertEqual(states[0].position, 0)
        self.assertEqual(states[0].battery, 100)
        self.assertEqual(states[-1].status, "low_battery")
        self.assertEqual(states[-1].battery, 15)
        self.assertEqual(sum(s.status == "moving" for s in states), 17)
        self.assertEqual(states[-2].position, states[-1].position)

    def test_obstacle_stop_produces_no_extra_motion(self):
        states = self.run_sim(8)
        self.assertEqual(states[-1].status, "obstacle")
        self.assertLess(states[-1].position, 8)
        self.assertEqual(states[-1].position, states[-2].position)
        self.assertEqual(states[-1].battery, states[-2].battery)
        self.assertLessEqual(8 - states[-1].position, 2)

    def test_inside_detection_range_stops_immediately(self):
        for obstacle in [0, 1, 2]:
            states = self.run_sim(obstacle)
            self.assertEqual([s.status for s in states], ["start", "obstacle"])

    def test_far_obstacle_does_not_override_low_battery(self):
        self.assertEqual(self.run_sim(100)[-1].status, "low_battery")

    def test_step_noise_and_battery(self):
        states = self.run_sim(8)
        for before, after in zip(states, states[1:]):
            if after.status == "moving":
                self.assertTrue(1.4 <= after.position - before.position <= 1.6)
                self.assertEqual(before.battery - after.battery, 5)

    def test_svg_for_baseline_and_obstacle(self):
        for obstacle in (None, 0, 8):
            root = ET.fromstring(trajectory_svg(self.run_sim(obstacle), obstacle))
            ids = {e.get("id") for e in root.iter()}
            self.assertIn("trajectory", ids)
            self.assertIn("stop", ids)
            self.assertEqual("obstacle" in ids, obstacle is not None)


if __name__ == "__main__":
    unittest.main()
