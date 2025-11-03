import time

def api_data_fetcher(total_pages=3):
    """Simulate API pagination generator"""
    for page in range(1, total_pages + 1):
        time.sleep(1)  # simulate network delay
        yield {"page": page, "data": [f"item_{i}" for i in range((page-1)*3, page*3)]}

# Use generator
for page_data in api_data_fetcher():
    print(page_data)
