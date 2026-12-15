import { ThreadsClient } from "../src/index.js";

const client = new ThreadsClient({ apiKey: "test-key" });
void client.post({"username": "sample", "code": "sample"});
void client.request("threads-post", {"username": "sample", "code": "sample"});
const streamResponse: Promise<Response> = client.request("threads-post", {"username": "sample", "code": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("threads-post", {"username": "sample", "code": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.post({"username": "sample", "code": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("threads-post", {"username": "sample", "code": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("threads-post", {"username": "sample", "code": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.post();
