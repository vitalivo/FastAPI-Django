from confluent_kafka import Producer, Consumer

producer = Producer({'bootstrap.servers': 'kafka:9092'})
producer.produce('user_registered', '{"test": "ping"}')
producer.flush()

consumer = Consumer({
    'bootstrap.servers': 'kafka:9092',
    'group.id': 'test-group',
    'auto.offset.reset': 'earliest'
})
consumer.subscribe(['user_registered'])

msg = consumer.poll(5.0)
if msg:
    print("Received:", msg.value().decode('utf-8'))
consumer.close()