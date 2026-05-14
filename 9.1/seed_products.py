from sqlalchemy.orm import Session

from database import SessionLocal
from models import Product


def seed_products() -> None:
    db: Session = SessionLocal()
    try:
        if db.query(Product).count() == 0:
            db.add_all(
                [
                    Product(
                        title="Keyboard",
                        price=3500.0,
                        count=10,
                        description="Mechanical keyboard",
                    ),
                    Product(
                        title="Mouse",
                        price=1800.0,
                        count=25,
                        description="Wireless mouse",
                    ),
                ]
            )
            db.commit()
            print("Two products added.")
        else:
            print("Products already exist.")
    finally:
        db.close()


if __name__ == "__main__":
    seed_products()
