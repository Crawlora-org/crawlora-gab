use crawlora_gab::{Client, GabExploreParams, ModelGabResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .gab
        .explore(GabExploreParams {
            page: Some(1),
            ..Default::default()
        })
        .await?;
    let data: ModelGabResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
