# Crawlora Threads API client for PHP (`crawlora/threads`)

This PHP package calls Crawlora's hosted Threads API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering public post details, replies, profiles and activity, and post and topic search. It does not call or scrape Threads directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-pricing)

## Install

```sh
composer require crawlora/threads
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Threads\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("threads-search", ['q' => 'python']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported Threads API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-threads). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md).
