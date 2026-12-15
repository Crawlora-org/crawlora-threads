import { ThreadsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ThreadsClient({ apiKey });

  const search = await client.search({ q: "python" });
  console.log("search", search);
  const profile = await client.profile({ username: "nasa" });
  console.log("profile", profile);
