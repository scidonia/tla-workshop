import asyncio
import unittest

from reservation import run


class ReservationTests(unittest.IsolatedAsyncioTestCase):
    async def scenario(self, **kwargs):
        return await asyncio.wait_for(run(**kwargs), timeout=3)

    async def test_sequential_tests_miss_the_bug(self):
        r = await self.scenario(schedule="sequential")
        self.assertTrue(r["safe"])
        self.assertEqual(r["replies"], ["ok", "full"])

    async def test_forced_schedule_exposes_bug(self):
        r = await self.scenario()
        self.assertFalse(r["safe"])
        self.assertEqual(r["remaining"], -1)
        self.assertEqual(r["replies"], ["ok", "ok"])


if __name__ == "__main__":
    unittest.main()
