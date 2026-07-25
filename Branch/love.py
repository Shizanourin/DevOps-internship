def love_message(name: str, times: int = 1) -> str:
    """Return a message describing love for the given name."""
    return "\n".join([f"I love {name} more than words can say!" for _ in range(times)])

if __name__ == "__main__":
    print(love_message("Shiza", 67))
