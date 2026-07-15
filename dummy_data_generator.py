"""
PoC4. Dummy 데이터 생성 Tool

시료(Sample)와 주문(Order) 더미 데이터를 생성해 JSON 파일(db/samples.json, db/orders.json)에 저장한다.
연결된 DB가 없으므로 JSON 파일을 DB 대신 사용한다.
"""
import argparse
import json
import random
from pathlib import Path

DB_DIR = Path(__file__).parent / "db"
SAMPLES_FILE = DB_DIR / "samples.json"
ORDERS_FILE = DB_DIR / "orders.json"

ORDER_STATUSES = ["RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE"]

SAMPLE_NAME_POOL = [
    "혈액 샘플", "소변 샘플", "타액 샘플", "조직 샘플", "혈청 샘플",
    "DNA 샘플", "RNA 샘플", "세포 배양액", "골수 샘플", "모발 샘플",
]

CUSTOMER_NAME_POOL = [
    "김철수", "이영희", "박민수", "정지훈", "최수진",
    "강동원", "윤서연", "장미란", "한지민", "오세훈",
]


def load_json(path: Path):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return []


def save_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def generate_samples(count: int, start_id: int):
    samples = []
    for i in range(count):
        sample_id = start_id + i
        samples.append({
            "sample_id": sample_id,
            "name": random.choice(SAMPLE_NAME_POOL),
            "avg_production_time_min": random.randint(10, 300),
            "yield_rate": round(random.uniform(0.5, 1.0), 2),
            "stock_quantity": random.randint(0, 100),
        })
    return samples


def generate_orders(count: int, start_id: int, samples: list):
    if not samples:
        raise ValueError("주문을 생성하려면 최소 1개의 시료가 필요합니다.")
    orders = []
    for i in range(count):
        order_id = start_id + i
        sample = random.choice(samples)
        orders.append({
            "order_id": order_id,
            "sample_id": sample["sample_id"],
            "customer_name": random.choice(CUSTOMER_NAME_POOL),
            "quantity": random.randint(1, 50),
            "status": random.choice(ORDER_STATUSES),
        })
    return orders


def main():
    parser = argparse.ArgumentParser(description="Dummy 데이터 생성 Tool (시료/주문)")
    parser.add_argument("--samples", type=int, default=10, help="생성할 시료 개수 (기본 10)")
    parser.add_argument("--orders", type=int, default=20, help="생성할 주문 개수 (기본 20)")
    parser.add_argument("--reset", action="store_true", help="기존 JSON 데이터를 초기화 후 생성")
    args = parser.parse_args()

    existing_samples = [] if args.reset else load_json(SAMPLES_FILE)
    existing_orders = [] if args.reset else load_json(ORDERS_FILE)

    next_sample_id = max((s["sample_id"] for s in existing_samples), default=0) + 1
    next_order_id = max((o["order_id"] for o in existing_orders), default=0) + 1

    new_samples = generate_samples(args.samples, next_sample_id)
    all_samples = existing_samples + new_samples

    new_orders = generate_orders(args.orders, next_order_id, all_samples)
    all_orders = existing_orders + new_orders

    save_json(SAMPLES_FILE, all_samples)
    save_json(ORDERS_FILE, all_orders)

    print(f"시료 {len(new_samples)}건 생성 (총 {len(all_samples)}건) -> {SAMPLES_FILE}")
    print(f"주문 {len(new_orders)}건 생성 (총 {len(all_orders)}건) -> {ORDERS_FILE}")


if __name__ == "__main__":
    main()
