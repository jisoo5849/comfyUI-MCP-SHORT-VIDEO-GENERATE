# 팀원전달 자막 도구 사본

- 팀원전달 대본 v6 자료(`팀원전달_대본v6/팀원전달_자막/파일/`)의 도구를 키트 `output/elx_js/` 로 복사해 쓴 것의 사본입니다.
- 키트에서는 `burn_subs.py`·`whisper_align.py`·`read_map.json` 을 `output/elx_js/tools/`, `make_nosub_copy.py` 를 `output/elx_js/workflows/` 에 둡니다.
- 팀원 원본 파일은 고치지 않았습니다.

## burn_subs.py 에서 고친 곳 (2026-12-21)

- `--fontsdir`: 이 PC 의 Noto Sans KR 는 가변 글꼴뿐이라 libass 가 Black 굵기를 못 찾습니다.
  - 고정 Black 글꼴(`../make_black_font.py` 로 만듦)이 든 폴더를 받아 작업 폴더 `_fonts` 로 복사해 씁니다.
- 대사 대조(`norm`)에서 마침표를 무시합니다.
  - 컷 끝 마침표는 화면에 쓰지 않으므로, 보완본처럼 읽는 대사에 마침표가 있는 기획도 통과하게 했습니다.
