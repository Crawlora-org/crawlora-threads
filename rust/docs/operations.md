# Crawlora Threads Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| threads | `threads.post` | `threads-post` | `GET /threads/post/{username}/{code}` | `username` (path String required)<br>`code` (path String required) | `ApiKeyAuth` | `ThreadsPostResponse` |  |
| threads | `threads.post_replies` | `threads-post-replies` | `GET /threads/post/{username}/{code}/replies` | `username` (path String required)<br>`code` (path String required) | `ApiKeyAuth` | `ThreadsPostRepliesResponse` |  |
| threads | `threads.profile` | `threads-profile` | `GET /threads/profile/{username}` | `username` (path String required) | `ApiKeyAuth` | `ThreadsProfileResponse` |  |
| threads | `threads.profile_media` | `threads-profile-media` | `GET /threads/profile/{username}/media` | `username` (path String required) | `ApiKeyAuth` | `ThreadsProfileMediaResponse` |  |
| threads | `threads.profile_posts` | `threads-profile-posts` | `GET /threads/profile/{username}/posts` | `username` (path String required)<br>`cursor` (query String) | `ApiKeyAuth` | `ThreadsProfilePostsResponse` |  |
| threads | `threads.profile_replies` | `threads-profile-replies` | `GET /threads/profile/{username}/replies` | `username` (path String required) | `ApiKeyAuth` | `ThreadsProfileRepliesResponse` |  |
| threads | `threads.profile_reposts` | `threads-profile-reposts` | `GET /threads/profile/{username}/reposts` | `username` (path String required) | `ApiKeyAuth` | `ThreadsProfileRepostsResponse` |  |
| threads | `threads.profile_topics` | `threads-profile-topics` | `GET /threads/profile/{username}/topics` | `username` (path String required) | `ApiKeyAuth` | `ThreadsProfileTopicsResponse` |  |
| threads | `threads.search` | `threads-search` | `GET /threads/search` | `q` (query String required)<br>`sort` (query String enum{top, recent}) | `ApiKeyAuth` | `ThreadsSearchResponse` |  |
| threads | `threads.topic_search` | `threads-topic-search` | `GET /threads/search/topics` | `q` (query String required)<br>`tag_id` (query String required) | `ApiKeyAuth` | `ThreadsTopicSearchResponse` |  |
