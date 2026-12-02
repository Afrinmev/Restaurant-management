import logging

logging.basicConfig(
    filename="logs/error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


from domain.main_menu import main_menu


if __name__ == "__main__":

    try:
        main_menu()

    except Exception:
        logging.exception("Application Error")
        print("Something went wrong! Check error.log")