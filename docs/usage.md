# Gab API endpoint reference and client usage

This reference lists all 33 public Gab API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/gab`, `crawlora-gab`, and `crawlora-gab` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Gab locally; Crawlora is independent from and not endorsed by Gab or its owners.

The package tracks the public API contract revision `sha256:877e9bc064cec16521c1ce310780a956bbb8907c5c59ef87523fcf47da7f02bc` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `gab`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `account` | `account` | `gab.account` | `GET /gab/account` | `id` (query, required) | Get a Gab account by id |
| `accountFeed` | `account_feed` | `gab.account_feed` | `GET /gab/account/feed` | `id` (query, required), `sort_by` (query, optional; values: `newest`, `no-reposts`, `top_today`, `top_weekly`, `top_monthly`, `top_yearly`, `top_all_time`), `only_comments` (query, optional), `only_media` (query, optional), `max_id` (query, optional), `page` (query, optional) | Get a Gab profile feed with sorting |
| `accountLookup` | `account_lookup` | `gab.account_lookup` | `GET /gab/account/lookup` | `username` (query, required) | Look up a Gab account by username |
| `accountStatuses` | `account_statuses` | `gab.account_statuses` | `GET /gab/account/statuses` | `id` (query, required), `max_id` (query, optional), `pinned` (query, optional), `only_media` (query, optional), `exclude_replies` (query, optional) | List a Gab account's posts |
| `business` | `business` | `gab.business` | `GET /gab/business` | `id` (query, required) | Get one Gab business listing |
| `businessBrowse` | `business_browse` | `gab.business_browse` | `GET /gab/business/browse` | — | Browse the Gab business directory |
| `businessCategories` | `business_categories` | `gab.business_categories` | `GET /gab/business/categories` | — | List Gab business directory categories |
| `businessSearch` | `business_search` | `gab.business_search` | `GET /gab/business/search` | `query` (query, optional), `category_id` (query, optional), `category_slug` (query, optional), `page` (query, optional) | Search the Gab business directory |
| `customEmojis` | `custom_emojis` | `gab.custom_emojis` | `GET /gab/custom-emojis` | — | List Gab's custom emojis |
| `explore` | `explore` | `gab.explore` | `GET /gab/explore` | `sort_by` (query, optional; values: `hot`, `rising`, `top_today`, `top_weekly`, `top_monthly`, `top_yearly`, `top_all_time`), `page` (query, optional) | Get Gab's explore feed |
| `group` | `group` | `gab.group` | `GET /gab/group` | `id` (query, required) | Get a Gab group |
| `groupCategories` | `group_categories` | `gab.group_categories` | `GET /gab/group/categories` | — | List Gab group categories |
| `groupPins` | `group_pins` | `gab.group_pins` | `GET /gab/group/pins` | `id` (query, required) | Get a Gab group's pinned posts |
| `groupsFeatured` | `groups_featured` | `gab.groups_featured` | `GET /gab/groups/featured` | — | List Gab's featured groups |
| `groupTimeline` | `group_timeline` | `gab.group_timeline` | `GET /gab/group/timeline` | `id` (query, required), `sort_by` (query, optional; values: `hot`, `newest`, `recent`, `rising`, `top_today`, `top_weekly`, `top_monthly`, `top_yearly`, `top_all_time`), `page` (query, optional) | Get a Gab group's feed |
| `linksTimeline` | `links_timeline` | `gab.links_timeline` | `GET /gab/timeline/links` | `sort_by` (query, optional; values: `hot`, `newest`, `recent`, `top_today`, `top_weekly`, `top_monthly`, `top_yearly`, `top_all_time`), `page` (query, optional) | Get the Gab news links feed |
| `marketplaceAttributes` | `marketplace_attributes` | `gab.marketplace_attributes` | `GET /gab/marketplace/attributes` | — | List Gab marketplace listing attributes |
| `marketplaceBrowse` | `marketplace_browse` | `gab.marketplace_browse` | `GET /gab/marketplace/browse` | — | Browse the Gab marketplace |
| `marketplaceCategories` | `marketplace_categories` | `gab.marketplace_categories` | `GET /gab/marketplace/categories` | — | List Gab marketplace categories |
| `marketplaceListing` | `marketplace_listing` | `gab.marketplace_listing` | `GET /gab/marketplace/listing` | `id` (query, required) | Get one Gab marketplace listing |
| `marketplaceSearch` | `marketplace_search` | `gab.marketplace_search` | `GET /gab/marketplace/search` | `query` (query, optional), `category_id` (query, optional), `category_slug` (query, optional), `price_min` (query, optional), `price_max` (query, optional), `sort_by` (query, optional; values: `newest`, `oldest`, `price-asc`, `price-desc`), `business_id` (query, optional), `account_id` (query, optional), `page` (query, optional) | Search Gab marketplace listings |
| `pollsTimeline` | `polls_timeline` | `gab.polls_timeline` | `GET /gab/timeline/polls` | `sort_by` (query, optional; values: `hot`, `newest`, `recent`, `rising`, `most_votes`, `top_today`, `top_weekly`, `top_monthly`, `top_yearly`, `top_all_time`), `page` (query, optional) | Get the Gab polls feed |
| `popular` | `popular` | `gab.popular` | `GET /gab/popular` | — | List Gab's popular posts |
| `proTimeline` | `pro_timeline` | `gab.pro_timeline` | `GET /gab/timeline/pro` | `sort_by` (query, optional; values: `hot`, `newest`, `recent`, `top_today`, `top_weekly`, `top_monthly`, `top_yearly`, `top_all_time`), `media_type` (query, optional; values: `photos`), `page` (query, optional) | Get the Gab PRO feed |
| `search` | `search` | `gab.search` | `GET /gab/search` | `q` (query, required), `type` (query, optional; values: `top`, `account`, `group`, `status`, `link`, `feed`, `hashtag`, `business`), `only_verified` (query, optional), `page` (query, optional) | Search Gab |
| `status` | `status` | `gab.status` | `GET /gab/status` | `id` (query, required) | Get one Gab post |
| `statusComments` | `status_comments` | `gab.status_comments` | `GET /gab/status/comments` | `id` (query, required), `sort_by` (query, optional; values: `oldest`, `newest`, `most-liked`), `max_id` (query, optional), `min_id` (query, optional) | List the comments on a Gab post |
| `statusContext` | `status_context` | `gab.status_context` | `GET /gab/status/context` | `id` (query, required) | Get the thread around a Gab post |
| `statusRebloggedBy` | `status_reblogged_by` | `gab.status_reblogged_by` | `GET /gab/status/reblogged-by` | `id` (query, required), `max_id` (query, optional) | List the accounts that reposted a Gab post |
| `statusStats` | `status_stats` | `gab.status_stats` | `GET /gab/status/stats` | `id` (query, required) | Get a Gab post's engagement counts |
| `statusThread` | `status_thread` | `gab.status_thread` | `GET /gab/status/thread` | `id` (query, required), `page` (query, optional), `sort_by` (query, optional; values: `oldest`, `newest`, `most-liked`) | Get a page of a Gab post's reply thread |
| `suggestedAccounts` | `suggested_accounts` | `gab.suggested_accounts` | `GET /gab/suggestions/verified` | — | List Gab's suggested verified accounts |
| `videoTimeline` | `video_timeline` | `gab.video_timeline` | `GET /gab/timeline/video` | `sort_by` (query, optional; values: `newest`, `top_today`, `top_weekly`, `top_monthly`, `top_yearly`, `top_all_time`), `media_type` (query, optional; values: `clips`), `max_id` (query, optional) | Get the Gab video feed |

## Client forms

- JavaScript: import `GabClient` (also exported as `Client`) from `@crawlora-org/gab`; use `new GabClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `GabClient` (also exported as `Client`) from `crawlora_gab`; use `with GabClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncGabClient`, used with `async with` and `await`.
- Rust: add `crawlora-gab` with Cargo; import `Client` and the generated operation parameter struct, then call `client.gab.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-gab/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
