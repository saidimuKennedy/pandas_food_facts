import requests
import pandas as pd
import matplotlib.pyplot as plt

# Define the API URL with a placeholder for the category
base_url = "https://world.openfoodfacts.org/cgi/search.pl?search_terms={category}&search_simple=1&action=process&json=1"

# Replace 'organic' with the category you're interested in
category = "organic"

# Build the full URL
url = base_url.format(category=category)

# Fetch data from the API
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    data = response.json()
    products = data.get("products", [])
    if not products:
        print("No products found for the given category.")
    else:
        # Convert the data to a DataFrame
        df = pd.DataFrame(products)

        # Select the 'packaging' column
        packaging_data = df["packaging"].dropna()

        # Calculate the value counts
        packaging_counts = packaging_data.value_counts().head(10)

        # Create a bar chart
        packaging_counts.plot(kind="bar")
        plt.title("Top 10 Packaging Types")
        plt.xlabel("Packaging Type")
        plt.ylabel("Number of Products")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        # Save the chart to a file
        plt.savefig("packaging_counts.png")

        # Save the packaging counts to a CSV file
        packaging_counts.to_csv("packaging_counts.csv")

        print(f"Fetched {len(products)} products related to '{category}'")
        print(df.head())
        print("\nTop 10 packaging types:")
        print(packaging_counts)


else:
    print(f"Failed to fetch data. Status code: {response.status_code}")
