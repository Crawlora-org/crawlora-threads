# Crawlora Threads JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| threads | `threads.post` | `threads-post` | `GET /threads/post/{username}/{code}` | `username` (path string required)<br>`code` (path string required) | `ApiKeyAuth` | `ThreadsPostResponse` |  |
| threads | `threads.postReplies` | `threads-post-replies` | `GET /threads/post/{username}/{code}/replies` | `username` (path string required)<br>`code` (path string required) | `ApiKeyAuth` | `ThreadsPostRepliesResponse` |  |
| threads | `threads.profile` | `threads-profile` | `GET /threads/profile/{username}` | `username` (path string required) | `ApiKeyAuth` | `ThreadsProfileResponse` |  |
| threads | `threads.profileMedia` | `threads-profile-media` | `GET /threads/profile/{username}/media` | `username` (path string required) | `ApiKeyAuth` | `ThreadsProfileMediaResponse` |  |
| threads | `threads.profilePosts` | `threads-profile-posts` | `GET /threads/profile/{username}/posts` | `username` (path string required)<br>`cursor` (query string) | `ApiKeyAuth` | `ThreadsProfilePostsResponse` |  |
| threads | `threads.profileReplies` | `threads-profile-replies` | `GET /threads/profile/{username}/replies` | `username` (path string required) | `ApiKeyAuth` | `ThreadsProfileRepliesResponse` |  |
| threads | `threads.profileReposts` | `threads-profile-reposts` | `GET /threads/profile/{username}/reposts` | `username` (path string required) | `ApiKeyAuth` | `ThreadsProfileRepostsResponse` |  |
| threads | `threads.profileTopics` | `threads-profile-topics` | `GET /threads/profile/{username}/topics` | `username` (path string required) | `ApiKeyAuth` | `ThreadsProfileTopicsResponse` |  |
| threads | `threads.search` | `threads-search` | `GET /threads/search` | `q` (query string required)<br>`sort` (query "top" \| "recent") | `ApiKeyAuth` | `ThreadsSearchResponse` |  |
| threads | `threads.topicSearch` | `threads-topic-search` | `GET /threads/search/topics` | `q` (query string required)<br>`tag_id` (query string required) | `ApiKeyAuth` | `ThreadsTopicSearchResponse` |  |
