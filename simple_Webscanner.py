import requests


def check_directory_listing(url):
    try:
        response = requests.get(url)

        if response.status_code == 200 and "<title>Index of /" in response.text:
            return True
        else:
            return False

    except requests.RequestException:
        return False


if __name__ == "__main__":
    target_url = input("Enter the target URL (e.g., http://example.com/): ")

    if check_directory_listing(target_url):
        print(f"Directory Listing is enabled on {target_url}")
    else:
        print(f"Directory Listing is not enabled on {target_url}")
