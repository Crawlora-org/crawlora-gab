# Crawlora Gab API client for Ruby (`crawlora-gab`)

This Ruby gem calls Crawlora's hosted Gab API at `https://api.crawlora.net/api/v1`. It exposes 33 endpoints covering public profiles, posts, groups, timelines, business listings, and marketplace listings; it does not call or scrape Gab directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-pricing)

## Install

```ruby
gem "crawlora-gab"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/gab"

client = Crawlora::Gab::Client.new
result = client.request("gab-explore", JSON.parse("{\"page\": 1}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 33 API operations.

```ruby
client = Crawlora::Gab::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Gab API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-gab/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-gab) for account setup, the API operation reference, and release history.
