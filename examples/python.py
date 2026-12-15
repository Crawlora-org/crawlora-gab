import os

from crawlora_gab import GabClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with GabClient(api_key=api_key) as client:
    explore = client.explore(page=1)
    print('explore', explore)
    marketplace_categories = client.marketplace_categories()
    print('marketplace_categories', marketplace_categories)
