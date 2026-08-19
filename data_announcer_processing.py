import os
import json
from pathlib import Path
from tqdm import tqdm

# 경로 설정
json_dir = Path("/data/TTS_data/남성/라벨링데이터")
wav_dir = Path("/data/TTS_data/남성/음성데이터_22050")
output_path = "/data/TTS_data/남성/train_list.txt"

lines = []
missing_wav = []

# 모든 json 파일 수집
json_files = list(json_dir.rglob("*.json"))

for json_path in tqdm(json_files, desc="Processing JSON files"):
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # 텍스트 추출
        text = data.get("script", {}).get("text", "").strip()
        if not text:
            continue

        # 핵심: json_dir 기준 상대 경로 유지
        rel_path = json_path.relative_to(json_dir)

        # 확장자만 wav로 변경
        wav_path = wav_dir / rel_path.with_suffix(".wav")

        # wav 존재 확인
        if not wav_path.exists():
            missing_wav.append(str(wav_path))
            continue

        lines.append(f"{wav_path}|{text}")

    except Exception as e:
        print(f"Error parsing {json_path}: {e}")

# 결과 저장
with open(output_path, "w", encoding="utf-8") as out_f:
    out_f.write("\n".join(lines))

# missing 파일 로그도 같이 저장
missing_path = output_path.replace(".txt", "_missing_wav.txt")
with open(missing_path, "w", encoding="utf-8") as f:
    f.write("\n".join(missing_wav))

print("\n변환 완료")
print(f"결과 파일: {output_path}")
print(f"총 {len(lines)}개 항목")
print(f"wav 없는 항목: {len(missing_wav)}")
print(f"missing 리스트: {missing_path}")