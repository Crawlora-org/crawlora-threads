# Crawlora Threads API client for Java

The official Java client for Crawlora's hosted Threads API. It exposes 10 endpoints covering public post details, replies, profiles and activity, and post and topic search. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-threads</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-console) to get an API key.

```java
import net.crawlora.threads.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "python")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Threads API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-threads/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-threads)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-java-api-docs)
