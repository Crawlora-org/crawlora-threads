# Threads API endpoint reference and client usage

This reference lists all 10 public Threads API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/threads`, `crawlora-threads`, and `crawlora-threads` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Threads locally; Crawlora is independent from and not endorsed by Threads or its owners.

The package tracks the public API contract revision `sha256:5a0b3e63712f5a2d9b15f80f081dcd2372e104a5f22f4f2a4b6b938dc86ec713` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `threads`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `post` | `post` | `threads.post` | `GET /threads/post/{username}/{code}` | `username` (path, required), `code` (path, required) | Retrieve a public Threads post |
| `postReplies` | `post_replies` | `threads.post_replies` | `GET /threads/post/{username}/{code}/replies` | `username` (path, required), `code` (path, required) | Retrieve public replies to a Threads post |
| `profile` | `profile` | `threads.profile` | `GET /threads/profile/{username}` | `username` (path, required) | Retrieve a public Threads profile |
| `profileMedia` | `profile_media` | `threads.profile_media` | `GET /threads/profile/{username}/media` | `username` (path, required) | Retrieve public media posts from a Threads profile |
| `profilePosts` | `profile_posts` | `threads.profile_posts` | `GET /threads/profile/{username}/posts` | `username` (path, required), `cursor` (query, optional) | Retrieve public posts from a Threads profile |
| `profileReplies` | `profile_replies` | `threads.profile_replies` | `GET /threads/profile/{username}/replies` | `username` (path, required) | Retrieve public items from a Threads profile's Replies tab |
| `profileReposts` | `profile_reposts` | `threads.profile_reposts` | `GET /threads/profile/{username}/reposts` | `username` (path, required) | Retrieve public posts reposted by a Threads profile |
| `profileTopics` | `profile_topics` | `threads.profile_topics` | `GET /threads/profile/{username}/topics` | `username` (path, required) | Discover public topic tags on a Threads profile |
| `search` | `search` | `threads.search` | `GET /threads/search` | `q` (query, required), `sort` (query, optional; values: `top`, `recent`) | Search public Threads posts |
| `topicSearch` | `topic_search` | `threads.topic_search` | `GET /threads/search/topics` | `q` (query, required), `tag_id` (query, required) | Search posts for a public Threads topic tag |

## Client forms

- JavaScript: import `ThreadsClient` (also exported as `Client`) from `@crawlora-org/threads`; use `new ThreadsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ThreadsClient` (also exported as `Client`) from `crawlora_threads`; use `with ThreadsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncThreadsClient`, used with `async with` and `await`.
- Rust: add `crawlora-threads` with Cargo; import `Client` and the generated operation parameter struct, then call `client.threads.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-threads/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
