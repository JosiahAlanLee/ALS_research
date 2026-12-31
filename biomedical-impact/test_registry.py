import unittest
from unittest.mock import patch

import registry as reg


def page(key, token=None):
    record = {"protocolSection": {"identificationModule": {"nctId": key}}}
    return {"studies": [record], "totalCount": 2, "nextPageToken": token}


class RegistryTests(unittest.TestCase):
    def test_pages(self):
        a = page("NCT00000001", "next")
        b = page("NCT00000002")
        del b['totalCount']
        def run(*items):
            it = iter(items)
            return list(reg.pages({}, lambda _: next(it)))
        self.assertEqual(len(run(a, b)), 2)
        for items in [(dict(b, totalCount=2),), (a, a), (a, dict(b, nextPageToken="next")), (a, dict(b, totalCount=3))]:
            with self.assertRaises(ValueError):
                run(*items)

    def test_release_change(self):
        with patch.object(reg, "get", side_effect=[{"dataTimestamp": t} for t in ("a", "b")]), \
                patch.object(reg, "pages", return_value=[]):
            with self.assertRaisesRegex(ValueError, "changed during"):
                reg.scan()

    def test_results_after_closure(self):
        row = dict(status="COMPLETED", results=False, scope="ALS", title="Trial", first="2025-01-01")
        old = dict(dataTimestamp="2026-01-01", query={}, records={"A": row})
        new = dict(old, records={"A": dict(row, results=True, posted="2026-01-02"),
                                 "B": dict(row, status="RECRUITING")})
        self.assertEqual(list(reg.compare(old, old)), [])
        result, addition = reg.compare(old, new)
        self.assertIn("NEW RESULTS 2026-01-02", result)
        self.assertIn("NEW MATCH", addition)
        self.assertIn("RECRUITING -> COMPLETED", list(reg.compare(
            dict(old, records={"A": dict(row, status="RECRUITING")}), old))[0])

    def test_scope(self):
        self.assertIsNone(reg.ALS.search("ALS-L1023 in people with obesity"))
        self.assertTrue(reg.ALS.search("C9orf72 ALS/FTD"))
        self.assertNotIn("SUSPENDED", reg.ACTIVE)
        self.assertNotIn("NOT_YET_RECRUITING", reg.ACTIVE)


if __name__ == "__main__":
    unittest.main()
