import io
import unittest
from unittest.mock import AsyncMock


async def latest_price(fetch, symbol):
    data = await fetch(f"https://prices.example/{symbol}")
    return round(data["price"], 2)


class LatestPriceTest(unittest.IsolatedAsyncioTestCase):
    async def test_rounds_the_price(self):
        fetch = AsyncMock(return_value={"price": 12.3456})
        self.assertEqual(await latest_price(fetch, "ABC"), 12.35)
        fetch.assert_awaited_once_with("https://prices.example/ABC")

    async def test_errors_go_through(self):
        fetch = AsyncMock(side_effect=ConnectionError("offline"))
        with self.assertRaises(ConnectionError):
            await latest_price(fetch, "ABC")


suite = unittest.defaultTestLoader.loadTestsFromTestCase(LatestPriceTest)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print("tests run:", result.testsRun, "| all passed:", result.wasSuccessful())
