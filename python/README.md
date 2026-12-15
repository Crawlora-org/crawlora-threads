# crawlora-threads — Threads API client for Python

Python client for Crawlora's hosted Threads API. It exposes 10 API endpoints covering public post details, replies, profiles and activity, and post and topic search. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-python-homepage); the package does not run a browser or scrape
Threads locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Threads or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-python-pricing)

## Install

```sh
python -m pip install crawlora-threads
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_threads import ThreadsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ThreadsClient(api_key=api_key) as client:
    result_1 = client.search(q='python')
    print(result_1)
    result_2 = client.profile(username='nasa')
    print(result_2)
```

The package also exports `Client` as an alias for `ThreadsClient`. Operation
methods are available directly in snake_case and through the `threads`
group. The async package client is `AsyncThreadsClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-threads/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_threads import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='python')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-threads/blob/main/examples/python.py) for a complete usage example.

## Supported Threads API endpoints

This package exposes every route below through direct snake_case methods and the `threads` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/threads/post/{username}/{code}` | `threads-post` | Retrieve a public Threads post |
| `GET` | `/threads/post/{username}/{code}/replies` | `threads-post-replies` | Retrieve public replies to a Threads post |
| `GET` | `/threads/profile/{username}` | `threads-profile` | Retrieve a public Threads profile |
| `GET` | `/threads/profile/{username}/media` | `threads-profile-media` | Retrieve public media posts from a Threads profile |
| `GET` | `/threads/profile/{username}/posts` | `threads-profile-posts` | Retrieve public posts from a Threads profile |
| `GET` | `/threads/profile/{username}/replies` | `threads-profile-replies` | Retrieve public items from a Threads profile's Replies tab |
| `GET` | `/threads/profile/{username}/reposts` | `threads-profile-reposts` | Retrieve public posts reposted by a Threads profile |
| `GET` | `/threads/profile/{username}/topics` | `threads-profile-topics` | Discover public topic tags on a Threads profile |
| `GET` | `/threads/search` | `threads-search` | Search public Threads posts |
| `GET` | `/threads/search/topics` | `threads-topic-search` | Search posts for a public Threads topic tag |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
