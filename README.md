# Gab clients for Crawlora

Official Crawlora client packages for the hosted Gab API. Access 33 API endpoints covering public profiles, posts, groups, timelines, business listings, and marketplace listings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Gab locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Gab or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/gab`](javascript/README.md)
- Python: [`crawlora-gab`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-gab`](go.mod)
- Ruby: [`crawlora-gab`](ruby/README.md)
- Java: [`net.crawlora:crawlora-gab:0.1.0`](java/README.md)
- PHP: [`crawlora/gab`](php/README.md)
- Rust: [`crawlora-gab`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 33 selected public Gab API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
