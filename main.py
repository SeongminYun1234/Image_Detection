import sys
import os

# 현재 파일 기준으로 모듈 경로 추가
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules import config
from modules import load_and_preprocess, generate_files_canny
from photo_booth.capture_ui import run_photo_booth


def main():
    print("심플 G-코드 변환기 (Canny Only) 시작")

    # 0️ 사진 촬영
    print("사진 촬영 단계 시작")
    captured_image_path = run_photo_booth()

    if captured_image_path is None:
        print("촬영이 취소되었거나 실패했습니다.")
        return

    print(f"촬영 완료: {captured_image_path}")

    # 1️ 출력 폴더 준비
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)

    # 2️ 이미지 전처리 (배경 제거 + 블러)
    img_blur = load_and_preprocess(captured_image_path)
    if img_blur is None:
        print("이미지 전처리 실패")
        return

    # 3️ Canny 기반 변환 및 저장
    nc_path = os.path.join(config.OUTPUT_DIR, config.OUTPUT_NC_FILENAME)
    svg_path = os.path.join(config.OUTPUT_DIR, config.OUTPUT_SVG_FILENAME)

    generate_files_canny(img_blur, nc_path, svg_path)

    print("\n 모든 작업 완료!")
    print(f"생성된 파일:")
    print(f"   - G-code: {nc_path}")
    print(f"   - SVG   : {svg_path}")


if __name__ == "__main__":
    main()
