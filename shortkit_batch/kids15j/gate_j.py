"""컷 목록(목소리 실측) 뒤 문턱: 완성 40~50초, 스토리(컷 1~7) 2/3 이상.

  python gate_j.py j01      # 통과 0, 못 넘으면 3 (kids15j/ready/k01.gate.json 에 숫자를 남김)

완성 길이 = 컷 합(cutlist.json total_cut_seconds) + 키트 꼬리 약 0.625초 + Elixir 카드 2초.
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PRE = Path(r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/preprod")
TAIL, CARD, TOTAL_MAX, FINAL_MIN, STORY_END = 0.625, 2.0, 47.3, 40.0, 7


def main() -> int:
    kid = sys.argv[1]
    try:
        d = json.loads((PRE / kid / "cutlist.json").read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"{kid} 컷 목록을 못 읽음: {e}")
        return 3
    secs = [c["cut_seconds"] for c in d["cuts"]]
    est = [c["no"] for c in d["cuts"] if (c.get("speech") or {}).get("source") != "tts"]
    tot = round(sum(secs), 3)
    story = round(sum(secs[:STORY_END]), 3)
    final = round(tot + TAIL + CARD, 3)
    ok = not est and tot <= TOTAL_MAX and final >= FINAL_MIN and story >= final * 2 / 3
    out = {"total": tot, "story": story, "final_est": final, "ratio": round(story / final, 3), "secs": secs,
           "speech": [(c.get("speech") or {}).get("sec") for c in d["cuts"]], "not_measured": est, "ok": ok}
    (HERE / "ready").mkdir(exist_ok=True)
    (HERE / "ready" / f"{kid}.gate.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    why = [] if ok else ([f"실측 안 된 컷 {est}"] if est else []) + (["컷 합 47.3초 넘음"] if tot > TOTAL_MAX else []) + \
        (["완성 40초 미만"] if final < FINAL_MIN else []) + (["스토리 2/3 미만"] if story < final * 2 / 3 else [])
    print(f"{kid} 컷 합 {tot}초, 스토리 {story}초, 완성 어림 {final}초, 비율 {out['ratio']} → {'통과' if ok else '못 넘음: ' + ', '.join(why)}")
    return 0 if ok else 3


if __name__ == "__main__":
    sys.exit(main())
