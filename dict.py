class DictionaryManager:
    def __init__(self):
        """Create an empty dictionary."""
        self.data = {}

    def add_item(self, key, value):
        """Add a new key-value pair."""
        self.data[key] = value

    def remove_item(self, key):
        """Remove a key-value pair."""
        if key in self.data:
            del self.data[key]
            print(f"Key '{key}' removed successfully.")
        else:
            print(f"Key '{key}' not found.")

    def update_item(self, key, value):
        """Update the value of an existing key."""
        if key in self.data:
            self.data[key] = value
            print(f"Key '{key}' updated successfully.")
        else:
            print(f"Key '{key}' not found.")

    def get_value(self, key):
        """Retrieve the value associated with a key."""
        return self.data.get(key, "Key not found")

    def display_dictionary(self):
        """Display the dictionary."""
        print("Current Dictionary:", self.data)


def main():
    # Create DictionaryManager object
    manager = DictionaryManager()

    print("1. Empty Dictionary Created")
    manager.display_dictionary()

    # Add key-value pairs
    print("\n2. Adding Key-Value Pairs")
    manager.add_item("name", "Kavya")
    manager.add_item("age", 21)
    manager.add_item("course", "B.Tech")
    manager.display_dictionary()

    # Retrieve value
    print("\n3. Retrieving Value")
    print("Value of 'name':", manager.get_value("name"))

    # Update value
    print("\n4. Updating Value")
    manager.update_item("age", 22)
    manager.display_dictionary()

    # Remove key-value pair
    print("\n5. Removing Key-Value Pair")
    manager.remove_item("course")
    manager.display_dictionary()

    # Try accessing a non-existing key
    print("\n6. Accessing Non-Existing Key")
    print(manager.get_value("city"))


if __name__ == "__main__":
    main()