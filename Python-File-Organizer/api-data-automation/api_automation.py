import csv
import requests

API_URL = "https://jsonplaceholder.typicode.com/users"


def get_users():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("Error: The API request timed out.")
        return []

    except requests.exceptions.RequestException as error:
        print(f"Error connecting to API: {error}")
        return []


def save_to_csv(users):
    with open("users.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Name", "Email", "City", "Company"])

        for user in users:
            writer.writerow([
                user["name"],
                user["email"],
                user["address"]["city"],
                user["company"]["name"]
            ])


def main():
    print("Fetching data from API...")

    users = get_users()

    if not users:
        print("No data was received.")
        return

    save_to_csv(users)

    print(f"Done! Saved {len(users)} users to users.csv")


if __name__ == "__main__":
    main()