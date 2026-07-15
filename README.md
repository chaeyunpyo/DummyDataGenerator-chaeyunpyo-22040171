# DummyDataGenerator

PoC4. Dummy 데이터 생성 Tool — 시료(Sample)와 주문(Order) 더미 데이터를 생성해 JSON 파일로 저장합니다.
연결된 DB가 없으므로 `db/samples.json`, `db/orders.json`을 DB 대신 사용합니다.

자세한 도메인 스펙은 [PoC4_DummyDataGenerator.md](PoC4_DummyDataGenerator.md) 참고.

## 요구 사항

- Python 3.x (외부 패키지 불필요, 표준 라이브러리만 사용)

## 사용법

```bash
python dummy_data_generator.py [--samples N] [--orders N] [--reset]
```

| 옵션 | 설명 | 기본값 |
|---|---|---|
| `--samples` | 생성할 시료 개수 | 10 |
| `--orders` | 생성할 주문 개수 | 20 |
| `--reset` | 기존 JSON 데이터를 초기화하고 새로 생성 | (지정 안 하면 기존 데이터에 추가) |

예시:

```bash
# 기본값으로 생성 (기존 데이터에 누적)
python dummy_data_generator.py

# 시료 5개, 주문 8개로 초기화하여 생성
python dummy_data_generator.py --samples 5 --orders 8 --reset
```

## 생성 데이터

**시료 (`db/samples.json`)**

| 필드 | 설명 |
|---|---|
| `sample_id` | 시료 ID |
| `name` | 시료 이름 |
| `avg_production_time_min` | 평균 생산시간(분) |
| `yield_rate` | 수율 (0.5 ~ 1.0) |
| `stock_quantity` | 현재 재고 수량 |

**주문 (`db/orders.json`)**

| 필드 | 설명 |
|---|---|
| `order_id` | 주문 ID |
| `sample_id` | 주문 대상 시료 ID |
| `customer_name` | 고객명 |
| `quantity` | 주문 수량 |
| `status` | 주문 상태 (`RESERVED`, `REJECTED`, `PRODUCING`, `CONFIRMED`, `RELEASE`) |

주문은 생성 시점에 존재하는 시료 중 하나를 무작위로 참조하며, 상태는 다섯 가지 값 중 무작위로 배정됩니다.
