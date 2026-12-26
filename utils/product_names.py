"""설문에 나오는 라면 이름과 상품 목록의 이름을 이어 준다."""

# 설문 이름이 상품명 안에 그대로 들어 있지 않은 라면
SURVEY_TO_PRODUCT = {
    "불닭볶음면 (오리지널)": "[삼양] 불닭볶음면 5입",
    "너구리 (얼큰한맛)": "[농심] 얼큰한 너구리 5입",
}


def _plain(name: str) -> str:
    return name.replace("(", "").replace(")", "").replace(" ", "").lower()


def is_same_product(survey_name: str, product_name: str) -> bool:
    """설문에서 고른 라면이 이 상품인지 확인한다."""
    target = SURVEY_TO_PRODUCT.get(survey_name, survey_name)
    return _plain(target) in _plain(product_name)
