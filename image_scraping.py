import os
from icrawler.builtin import BingImageCrawler

# 1. Define our categories and their search queries
# We use multiple queries per category to get a diverse look
categories = {
    "fresh_clean": [
        "person wet hair portrait", 
        "fresh face morning routine", 
        "woman in white bathrobe",
        "clean skin glowing face"
    ],
    "needs_bath": [
        "person with dirty hair",
        "person with dirty face",
        "messy hair person",
        "person looking unclean"
    ]
}

def download_category_images(label, queries, limit=1000):
    save_dir = f"dataset/{label}"
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
        
    images_per_query = limit // len(queries)
    
    for query in queries:
        print(f"--- Scraping {images_per_query} images for: {query} ---")
        crawler = BingImageCrawler(
            downloader_threads=4,
            storage={'root_dir': save_dir}
        )
        crawler.crawl(keyword=query, max_num=images_per_query)

# 2. Run the scraper
if __name__ == "__main__":
    for label, queries in categories.items():
        download_category_images(label, queries, limit=1000)
    print("\n✅ Scraping complete! Check the 'dataset/' folder.")