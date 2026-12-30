import unittest

from soup import as_property, as_relation, readings


class SoupTests(unittest.TestCase):
    def test_all_singleton_properties_and_relations_round_trip(self):
        for p in (set(), {"soup"}):
            self.assertEqual(as_property(as_relation(p)), p)
        for r in (set(), {("soup", "soup")}):
            self.assertEqual(as_relation(as_property(r)), r)

    def test_two_elements_allow_a_distinction(self):
        # A link between different elements is lost by the diagonal translation.
        r = {(0, 1)}
        self.assertNotEqual(as_relation(as_property(r)), r)

    def test_what_excludes_neither(self):
        self.assertEqual(len(list(readings())), 4)
        self.assertEqual(set(readings()) - set(readings(exhaustive=True)),
                         {(False, False)})

    def test_same_fact_needs_no_second_occurrence(self):
        self.assertEqual(list(readings(same_fact=True, exhaustive=True)),
                         [(True, True)])

    def test_change_requirement(self):
        self.assertEqual(list(readings(requires_change=True)),
                         [(False, False), (True, False)])
        self.assertEqual(list(readings(same_fact=True, exhaustive=True,
                                       requires_change=True)), [])
