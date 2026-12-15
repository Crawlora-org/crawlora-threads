# @crawlora-org/threads — Threads API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Threads API.
It exposes 10 API endpoints for public post details, replies, profiles and activity, and post and topic search through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-javascript-homepage). It does not run a browser or scrape Threads locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Threads or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-javascript-pricing)

## Install

```sh
npm install @crawlora-org/threads
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ThreadsClient } from "@crawlora-org/threads";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ThreadsClient({ apiKey });
const result1 = await client.search({ q: "python" });
console.log(result1);
const result2 = await client.profile({ username: "nasa" });
console.log(result2);
```

The client also exports `Client` as an alias for `ThreadsClient`. Operation
methods are available directly in camelCase and through the `threads`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-threads/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Threads API endpoints

This package exposes each route below as a direct method and through the `threads` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
