import os
import librosa
import soundfile as sf
from tqdm import tqdm

# 원본 / 저장 경로
# src_wav_dir = "/data/men/Training/SPK024"        # 48kHz
# dst_wav_dir = "/data/men/Training/SPK024_22050" # 22,050Hz

src_wav_dir = "/data/TTS_data/남성/음성데이터"
dst_wav_dir = "/data/TTS_data/남성/음성데이터_22050"
target_sr = 22050

wav_files = []

# 모든 하위 폴더까지 재귀적으로 탐색
for root, dirs, files in os.walk(src_wav_dir):
    for filename in files:
        if filename.lower().endswith(".wav"):
            full_path = os.path.join(root, filename)
            wav_files.append(full_path)

print(f"총 {len(wav_files)}개 wav 변환 시작")

# 변환
for src_path in tqdm(wav_files, desc="Converting wav files"):
    
    # 원본 구조 유지하면서 저장 경로 생성
    relative_path = os.path.relpath(src_path, src_wav_dir)
    dst_path = os.path.join(dst_wav_dir, relative_path)

    os.makedirs(os.path.dirname(dst_path), exist_ok=True)

    try:
        audio, sr = librosa.load(src_path, sr=target_sr)
        sf.write(dst_path, audio, target_sr)
    except Exception as e:
        print(f"변환 실패: {src_path} | {e}")

print("wav 22050Hz 변환 완료!")