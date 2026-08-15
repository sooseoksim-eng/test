# 작성 이유: 2단부터 9단까지 직관적이고 간결하게 구구단을 출력하는 스크립트 작성
# 변경 이유: 간단하고 명확한 함수 구조로 가독성과 재사용성을 극대화함

def print_multiplication_table(start_dan: int = 2, end_dan: int = 9) -> None:
    """2단부터 9단까지 구구단을 직관적으로 출력합니다.
    # 변경 이유: 단별 구분이 용이하도록 2단부터 9단까지 깔끔하게 포맷팅하여 출력
    """
    for dan in range(start_dan, end_dan + 1):
        print(f"=== [ {dan}단 ] ===")
        for i in range(1, 10):
            # 변경 이유: 고정 폭 정렬로 곱셈 결과의 가독성을 높임
            print(f"{dan} x {i} = {dan * i:2d}")
        print()  # 변경 이유: 단과 단 사이를 빈 줄로 구분함


def main() -> None:
    """메인 실행 함수.
    # 변경 이유: 스크립트 직접 실행 시 기본 2~9단 구구단을 구동하기 위함
    """
    print_multiplication_table()


if __name__ == "__main__":
    main()
