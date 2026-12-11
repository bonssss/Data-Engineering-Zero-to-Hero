# orders_stream.py: produce ShopKart orders to Kafka, then read them back as a consumer group.
# Start Kafka first:  docker run -d --name kafka -p 9092:9092 apache/kafka:4.3.1
# Then:  python orders_stream.py produce   (in one terminal)
#        python orders_stream.py consume   (in two more terminals: watch the partitions split)
import csv, json, sys
from confluent_kafka import Consumer, Producer
from confluent_kafka.admin import AdminClient, NewTopic

BROKER, TOPIC = "localhost:9092", "orders"


def create_topic():
    admin = AdminClient({"bootstrap.servers": BROKER})
    if TOPIC not in admin.list_topics(timeout=10).topics:
        admin.create_topics([NewTopic(TOPIC, num_partitions=3, replication_factor=1)])["orders"].result()
        print("created topic 'orders' with 3 partitions")


def produce():
    create_topic()
    p = Producer({"bootstrap.servers": BROKER, "acks": "all"})
    with open("data/orders/orders_2026-11-29.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        # The key decides the partition: all orders of one customer stay in order on one partition
        p.produce(TOPIC, key=r["customer_id"], value=json.dumps(r))
    p.flush()
    print(f"produced {len(rows)} orders")


def consume(max_idle=15):  # stop after 15 quiet seconds (joining a group takes a few)
    c = Consumer({"bootstrap.servers": BROKER, "group.id": "revenue-counter", "auto.offset.reset": "earliest"})
    c.subscribe([TOPIC])
    seen, revenue, idle, parts = 0, 0.0, 0, set()
    while idle < max_idle:
        msg = c.poll(1.0)
        if msg is None:
            idle += 1
            continue
        idle = 0
        order = json.loads(msg.value())
        seen += 1
        parts.add(msg.partition())
        if order["status"] == "DELIVERED":
            revenue += int(order["quantity"]) * float(order["unit_price"])
    c.close()  # commits offsets: run it again and it starts where it stopped
    print(f"read {seen} orders from partitions {sorted(parts)}, delivered revenue ₹{revenue:,.0f}")


if __name__ == "__main__":
    {"produce": produce, "consume": consume}[sys.argv[1] if len(sys.argv) > 1 else "produce"]()
