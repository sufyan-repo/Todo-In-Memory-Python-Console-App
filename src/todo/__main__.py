from src.todo.storage import InMemoryStorage
from src.todo.core import TodoLibrary
from src.todo import cli

def main():
    storage = InMemoryStorage()
    library = TodoLibrary(storage)
    cli.main(library)

if __name__ == "__main__":
    main()
