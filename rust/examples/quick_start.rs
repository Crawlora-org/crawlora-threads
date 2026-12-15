use crawlora_threads::{Client, ModelThreadsSearchResponseDoc, ThreadsSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .threads
        .search(ThreadsSearchParams {
            q: Some("python".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelThreadsSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
