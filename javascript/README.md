# @crawlora-org/gab — Gab API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Gab API.
It exposes 33 API endpoints for public profiles, posts, groups, timelines, business listings, and marketplace listings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-javascript-homepage). It does not run a browser or scrape Gab locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Gab or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-javascript-pricing)

## Install

```sh
npm install @crawlora-org/gab
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { GabClient } from "@crawlora-org/gab";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GabClient({ apiKey });
const result1 = await client.explore({ page: 1 });
console.log(result1);
const result2 = await client.marketplaceCategories({});
console.log(result2);
```

The client also exports `Client` as an alias for `GabClient`. Operation
methods are available directly in camelCase and through the `gab`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-gab/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-gab/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Gab API endpoints

This package exposes each route below as a direct method and through the `gab` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-gab/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
