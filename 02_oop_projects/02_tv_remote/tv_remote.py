class TVRemote:
    """Represent a TV remote and its basic controls."""

    def __init__(self, color, size, brand):
        """Initialize a TV remote with its main properties."""
        # Store the remote's properties on this specific instance.
        self.color = color
        self.size = size
        self.brand = brand

    def change_channel(self, direction):
        """Print an action for changing to the next or previous channel."""
        # Translate the direction into a channel action.
        if direction == "up":
            print("Next Channel")
        elif direction == "down":
            print("Previous Channel")

    def change_volume(self, direction):
        """Print an action for increasing or decreasing the volume."""
        # Translate the direction into a volume action.
        if direction == "up":
            print("Volume Increased")
        elif direction == "down":
            print("Volume Decreased")


if __name__ == "__main__":
    # Create a remote and display its properties.
    tv_remote = TVRemote("Black", "Large", "Samsung")
    print(tv_remote.color)
    print(tv_remote.size)
    print(tv_remote.brand)

    # Demonstrate channel and volume controls.
    tv_remote.change_channel("up")
    tv_remote.change_volume("down")
