# 작성 이유: 2단부터 9단까지 직관적이고 간결하게 구구단을 출력하는 스크립트 작성
# 변경 이유: 2단부터 9단까지 한 화면에서 옆으로(가로로) 나란히 출력되도록 포맷 수정

def print_multiplication_table(start_dan: int = 2, end_dan: int = 9) -> None:
    """2단부터 9단까지 구구단을 옆으로(가로로) 나란히 출력합니다.
    # 변경 이유: 한 눈에 볼 수 있도록 헤더와 곱셈 결과를 가로로 정렬하여 출력
    """
    # 1. 헤더 출력 (=== 2단 ===  === 3단 === ...)
    headers = [f"=== [ {dan}단 ] ===" for dan in range(start_dan, end_dan + 1)]
    print("\t".join(headers))

    # 2. 1부터 9까지 각 행별로 모든 단을 가로로 출력
    for i in range(1, 10):
        row = [f"{dan} x {i} = {dan * i:2d}" for dan in range(start_dan, end_dan + 1)]
        print("\t".join(row))


def main() -> None:
    """메인 실행 함수.
    # 변경 이유: 스크립트 직접 실행 시 가로 정렬 구구단을 구동하기 위함
    """
    print_multiplication_table()


if __name__ == "__main__":
    main()

