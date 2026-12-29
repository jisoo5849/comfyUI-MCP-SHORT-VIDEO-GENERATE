"""허브 Wan 사본에서 생성 시간을 줄인 경량판을 만든다 (2026-12-14 사용자 "노드를 경량화해서 생성 시간 단축").

  <python> -X utf8 build_lite_api.py
  → 키트 workflows/shorts_kit_api_hub_lite.json (원본 shorts_kit_api.json·허브 사본 shorts_kit_api_hub.json 은 그대로)

바꾸는 것 (값만, 노드·선은 그대로):
- 컷 24개의 첫 장면 그림(Qwen-Image 2512) 'Enable 4 Steps LoRA?' 를 false → true.
  꺼져 있으면 50스텝·CFG 4(스텝마다 두 번 계산 = 100번), 켜면 Lightning 4스텝 LoRA·CFG 1(4번).
  LoRA 파일(Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors)은 키트 필수 모델 17개에 이미 들어 있어 새로 받을 것이 없다.
  스위치는 원래 워크플로 안에 있던 것이라 선을 바꾸지 않는다.
주의: CFG 1 에서는 부정 프롬프트(text, letters, watermark …)가 효과가 없다. 그림에 엉뚱한 글자가 찍히는지 1컷 시험에서 본다.
영상(Wan 2.2)은 이미 4스텝 LoRA(2+2스텝)라 그대로 둔다. 해상도·fps·목소리·배경음도 그대로 둔다.
"""
import json
import sys
from pathlib import Path

KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
SRC = KIT / "workflows" / "shorts_kit_api_hub.json"
DST = KIT / "workflows" / "shorts_kit_api_hub_lite.json"


def main() -> int:
    wf = json.loads(SRC.read_text(encoding="utf-8"))
    changed = []
    for nid, v in wf.items():
        if v.get("class_type") == "PrimitiveBoolean" and v.get("_meta", {}).get("title") == "Enable 4 Steps LoRA?":
            # Qwen 첫 장면 서브그래프(…:330:229)만. Wan 쪽은 제목이 'Enable 4steps LoRA?' 이고 이미 true
            if v["inputs"].get("value") is not True:
                v["inputs"]["value"] = True
                changed.append(nid)
    if len(changed) != 24:
        print(f"멈춤: 바꾼 스위치가 {len(changed)}개(24개여야 함) — 원본 구조가 예상과 다름", file=sys.stderr)
        return 1
    DST.write_text(json.dumps(wf, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"저장: {DST} (Qwen 4스텝 스위치 {len(changed)}개 켬: {changed[0]} … {changed[-1]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
