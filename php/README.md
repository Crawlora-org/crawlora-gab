# Crawlora Gab API client for PHP (`crawlora/gab`)

This PHP package calls Crawlora's hosted Gab API at `https://api.crawlora.net/api/v1`. It exposes 33 endpoints covering public profiles, posts, groups, timelines, business listings, and marketplace listings. It does not call or scrape Gab directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-pricing)

## Install

```sh
composer require crawlora/gab
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Gab\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("gab-explore", ['page' => 1]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 33 API operations.

## Supported Gab API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-gab/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-gab). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-gab/blob/main/docs/usage.md).
