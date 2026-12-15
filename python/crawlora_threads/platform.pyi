from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelThreadsTopicSearchResponseDoc = TypedDict('ModelThreadsTopicSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsTopicSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsTopicSearchResult = TypedDict('ModelThreadsTopicSearchResult', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelThreadsThread]],
    'pagination_limited': NotRequired[bool],
    'query': NotRequired[str],
    'topic_id': NotRequired[str],
}, total=False)

ModelThreadsThread = TypedDict('ModelThreadsThread', {
    'author': NotRequired[ModelThreadsAuthor],
    'code': NotRequired[str],
    'created_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_urls': NotRequired[list[str]],
    'is_reply': NotRequired[bool],
    'like_count': NotRequired[int],
    'quote_count': NotRequired[int],
    'reply_count': NotRequired[int],
    'reply_to': NotRequired[str],
    'repost_count': NotRequired[int],
    'text': NotRequired[str],
    'topic': NotRequired[ModelThreadsTopic],
    'url': NotRequired[str],
    'video_urls': NotRequired[list[str]],
}, total=False)

ModelThreadsTopic = TypedDict('ModelThreadsTopic', {
    'community_emoji': NotRequired[str],
    'community_favicon_url': NotRequired[str],
    'display_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'is_community': NotRequired[bool],
    'name': NotRequired[str],
    'search_query': NotRequired[str],
    'tag_cluster_name': NotRequired[str],
}, total=False)

ModelThreadsAuthor = TypedDict('ModelThreadsAuthor', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelThreadsSearchResponseDoc = TypedDict('ModelThreadsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsSearchResult = TypedDict('ModelThreadsSearchResult', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelThreadsThread]],
    'next_cursor': NotRequired[str],
    'pagination_limited': NotRequired[bool],
    'query': NotRequired[str],
    'requested_sort': NotRequired[str],
    'sort': NotRequired[str],
}, total=False)

ModelThreadsProfileTopicsResponseDoc = TypedDict('ModelThreadsProfileTopicsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsProfileTopicsResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsProfileTopicsResult = TypedDict('ModelThreadsProfileTopicsResult', {
    'items': NotRequired[list[ModelThreadsTopic]],
    'username': NotRequired[str],
}, total=False)

ModelThreadsProfileRepostsResponseDoc = TypedDict('ModelThreadsProfileRepostsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsProfileRepostsResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsProfileRepostsResult = TypedDict('ModelThreadsProfileRepostsResult', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelThreadsThread]],
    'pagination_limited': NotRequired[bool],
    'username': NotRequired[str],
}, total=False)

ModelThreadsProfileRepliesResponseDoc = TypedDict('ModelThreadsProfileRepliesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsProfileRepliesResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsProfileRepliesResult = TypedDict('ModelThreadsProfileRepliesResult', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelThreadsThread]],
    'pagination_limited': NotRequired[bool],
    'username': NotRequired[str],
}, total=False)

ModelThreadsProfilePostsResponseDoc = TypedDict('ModelThreadsProfilePostsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsProfilePostsResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsProfilePostsResult = TypedDict('ModelThreadsProfilePostsResult', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelThreadsThread]],
    'next_cursor': NotRequired[str],
    'pagination_limited': NotRequired[bool],
    'username': NotRequired[str],
}, total=False)

ModelThreadsProfileMediaResponseDoc = TypedDict('ModelThreadsProfileMediaResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsProfileMediaResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsProfileMediaResult = TypedDict('ModelThreadsProfileMediaResult', {
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelThreadsThread]],
    'pagination_limited': NotRequired[bool],
    'username': NotRequired[str],
}, total=False)

ModelThreadsProfileResponseDoc = TypedDict('ModelThreadsProfileResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsProfile],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsProfile = TypedDict('ModelThreadsProfile', {
    'avatar_url': NotRequired[str],
    'bio_links': NotRequired[list[str]],
    'biography': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'followers_count': NotRequired[int],
    'id': NotRequired[str],
    'is_verified': NotRequired[bool],
    'name': NotRequired[str],
    'threads_count': NotRequired[int],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelThreadsRepliesResponseDoc = TypedDict('ModelThreadsRepliesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsRepliesResult],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsRepliesResult = TypedDict('ModelThreadsRepliesResult', {
    'code': NotRequired[str],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelThreadsThread]],
    'next_cursor': NotRequired[str],
    'pagination_limited': NotRequired[bool],
    'username': NotRequired[str],
}, total=False)

ModelThreadsPostResponseDoc = TypedDict('ModelThreadsPostResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelThreadsPost],
    'msg': NotRequired[str],
}, total=False)

ModelThreadsPost = TypedDict('ModelThreadsPost', {
    'author': NotRequired[ModelThreadsAuthor],
    'code': NotRequired[str],
    'created_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'image_urls': NotRequired[list[str]],
    'like_count': NotRequired[int],
    'quote_count': NotRequired[int],
    'reply_count': NotRequired[int],
    'repost_count': NotRequired[int],
    'text': NotRequired[str],
    'topic': NotRequired[ModelThreadsTopic],
    'url': NotRequired[str],
    'video_urls': NotRequired[list[str]],
}, total=False)

ThreadsPostResponse = ModelThreadsPostResponseDoc
ThreadsPostParams = TypedDict('ThreadsPostParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsPostRepliesResponse = ModelThreadsRepliesResponseDoc
ThreadsPostRepliesParams = TypedDict('ThreadsPostRepliesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsProfileResponse = ModelThreadsProfileResponseDoc
ThreadsProfileParams = TypedDict('ThreadsProfileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

ThreadsProfileMediaResponse = ModelThreadsProfileMediaResponseDoc
ThreadsProfileMediaParams = TypedDict('ThreadsProfileMediaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

ThreadsProfilePostsResponse = ModelThreadsProfilePostsResponseDoc
ThreadsProfilePostsParams = TypedDict('ThreadsProfilePostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ThreadsProfileRepliesResponse = ModelThreadsProfileRepliesResponseDoc
ThreadsProfileRepliesParams = TypedDict('ThreadsProfileRepliesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

ThreadsProfileRepostsResponse = ModelThreadsProfileRepostsResponseDoc
ThreadsProfileRepostsParams = TypedDict('ThreadsProfileRepostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

ThreadsProfileTopicsResponse = ModelThreadsProfileTopicsResponseDoc
ThreadsProfileTopicsParams = TypedDict('ThreadsProfileTopicsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

ThreadsSearchResponse = ModelThreadsSearchResponseDoc
ThreadsSearchParams = TypedDict('ThreadsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'sort': NotRequired[Literal['top', 'recent']],
}, total=False)

ThreadsTopicSearchResponse = ModelThreadsTopicSearchResponseDoc
ThreadsTopicSearchParams = TypedDict('ThreadsTopicSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'tag_id': Required[str],
}, total=False)

class ThreadsGroup:
    @overload
    def post(self, **params: Unpack[ThreadsPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[ThreadsPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[ThreadsPostDefaultParams]) -> ThreadsPostResponse: ...
    @overload
    def post_replies(self, **params: Unpack[ThreadsPostRepliesStreamParams]) -> BinaryIO: ...
    @overload
    def post_replies(self, **params: Unpack[ThreadsPostRepliesTextResponseParams]) -> str: ...
    @overload
    def post_replies(self, **params: Unpack[ThreadsPostRepliesDefaultParams]) -> ThreadsPostRepliesResponse: ...
    @overload
    def profile(self, **params: Unpack[ThreadsProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[ThreadsProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[ThreadsProfileDefaultParams]) -> ThreadsProfileResponse: ...
    @overload
    def profile_media(self, **params: Unpack[ThreadsProfileMediaStreamParams]) -> BinaryIO: ...
    @overload
    def profile_media(self, **params: Unpack[ThreadsProfileMediaTextResponseParams]) -> str: ...
    @overload
    def profile_media(self, **params: Unpack[ThreadsProfileMediaDefaultParams]) -> ThreadsProfileMediaResponse: ...
    @overload
    def profile_posts(self, **params: Unpack[ThreadsProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_posts(self, **params: Unpack[ThreadsProfilePostsTextResponseParams]) -> str: ...
    @overload
    def profile_posts(self, **params: Unpack[ThreadsProfilePostsDefaultParams]) -> ThreadsProfilePostsResponse: ...
    @overload
    def profile_replies(self, **params: Unpack[ThreadsProfileRepliesStreamParams]) -> BinaryIO: ...
    @overload
    def profile_replies(self, **params: Unpack[ThreadsProfileRepliesTextResponseParams]) -> str: ...
    @overload
    def profile_replies(self, **params: Unpack[ThreadsProfileRepliesDefaultParams]) -> ThreadsProfileRepliesResponse: ...
    @overload
    def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsTextResponseParams]) -> str: ...
    @overload
    def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsDefaultParams]) -> ThreadsProfileRepostsResponse: ...
    @overload
    def profile_topics(self, **params: Unpack[ThreadsProfileTopicsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_topics(self, **params: Unpack[ThreadsProfileTopicsTextResponseParams]) -> str: ...
    @overload
    def profile_topics(self, **params: Unpack[ThreadsProfileTopicsDefaultParams]) -> ThreadsProfileTopicsResponse: ...
    @overload
    def search(self, **params: Unpack[ThreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ThreadsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ThreadsSearchDefaultParams]) -> ThreadsSearchResponse: ...
    @overload
    def topic_search(self, **params: Unpack[ThreadsTopicSearchStreamParams]) -> BinaryIO: ...
    @overload
    def topic_search(self, **params: Unpack[ThreadsTopicSearchTextResponseParams]) -> str: ...
    @overload
    def topic_search(self, **params: Unpack[ThreadsTopicSearchDefaultParams]) -> ThreadsTopicSearchResponse: ...

OperationId = Literal[
    'threads-post',
    'threads-post-replies',
    'threads-profile',
    'threads-profile-media',
    'threads-profile-posts',
    'threads-profile-replies',
    'threads-profile-reposts',
    'threads-profile-topics',
    'threads-search',
    'threads-topic-search',
]

class CrawloraClient:
    threads: ThreadsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-post'],
        params: ThreadsPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsPostResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-post-replies'],
        params: ThreadsPostRepliesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsPostRepliesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-profile'],
        params: ThreadsProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-profile-media'],
        params: ThreadsProfileMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileMediaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-profile-posts'],
        params: ThreadsProfilePostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfilePostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-profile-replies'],
        params: ThreadsProfileRepliesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileRepliesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-profile-reposts'],
        params: ThreadsProfileRepostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileRepostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-profile-topics'],
        params: ThreadsProfileTopicsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileTopicsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-search'],
        params: ThreadsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['threads-topic-search'],
        params: ThreadsTopicSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsTopicSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-post'],
        params: ThreadsPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsPostResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-post-replies'],
        params: ThreadsPostRepliesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsPostRepliesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-profile'],
        params: ThreadsProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-profile-media'],
        params: ThreadsProfileMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileMediaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-profile-posts'],
        params: ThreadsProfilePostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfilePostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-profile-replies'],
        params: ThreadsProfileRepliesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileRepliesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-profile-reposts'],
        params: ThreadsProfileRepostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileRepostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-profile-topics'],
        params: ThreadsProfileTopicsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsProfileTopicsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-search'],
        params: ThreadsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['threads-topic-search'],
        params: ThreadsTopicSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ThreadsTopicSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ThreadsClient(CrawloraClient):
    def __enter__(self) -> ThreadsClient: ...
    @overload
    def post(self, **params: Unpack[ThreadsPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[ThreadsPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[ThreadsPostDefaultParams]) -> ThreadsPostResponse: ...
    @overload
    def post_replies(self, **params: Unpack[ThreadsPostRepliesStreamParams]) -> BinaryIO: ...
    @overload
    def post_replies(self, **params: Unpack[ThreadsPostRepliesTextResponseParams]) -> str: ...
    @overload
    def post_replies(self, **params: Unpack[ThreadsPostRepliesDefaultParams]) -> ThreadsPostRepliesResponse: ...
    @overload
    def profile(self, **params: Unpack[ThreadsProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[ThreadsProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[ThreadsProfileDefaultParams]) -> ThreadsProfileResponse: ...
    @overload
    def profile_media(self, **params: Unpack[ThreadsProfileMediaStreamParams]) -> BinaryIO: ...
    @overload
    def profile_media(self, **params: Unpack[ThreadsProfileMediaTextResponseParams]) -> str: ...
    @overload
    def profile_media(self, **params: Unpack[ThreadsProfileMediaDefaultParams]) -> ThreadsProfileMediaResponse: ...
    @overload
    def profile_posts(self, **params: Unpack[ThreadsProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_posts(self, **params: Unpack[ThreadsProfilePostsTextResponseParams]) -> str: ...
    @overload
    def profile_posts(self, **params: Unpack[ThreadsProfilePostsDefaultParams]) -> ThreadsProfilePostsResponse: ...
    @overload
    def profile_replies(self, **params: Unpack[ThreadsProfileRepliesStreamParams]) -> BinaryIO: ...
    @overload
    def profile_replies(self, **params: Unpack[ThreadsProfileRepliesTextResponseParams]) -> str: ...
    @overload
    def profile_replies(self, **params: Unpack[ThreadsProfileRepliesDefaultParams]) -> ThreadsProfileRepliesResponse: ...
    @overload
    def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsTextResponseParams]) -> str: ...
    @overload
    def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsDefaultParams]) -> ThreadsProfileRepostsResponse: ...
    @overload
    def profile_topics(self, **params: Unpack[ThreadsProfileTopicsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_topics(self, **params: Unpack[ThreadsProfileTopicsTextResponseParams]) -> str: ...
    @overload
    def profile_topics(self, **params: Unpack[ThreadsProfileTopicsDefaultParams]) -> ThreadsProfileTopicsResponse: ...
    @overload
    def search(self, **params: Unpack[ThreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ThreadsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ThreadsSearchDefaultParams]) -> ThreadsSearchResponse: ...
    @overload
    def topic_search(self, **params: Unpack[ThreadsTopicSearchStreamParams]) -> BinaryIO: ...
    @overload
    def topic_search(self, **params: Unpack[ThreadsTopicSearchTextResponseParams]) -> str: ...
    @overload
    def topic_search(self, **params: Unpack[ThreadsTopicSearchDefaultParams]) -> ThreadsTopicSearchResponse: ...

class AsyncThreadsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncThreadsClient: ...
    threads: _AsyncThreadsGroup
    @overload
    async def post(self, **params: Unpack[ThreadsPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[ThreadsPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[ThreadsPostDefaultParams]) -> ThreadsPostResponse: ...
    @overload
    async def post_replies(self, **params: Unpack[ThreadsPostRepliesStreamParams]) -> BinaryIO: ...
    @overload
    async def post_replies(self, **params: Unpack[ThreadsPostRepliesTextResponseParams]) -> str: ...
    @overload
    async def post_replies(self, **params: Unpack[ThreadsPostRepliesDefaultParams]) -> ThreadsPostRepliesResponse: ...
    @overload
    async def profile(self, **params: Unpack[ThreadsProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[ThreadsProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[ThreadsProfileDefaultParams]) -> ThreadsProfileResponse: ...
    @overload
    async def profile_media(self, **params: Unpack[ThreadsProfileMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_media(self, **params: Unpack[ThreadsProfileMediaTextResponseParams]) -> str: ...
    @overload
    async def profile_media(self, **params: Unpack[ThreadsProfileMediaDefaultParams]) -> ThreadsProfileMediaResponse: ...
    @overload
    async def profile_posts(self, **params: Unpack[ThreadsProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_posts(self, **params: Unpack[ThreadsProfilePostsTextResponseParams]) -> str: ...
    @overload
    async def profile_posts(self, **params: Unpack[ThreadsProfilePostsDefaultParams]) -> ThreadsProfilePostsResponse: ...
    @overload
    async def profile_replies(self, **params: Unpack[ThreadsProfileRepliesStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_replies(self, **params: Unpack[ThreadsProfileRepliesTextResponseParams]) -> str: ...
    @overload
    async def profile_replies(self, **params: Unpack[ThreadsProfileRepliesDefaultParams]) -> ThreadsProfileRepliesResponse: ...
    @overload
    async def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsTextResponseParams]) -> str: ...
    @overload
    async def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsDefaultParams]) -> ThreadsProfileRepostsResponse: ...
    @overload
    async def profile_topics(self, **params: Unpack[ThreadsProfileTopicsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_topics(self, **params: Unpack[ThreadsProfileTopicsTextResponseParams]) -> str: ...
    @overload
    async def profile_topics(self, **params: Unpack[ThreadsProfileTopicsDefaultParams]) -> ThreadsProfileTopicsResponse: ...
    @overload
    async def search(self, **params: Unpack[ThreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ThreadsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ThreadsSearchDefaultParams]) -> ThreadsSearchResponse: ...
    @overload
    async def topic_search(self, **params: Unpack[ThreadsTopicSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def topic_search(self, **params: Unpack[ThreadsTopicSearchTextResponseParams]) -> str: ...
    @overload
    async def topic_search(self, **params: Unpack[ThreadsTopicSearchDefaultParams]) -> ThreadsTopicSearchResponse: ...

class _AsyncThreadsGroup:
    @overload
    async def post(self, **params: Unpack[ThreadsPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[ThreadsPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[ThreadsPostDefaultParams]) -> ThreadsPostResponse: ...
    @overload
    async def post_replies(self, **params: Unpack[ThreadsPostRepliesStreamParams]) -> BinaryIO: ...
    @overload
    async def post_replies(self, **params: Unpack[ThreadsPostRepliesTextResponseParams]) -> str: ...
    @overload
    async def post_replies(self, **params: Unpack[ThreadsPostRepliesDefaultParams]) -> ThreadsPostRepliesResponse: ...
    @overload
    async def profile(self, **params: Unpack[ThreadsProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[ThreadsProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[ThreadsProfileDefaultParams]) -> ThreadsProfileResponse: ...
    @overload
    async def profile_media(self, **params: Unpack[ThreadsProfileMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_media(self, **params: Unpack[ThreadsProfileMediaTextResponseParams]) -> str: ...
    @overload
    async def profile_media(self, **params: Unpack[ThreadsProfileMediaDefaultParams]) -> ThreadsProfileMediaResponse: ...
    @overload
    async def profile_posts(self, **params: Unpack[ThreadsProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_posts(self, **params: Unpack[ThreadsProfilePostsTextResponseParams]) -> str: ...
    @overload
    async def profile_posts(self, **params: Unpack[ThreadsProfilePostsDefaultParams]) -> ThreadsProfilePostsResponse: ...
    @overload
    async def profile_replies(self, **params: Unpack[ThreadsProfileRepliesStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_replies(self, **params: Unpack[ThreadsProfileRepliesTextResponseParams]) -> str: ...
    @overload
    async def profile_replies(self, **params: Unpack[ThreadsProfileRepliesDefaultParams]) -> ThreadsProfileRepliesResponse: ...
    @overload
    async def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsTextResponseParams]) -> str: ...
    @overload
    async def profile_reposts(self, **params: Unpack[ThreadsProfileRepostsDefaultParams]) -> ThreadsProfileRepostsResponse: ...
    @overload
    async def profile_topics(self, **params: Unpack[ThreadsProfileTopicsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_topics(self, **params: Unpack[ThreadsProfileTopicsTextResponseParams]) -> str: ...
    @overload
    async def profile_topics(self, **params: Unpack[ThreadsProfileTopicsDefaultParams]) -> ThreadsProfileTopicsResponse: ...
    @overload
    async def search(self, **params: Unpack[ThreadsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ThreadsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ThreadsSearchDefaultParams]) -> ThreadsSearchResponse: ...
    @overload
    async def topic_search(self, **params: Unpack[ThreadsTopicSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def topic_search(self, **params: Unpack[ThreadsTopicSearchTextResponseParams]) -> str: ...
    @overload
    async def topic_search(self, **params: Unpack[ThreadsTopicSearchDefaultParams]) -> ThreadsTopicSearchResponse: ...

ThreadsPostDefaultParams = TypedDict('ThreadsPostDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsPostTextResponseParams = TypedDict('ThreadsPostTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsPostStreamParams = TypedDict('ThreadsPostStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsPostRepliesDefaultParams = TypedDict('ThreadsPostRepliesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsPostRepliesTextResponseParams = TypedDict('ThreadsPostRepliesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsPostRepliesStreamParams = TypedDict('ThreadsPostRepliesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'code': Required[str],
}, total=False)

ThreadsProfileDefaultParams = TypedDict('ThreadsProfileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

ThreadsProfileTextResponseParams = TypedDict('ThreadsProfileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

ThreadsProfileStreamParams = TypedDict('ThreadsProfileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

ThreadsProfileMediaDefaultParams = TypedDict('ThreadsProfileMediaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

ThreadsProfileMediaTextResponseParams = TypedDict('ThreadsProfileMediaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

ThreadsProfileMediaStreamParams = TypedDict('ThreadsProfileMediaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

ThreadsProfilePostsDefaultParams = TypedDict('ThreadsProfilePostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ThreadsProfilePostsTextResponseParams = TypedDict('ThreadsProfilePostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ThreadsProfilePostsStreamParams = TypedDict('ThreadsProfilePostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ThreadsProfileRepliesDefaultParams = TypedDict('ThreadsProfileRepliesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

ThreadsProfileRepliesTextResponseParams = TypedDict('ThreadsProfileRepliesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

ThreadsProfileRepliesStreamParams = TypedDict('ThreadsProfileRepliesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

ThreadsProfileRepostsDefaultParams = TypedDict('ThreadsProfileRepostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

ThreadsProfileRepostsTextResponseParams = TypedDict('ThreadsProfileRepostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

ThreadsProfileRepostsStreamParams = TypedDict('ThreadsProfileRepostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

ThreadsProfileTopicsDefaultParams = TypedDict('ThreadsProfileTopicsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

ThreadsProfileTopicsTextResponseParams = TypedDict('ThreadsProfileTopicsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

ThreadsProfileTopicsStreamParams = TypedDict('ThreadsProfileTopicsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

ThreadsSearchDefaultParams = TypedDict('ThreadsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'sort': NotRequired[Literal['top', 'recent']],
}, total=False)

ThreadsSearchTextResponseParams = TypedDict('ThreadsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'sort': NotRequired[Literal['top', 'recent']],
}, total=False)

ThreadsSearchStreamParams = TypedDict('ThreadsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'sort': NotRequired[Literal['top', 'recent']],
}, total=False)

ThreadsTopicSearchDefaultParams = TypedDict('ThreadsTopicSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'tag_id': Required[str],
}, total=False)

ThreadsTopicSearchTextResponseParams = TypedDict('ThreadsTopicSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'tag_id': Required[str],
}, total=False)

ThreadsTopicSearchStreamParams = TypedDict('ThreadsTopicSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'tag_id': Required[str],
}, total=False)
