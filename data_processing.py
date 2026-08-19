import os
import json
from tqdm import tqdm  # 진행률 표시용

# 경로 설정
json_dir = "/workspace/data_train_4000/train/json"
wav_dir = "/workspace/vits/data/wav_22050/train/"
output_path = "/workspace/vits/data/wav_22050/train_list.txt"

lines = []

# 전체 json 파일 경로 수집 (진행률 바를 위해 먼저 리스트업)
json_files = []
for foldername in os.listdir(json_dir):
    datafolder = os.path.join(json_dir, foldername)
    if not os.path.isdir(datafolder):
        continue
    for filename in os.listdir(datafolder):
        if filename.endswith(".json"):
            json_files.append(os.path.join(datafolder, filename))

# tqdm으로 진행 표시
for json_path in tqdm(json_files, desc="Processing JSON files"):
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        org_text = data.get("전사정보", {}).get("OrgLabelText", "").strip()
        wav_name = data.get("파일정보", {}).get("FileName")

        if not wav_name:
            wav_name = os.path.splitext(os.path.basename(json_path))[0] + ".wav"

        # 상위 폴더명 추출 (예: 0049_G1A2E7_JHJ)
        subfolder = os.path.basename(os.path.dirname(json_path))

        # 중간 폴더 포함한 wav 경로 생성
        wav_path = os.path.join(wav_dir, subfolder, wav_name)

        lines.append(f"{wav_path}|{org_text}")
    except Exception as e:
        print(f"Error parsing {json_path}: {e}")

# 결과 저장
with open(output_path, "w", encoding="utf-8") as out_f:
    out_f.write("\n".join(lines))

print(f"\n 변환 완료! 결과 파일: {output_path}")
print(f"총 {len(lines)}개 항목이 작성되었습니다.")

