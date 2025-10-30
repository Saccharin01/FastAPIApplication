import json
from sqlalchemy.orm import sessionmaker
from app.database.database import engine, Base

from app.entity.product_entity import Product
from app.entity.registration_entity import Registration
from app.entity.asign_entity import Asign
from app.entity.priority_entity import Priority
from app.entity.vienna_entity import ViennaCode


# json 값이 falsy 로 평가되는 경우 None 으로 반환
def normalize(value):
    return None if not value else value

def init_db():

    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()

    with open("app/database/trademark_sample.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for item in data:

        # Product 테이블
        product = Product(
            product_name=normalize(item.get("productName")),
            product_name_eng=normalize(item.get("productNameEng")),
            application_number=normalize(item.get("applicationNumber")),
            application_date=normalize(item.get("applicationDate")),
            register_status=normalize(item.get("registerStatus")),
            publication_number=normalize(item.get("publicationNumber")),
            publication_date=normalize(item.get("publicationDate")),
        )
        session.add(product)
        session.flush()

        # Registration 테이블
        reg_nums = normalize(item.get("registrationNumber"))
        reg_dates = normalize(item.get("registrationDate"))

        if reg_nums:
            for num in reg_nums:
                session.add(
                    Registration(
                        product_id=product.id,
                        registration_number=normalize(num),
                        registration_date=None,
                        registration_pub_number=normalize(item.get("registrationPubNumber")),
                        registration_pub_date=normalize(item.get("registrationPubDate")),
                        international_reg_date=normalize(item.get("internationalRegDate")),
                        international_reg_numbers=normalize(item.get("internationalRegNumbers")),
                    )
                )

        if reg_dates:
            for date in reg_dates:
                session.add(
                    Registration(
                        product_id=product.id,
                        registration_number=None,
                        registration_date=normalize(date),
                        registration_pub_number=normalize(item.get("registrationPubNumber")),
                        registration_pub_date=normalize(item.get("registrationPubDate")),
                        international_reg_date=normalize(item.get("internationalRegDate")),
                        international_reg_numbers=normalize(item.get("internationalRegNumbers")),
                    )
                )

        # Asign 테이블 (type-based)
        main_codes = normalize(item.get("asignProductMainCodeList"))
        sub_codes = normalize(item.get("asignProductSubCodeList"))

        # main 타입 분기
        if main_codes:
            for code in main_codes:
                session.add(
                    Asign(product_id=product.id, code=normalize(code), type="main")
                )

        # sub 타입 분기
        if sub_codes:
            for code in sub_codes:
                session.add(
                    Asign(product_id=product.id, code=normalize(code), type="sub")
                )

        # Priority 테이블
        claim_nums = normalize(item.get("priorityClaimNumList"))
        claim_dates = normalize(item.get("priorityClaimDateList"))

        if claim_nums:
            for num in claim_nums:
                session.add(
                    Priority(product_id=product.id, claim_number=normalize(num), claim_date=None)
                )

        if claim_dates:
            for date in claim_dates:
                session.add(
                    Priority(product_id=product.id, claim_number=None, claim_date=normalize(date))
                )

        # ViennaCode 테이블
        vienna_codes = normalize(item.get("viennaCodeList"))
        if vienna_codes:
            for code in vienna_codes:
                session.add(ViennaCode(product_id=product.id, code=normalize(code)))

    session.commit()
    session.close()

    print("DB 초기화 완료: app/database/trademark.db")

if __name__ == "__main__":
    init_db()