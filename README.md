# 같이써도돼?

생활화학제품 조합 안전검사 AI 데모용 Streamlit 시제품입니다.

사용자가 오늘 사용할 생활화학제품을 1~5개 선택하고 생활유형 정보를 입력하면, 코드 내부의 더미 제품 데이터와 사전 정의된 룰 매트릭스만으로 RED / YELLOW / GREEN 위험도를 보여줍니다.

## 실행 방법

```bash
pip install -r requirements.txt
streamlit run app.py
```

브라우저에서 Streamlit이 안내하는 로컬 주소를 열어 사용합니다.

## 더미 데이터 설명

제품 데이터는 `app.py` 내부의 `PRODUCTS` 객체에 내장되어 있습니다.

- 유한락스: 염소계 표백제, `CHLORINE_BASED`, `ALKALINE`, `VENTILATION_REQUIRED`
- 강력 변기세제: 산성 세정제, `ACIDIC`, `VENTILATION_REQUIRED`
- 배수구 클리너: 강알칼리성 세정제, `STRONG_ALKALINE`, `SKIN_EYE_IRRITANT`
- 곰팡이 제거제: 염소계 세정제, `CHLORINE_BASED`, `VENTILATION_REQUIRED`
- 살충제: 에어로졸 살충제, `AEROSOL`, `INSECTICIDE`, `PET_CAUTION`
- 유리 세정제: 일반 세정제, `GENERAL_CLEANER`
- 주방 세정제: 일반 주방 세정제, `GENERAL_CLEANER`, `SKIN_EYE_IRRITANT`
- 에어로졸 방향제: 에어로졸 방향제, `AEROSOL`, `PET_CAUTION`

## 위험판정 주의문

이 앱은 실제 화학 안전 판단을 대체하지 않습니다.

위험도 판정은 LLM 추론, 외부 API, 초록누리 연동, 실제 MSDS 조회를 사용하지 않습니다. 데모용으로 정의된 더미 제품 태그와 룰 기반 조건만 사용합니다. 실제 제품 사용 전에는 반드시 제품 라벨과 제조사 안내를 확인해야 합니다.

## 룰 기반 판정 방식

우선순위는 RED > YELLOW > GREEN입니다.

- RED: 선택 제품 전체 태그에 `CHLORINE_BASED`와 `ACIDIC`가 동시에 있으면 절대 혼용 금지로 판정합니다.
- YELLOW: `AEROSOL`, `INSECTICIDE`, `PET_CAUTION`, `STRONG_ALKALINE`, `SKIN_EYE_IRRITANT` 중 하나라도 있으면 환기와 보관 주의로 판정합니다.
- GREEN: RED와 YELLOW 조건이 모두 없으면 기본 주의사항을 지키면 사용 가능으로 판정합니다.

## 테스트 시나리오

1. RED 테스트
   - 선택 제품: 유한락스 + 강력 변기세제
   - 기대 결과: RED

2. YELLOW 테스트
   - 선택 제품: 살충제
   - 반려동물 있음
   - 기대 결과: YELLOW

3. GREEN 테스트
   - 선택 제품: 유리 세정제
   - 기대 결과: GREEN

표준 라이브러리 테스트 실행:

```bash
python -m unittest test_rules.py -v
```

## NVIDIA 페르소나 활용 설명

결과 화면 하단에는 `100만 합성 국민 안전 안내문 내구성 테스트` 카드가 표시됩니다.

이 카드는 NVIDIA Nemotron-Personas-Korea와 같은 한국형 합성 페르소나 데이터를 화학 위험 판정이 아니라 안내문 이해도 검증에 활용한다는 컨셉을 설명합니다.

## 향후 확장 계획

- 초록누리 제품정보 연동
- 라벨 OCR 고도화
- MSDS 참고 데이터 연계
- NVIDIA 페르소나 기반 안내문 A/B 테스트
- TTS 및 다국어 안내
