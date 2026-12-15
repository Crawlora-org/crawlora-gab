package net.crawlora.gab;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Gab endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 33;
    public static final List<String> OPERATION_IDS = List.of(
            "gab-account",
            "gab-account-feed",
            "gab-account-lookup",
            "gab-account-statuses",
            "gab-business",
            "gab-business-browse",
            "gab-business-categories",
            "gab-business-search",
            "gab-custom-emojis",
            "gab-explore",
            "gab-group",
            "gab-group-categories",
            "gab-group-pins",
            "gab-group-timeline",
            "gab-groups-featured",
            "gab-links-timeline",
            "gab-marketplace-attributes",
            "gab-marketplace-browse",
            "gab-marketplace-categories",
            "gab-marketplace-listing",
            "gab-marketplace-search",
            "gab-polls-timeline",
            "gab-popular",
            "gab-pro-timeline",
            "gab-search",
            "gab-status",
            "gab-status-comments",
            "gab-status-context",
            "gab-status-reblogged-by",
            "gab-status-stats",
            "gab-status-thread",
            "gab-suggested-accounts",
            "gab-video-timeline"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("gab-account", new Operation("gab-account", "GET", "/gab/account", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-account-feed", new Operation("gab-account-feed", "GET", "/gab/account/feed", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("newest", "no-reposts", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"), "csv")), Map.entry("only_comments", new Param("only_comments", "query", false, "boolean", List.of(), "csv")), Map.entry("only_media", new Param("only_media", "query", false, "boolean", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-account-lookup", new Operation("gab-account-lookup", "GET", "/gab/account/lookup", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-account-statuses", new Operation("gab-account-statuses", "GET", "/gab/account/statuses", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("pinned", new Param("pinned", "query", false, "boolean", List.of(), "csv")), Map.entry("only_media", new Param("only_media", "query", false, "boolean", List.of(), "csv")), Map.entry("exclude_replies", new Param("exclude_replies", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-business", new Operation("gab-business", "GET", "/gab/business", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-business-browse", new Operation("gab-business-browse", "GET", "/gab/business/browse", Map.of(), List.of("application/json")));
        operations.put("gab-business-categories", new Operation("gab-business-categories", "GET", "/gab/business/categories", Map.of(), List.of("application/json")));
        operations.put("gab-business-search", new Operation("gab-business-search", "GET", "/gab/business/search", Map.ofEntries(Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "string", List.of(), "csv")), Map.entry("category_slug", new Param("category_slug", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-custom-emojis", new Operation("gab-custom-emojis", "GET", "/gab/custom-emojis", Map.of(), List.of("application/json")));
        operations.put("gab-explore", new Operation("gab-explore", "GET", "/gab/explore", Map.ofEntries(Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("hot", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-group", new Operation("gab-group", "GET", "/gab/group", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-group-categories", new Operation("gab-group-categories", "GET", "/gab/group/categories", Map.of(), List.of("application/json")));
        operations.put("gab-group-pins", new Operation("gab-group-pins", "GET", "/gab/group/pins", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-group-timeline", new Operation("gab-group-timeline", "GET", "/gab/group/timeline", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("hot", "newest", "recent", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-groups-featured", new Operation("gab-groups-featured", "GET", "/gab/groups/featured", Map.of(), List.of("application/json")));
        operations.put("gab-marketplace-attributes", new Operation("gab-marketplace-attributes", "GET", "/gab/marketplace/attributes", Map.of(), List.of("application/json")));
        operations.put("gab-marketplace-browse", new Operation("gab-marketplace-browse", "GET", "/gab/marketplace/browse", Map.of(), List.of("application/json")));
        operations.put("gab-marketplace-categories", new Operation("gab-marketplace-categories", "GET", "/gab/marketplace/categories", Map.of(), List.of("application/json")));
        operations.put("gab-marketplace-listing", new Operation("gab-marketplace-listing", "GET", "/gab/marketplace/listing", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-marketplace-search", new Operation("gab-marketplace-search", "GET", "/gab/marketplace/search", Map.ofEntries(Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "string", List.of(), "csv")), Map.entry("category_slug", new Param("category_slug", "query", false, "string", List.of(), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "integer", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "integer", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("newest", "oldest", "price-asc", "price-desc"), "csv")), Map.entry("business_id", new Param("business_id", "query", false, "string", List.of(), "csv")), Map.entry("account_id", new Param("account_id", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-popular", new Operation("gab-popular", "GET", "/gab/popular", Map.of(), List.of("application/json")));
        operations.put("gab-search", new Operation("gab-search", "GET", "/gab/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("top", "account", "group", "status", "link", "feed", "hashtag", "business"), "csv")), Map.entry("only_verified", new Param("only_verified", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-status", new Operation("gab-status", "GET", "/gab/status", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-status-comments", new Operation("gab-status-comments", "GET", "/gab/status/comments", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("oldest", "newest", "most-liked"), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-status-context", new Operation("gab-status-context", "GET", "/gab/status/context", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-status-reblogged-by", new Operation("gab-status-reblogged-by", "GET", "/gab/status/reblogged-by", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-status-stats", new Operation("gab-status-stats", "GET", "/gab/status/stats", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-status-thread", new Operation("gab-status-thread", "GET", "/gab/status/thread", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("oldest", "newest", "most-liked"), "csv"))), List.of("application/json")));
        operations.put("gab-suggested-accounts", new Operation("gab-suggested-accounts", "GET", "/gab/suggestions/verified", Map.of(), List.of("application/json")));
        operations.put("gab-links-timeline", new Operation("gab-links-timeline", "GET", "/gab/timeline/links", Map.ofEntries(Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-polls-timeline", new Operation("gab-polls-timeline", "GET", "/gab/timeline/polls", Map.ofEntries(Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("hot", "newest", "recent", "rising", "most_votes", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-pro-timeline", new Operation("gab-pro-timeline", "GET", "/gab/timeline/pro", Map.ofEntries(Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"), "csv")), Map.entry("media_type", new Param("media_type", "query", false, "string", List.of("photos"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("gab-video-timeline", new Operation("gab-video-timeline", "GET", "/gab/timeline/video", Map.ofEntries(Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("newest", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"), "csv")), Map.entry("media_type", new Param("media_type", "query", false, "string", List.of("clips"), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Gab operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object account(Map<String, ?> params) { return request("gab-account", params); }
    public Object accountFeed(Map<String, ?> params) { return request("gab-account-feed", params); }
    public Object accountLookup(Map<String, ?> params) { return request("gab-account-lookup", params); }
    public Object accountStatuses(Map<String, ?> params) { return request("gab-account-statuses", params); }
    public Object business(Map<String, ?> params) { return request("gab-business", params); }
    public Object businessBrowse(Map<String, ?> params) { return request("gab-business-browse", params); }
    public Object businessCategories(Map<String, ?> params) { return request("gab-business-categories", params); }
    public Object businessSearch(Map<String, ?> params) { return request("gab-business-search", params); }
    public Object customEmojis(Map<String, ?> params) { return request("gab-custom-emojis", params); }
    public Object explore(Map<String, ?> params) { return request("gab-explore", params); }
    public Object group(Map<String, ?> params) { return request("gab-group", params); }
    public Object groupCategories(Map<String, ?> params) { return request("gab-group-categories", params); }
    public Object groupPins(Map<String, ?> params) { return request("gab-group-pins", params); }
    public Object groupTimeline(Map<String, ?> params) { return request("gab-group-timeline", params); }
    public Object groupsFeatured(Map<String, ?> params) { return request("gab-groups-featured", params); }
    public Object marketplaceAttributes(Map<String, ?> params) { return request("gab-marketplace-attributes", params); }
    public Object marketplaceBrowse(Map<String, ?> params) { return request("gab-marketplace-browse", params); }
    public Object marketplaceCategories(Map<String, ?> params) { return request("gab-marketplace-categories", params); }
    public Object marketplaceListing(Map<String, ?> params) { return request("gab-marketplace-listing", params); }
    public Object marketplaceSearch(Map<String, ?> params) { return request("gab-marketplace-search", params); }
    public Object popular(Map<String, ?> params) { return request("gab-popular", params); }
    public Object search(Map<String, ?> params) { return request("gab-search", params); }
    public Object status(Map<String, ?> params) { return request("gab-status", params); }
    public Object statusComments(Map<String, ?> params) { return request("gab-status-comments", params); }
    public Object statusContext(Map<String, ?> params) { return request("gab-status-context", params); }
    public Object statusRebloggedBy(Map<String, ?> params) { return request("gab-status-reblogged-by", params); }
    public Object statusStats(Map<String, ?> params) { return request("gab-status-stats", params); }
    public Object statusThread(Map<String, ?> params) { return request("gab-status-thread", params); }
    public Object suggestedAccounts(Map<String, ?> params) { return request("gab-suggested-accounts", params); }
    public Object linksTimeline(Map<String, ?> params) { return request("gab-links-timeline", params); }
    public Object pollsTimeline(Map<String, ?> params) { return request("gab-polls-timeline", params); }
    public Object proTimeline(Map<String, ?> params) { return request("gab-pro-timeline", params); }
    public Object videoTimeline(Map<String, ?> params) { return request("gab-video-timeline", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
