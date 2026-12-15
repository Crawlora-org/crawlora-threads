import os

from crawlora_threads import ThreadsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ThreadsClient(api_key=api_key) as client:
    search = client.search(q='python')
    print('search', search)
    profile = client.profile(username='nasa')
    print('profile', profile)
