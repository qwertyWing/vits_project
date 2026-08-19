import os
import shutil
from tqdm import tqdm

src_dir = "/data/TTS_data/여성/음성데이터"
dst_dir = "/data/TTS_data/여성/음성데이터_collect"

os.makedirs(dst_dir, exist_ok=True)

json_files = []

for root, dirs, files in os.walk(src_dir):
    for file in files:
        if file.lower().endswith(".json"):
            json_files.append(os.path.join(root, file))

print(f"총 {len(json_files)}개 json 파일 복사 시작")

for i, src_path in enumerate(tqdm(json_files)):
    filename = os.path.basename(src_path)
    
    # 중복 방지 (번호 붙이기)
    dst_path = os.path.join(dst_dir, f"{i}_{filename}")
    
    shutil.copy2(src_path, dst_path)

print("json 파일 평탄화 복사 완료!")