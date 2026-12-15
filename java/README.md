# Crawlora Gab API client for Java

The official Java client for Crawlora's hosted Gab API. It exposes 33 endpoints covering public profiles, posts, groups, timelines, business listings, and marketplace listings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-gab</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-console) to get an API key.

```java
import net.crawlora.gab.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.explore(Map.ofEntries(Map.entry("page", 1)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Gab API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-gab/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/gab/account` | `gab-account` | Get a Gab account by id |
| `GET` | `/gab/account/feed` | `gab-account-feed` | Get a Gab profile feed with sorting |
| `GET` | `/gab/account/lookup` | `gab-account-lookup` | Look up a Gab account by username |
| `GET` | `/gab/account/statuses` | `gab-account-statuses` | List a Gab account's posts |
| `GET` | `/gab/business` | `gab-business` | Get one Gab business listing |
| `GET` | `/gab/business/browse` | `gab-business-browse` | Browse the Gab business directory |
| `GET` | `/gab/business/categories` | `gab-business-categories` | List Gab business directory categories |
| `GET` | `/gab/business/search` | `gab-business-search` | Search the Gab business directory |
| `GET` | `/gab/custom-emojis` | `gab-custom-emojis` | List Gab's custom emojis |
| `GET` | `/gab/explore` | `gab-explore` | Get Gab's explore feed |
| `GET` | `/gab/group` | `gab-group` | Get a Gab group |
| `GET` | `/gab/group/categories` | `gab-group-categories` | List Gab group categories |
| `GET` | `/gab/group/pins` | `gab-group-pins` | Get a Gab group's pinned posts |
| `GET` | `/gab/group/timeline` | `gab-group-timeline` | Get a Gab group's feed |
| `GET` | `/gab/groups/featured` | `gab-groups-featured` | List Gab's featured groups |
| `GET` | `/gab/marketplace/attributes` | `gab-marketplace-attributes` | List Gab marketplace listing attributes |
| `GET` | `/gab/marketplace/browse` | `gab-marketplace-browse` | Browse the Gab marketplace |
| `GET` | `/gab/marketplace/categories` | `gab-marketplace-categories` | List Gab marketplace categories |
| `GET` | `/gab/marketplace/listing` | `gab-marketplace-listing` | Get one Gab marketplace listing |
| `GET` | `/gab/marketplace/search` | `gab-marketplace-search` | Search Gab marketplace listings |
| `GET` | `/gab/popular` | `gab-popular` | List Gab's popular posts |
| `GET` | `/gab/search` | `gab-search` | Search Gab |
| `GET` | `/gab/status` | `gab-status` | Get one Gab post |
| `GET` | `/gab/status/comments` | `gab-status-comments` | List the comments on a Gab post |
| `GET` | `/gab/status/context` | `gab-status-context` | Get the thread around a Gab post |
| `GET` | `/gab/status/reblogged-by` | `gab-status-reblogged-by` | List the accounts that reposted a Gab post |
| `GET` | `/gab/status/stats` | `gab-status-stats` | Get a Gab post's engagement counts |
| `GET` | `/gab/status/thread` | `gab-status-thread` | Get a page of a Gab post's reply thread |
| `GET` | `/gab/suggestions/verified` | `gab-suggested-accounts` | List Gab's suggested verified accounts |
| `GET` | `/gab/timeline/links` | `gab-links-timeline` | Get the Gab news links feed |
| `GET` | `/gab/timeline/polls` | `gab-polls-timeline` | Get the Gab polls feed |
| `GET` | `/gab/timeline/pro` | `gab-pro-timeline` | Get the Gab PRO feed |
| `GET` | `/gab/timeline/video` | `gab-video-timeline` | Get the Gab video feed |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-gab)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-java-api-docs)
