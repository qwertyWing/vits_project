from pathlib import Path

dir_a = Path("/data/TTS_data/남성/라벨링데이터")
dir_b = Path("/data/TTS_data/남성/음성데이터_22050")

def normalize_stem(name):
    # 필요하면 수정
    return name.replace("_label", "")

missing_wav = []
missing_json = []
matched = []

# json 기준으로 wav 찾기
for json_path in dir_a.rglob("*.json"):
    rel = json_path.relative_to(dir_a)  # 공통 하위 경로

    stem = normalize_stem(json_path.stem)
    
    wav_path = dir_b / rel.parent / (stem + ".wav")

    if wav_path.exists():
        matched.append((json_path, wav_path))
    else:
        missing_wav.append((json_path, wav_path))

# wav 기준으로 json 찾기
for wav_path in dir_b.rglob("*.wav"):
    rel = wav_path.relative_to(dir_b)

    stem = wav_path.stem
    json_name = stem + ".json"  # 필요하면 _label 붙이기

    json_path = dir_a / rel.parent / json_name

    if not json_path.exists():
        missing_json.append((wav_path, json_path))

print("매칭:", len(matched))
print("json 있는데 wav 없음:", len(missing_wav))
print("wav 있는데 json 없음:", len(missing_json))

print("\njson 있는데 wav 없는 샘플")
for j, w in missing_wav[:10]:
    print("JSON:", j)
    print("WAV :", w)
    print()

print("\nwav 있는데 json 없는 샘플")
for w, j in missing_json[:10]:
    print("WAV :", w)
    print("JSON:", j)
    print()