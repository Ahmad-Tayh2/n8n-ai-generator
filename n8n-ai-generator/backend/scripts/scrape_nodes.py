

import os
import json
from bs4 import BeautifulSoup

def scrape_n8n_nodes_from_local():
    """
    Scrapes the n8n documentation from a local directory to extract information about all available nodes.
    """
    base_dir = "docs.n8n.io"
    integrations_dir = os.path.join(base_dir, "integrations")

    print("Starting node scraping process from local files...")

    if not os.path.exists(integrations_dir):
        print(f"Error: The directory {integrations_dir} was not found.")
        return

    node_links = []
    for root, dirs, files in os.walk(integrations_dir):
        for file in files:
            if file == "index.html":
                node_links.append(os.path.join(root, file))

    print(f"Found {len(node_links)} unique node links.")

    all_nodes_data = []

    for node_path in node_links:
        try:
            print(f"Scraping {node_path}...")
            with open(node_path, 'r', encoding='utf-8') as f:
                node_soup = BeautifulSoup(f.read(), "html.parser")

            article = node_soup.find("article", class_="md-content__inner")
            if not article:
                print(f"Could not find main content for {node_path}")
                continue

            node_name = article.find("h1").text.strip() if article.find("h1") else "Unknown Node"
            
            description = ""
            for sibling in article.find("h1").find_next_siblings():
                if sibling.name == 'h2':
                    break
                if sibling.name == 'p':
                    description += sibling.text.strip() + "\n\n"

            node_data = {
                "name": node_name,
                "path": node_path,
                "description": description.strip(),
                "properties": []
            }

            for section in article.find_all(['h2', 'h3']):
                prop_name = section.text.strip().replace('#', '')
                prop_desc = ""
                for sibling in section.find_next_siblings():
                    if sibling.name in ['h2', 'h3']:
                        break
                    if sibling.name == 'p':
                        prop_desc += sibling.text.strip() + " "
                    elif sibling.name == 'ul':
                        for li in sibling.find_all('li'):
                            prop_desc += "- " + li.text.strip() + "\n"
                
                if prop_name and prop_desc:
                    node_data["properties"].append({
                        "name": prop_name,
                        "description": prop_desc.strip()
                    })

            all_nodes_data.append(node_data)

        except Exception as e:
            print(f"An unexpected error occurred while scraping {node_path}: {e}")

    # Save the data
    output_path = "data/all_nodes.json"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(all_nodes_data, f, indent=2)

    print(f"Successfully scraped {len(all_nodes_data)} nodes.")
    print(f"Data saved to {output_path}")

if __name__ == "__main__":
    scrape_n8n_nodes_from_local()

