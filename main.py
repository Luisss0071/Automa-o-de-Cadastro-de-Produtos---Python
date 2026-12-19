import csv

from automation import open_system_link, log_in, register_product
from config import CSV_FILE_PATH, APP_EMAIL, APP_PASSWORD


def load_products() -> DictReader[str]:
    if not CSV_FILE_PATH.exists():
        raise FileNotFoundError(f"Arquivo dos produtos não encontrado: {CSV_FILE_PATH}")

    with CSV_FILE_PATH.open(encoding='utf-8', newline="") as csv_file:
        return list(csv.DictReader(csv_file))

def main() -> None:

    if not APP_EMAIL or not APP_PASSWORD:
        raise ValueError("Configure APP_EMAIL e APP_PASSWORD no arquivo .env")

    products = load_products()

    open_system_link()
    log_in()

    for product in products:
        register_product(product)

if __name__ == "__main__":
    main()