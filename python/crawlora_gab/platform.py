"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class GabClient(CrawloraClient):
    """Synchronous Gab API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-gab-python/0.1.0')
        super().__init__(*args, **kwargs)

    def account(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-account', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-account-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-account-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-account-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-business', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-business-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-business-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-business-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def custom_emojis(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-custom-emojis', params, response_type=response_type, timeout=timeout, headers=headers)

    def explore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-explore', params, response_type=response_type, timeout=timeout, headers=headers)

    def group(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-group', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-group-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_pins(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-group-pins', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-group-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def groups_featured(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-groups-featured', params, response_type=response_type, timeout=timeout, headers=headers)

    def marketplace_attributes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-marketplace-attributes', params, response_type=response_type, timeout=timeout, headers=headers)

    def marketplace_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-marketplace-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def marketplace_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-marketplace-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def marketplace_listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-marketplace-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    def marketplace_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-marketplace-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-status-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_context(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-status-context', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_reblogged_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-status-reblogged-by', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-status-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-status-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    def suggested_accounts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-suggested-accounts', params, response_type=response_type, timeout=timeout, headers=headers)

    def links_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-links-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def polls_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-polls-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def pro_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-pro-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('gab-video-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncGabClient(AsyncCrawloraClient):
    """Asynchronous Gab API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-gab-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def account(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-account', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-account-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-account-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-account-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-business', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-business-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-business-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-business-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def custom_emojis(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-custom-emojis', params, response_type=response_type, timeout=timeout, headers=headers)

    async def explore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-explore', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-group', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-group-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_pins(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-group-pins', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-group-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def groups_featured(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-groups-featured', params, response_type=response_type, timeout=timeout, headers=headers)

    async def marketplace_attributes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-marketplace-attributes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def marketplace_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-marketplace-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def marketplace_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-marketplace-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def marketplace_listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-marketplace-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def marketplace_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-marketplace-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-status-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_context(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-status-context', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_reblogged_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-status-reblogged-by', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-status-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-status-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    async def suggested_accounts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-suggested-accounts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def links_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-links-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def polls_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-polls-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pro_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-pro-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('gab-video-timeline', params, response_type=response_type, timeout=timeout, headers=headers)
