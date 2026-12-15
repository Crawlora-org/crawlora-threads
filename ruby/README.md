# Crawlora Threads API client for Ruby (`crawlora-threads`)

This Ruby gem calls Crawlora's hosted Threads API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering public post details, replies, profiles and activity, and post and topic search; it does not call or scrape Threads directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-pricing)

## Install

```ruby
gem "crawlora-threads"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/threads"

client = Crawlora::Threads::Client.new
result = client.request("threads-search", JSON.parse("{\"q\": \"python\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Threads::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Threads API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-threads) for account setup, the API operation reference, and release history.
