"""Sample accounts and messages for the isolated classroom demo."""
import secrets
import time


DEMO_ACCOUNTS = {'demo_quat': 'Қуат', 'demo_nurmuhamed': 'Нұрмухамед'}


def seed_demo(store, password):
    ids = {}
    for username, name in DEMO_ACCOUNTS.items():
        account = store.register({'username': username, 'name': name, 'password': password})
        ids[username] = account['user']['id']

    quat, nurmuhamed = ids['demo_quat'], ids['demo_nurmuhamed']
    messages = (
        (nurmuhamed, quat, 'Сәлем! Ертең презентацияны бірге қайталап шығайық.', 28),
        (quat, nurmuhamed, 'Келістік. Сызбаларды дайындап қоямын.', 27),
        (nurmuhamed, quat, 'Қолың босағанда есептің соңғы нұсқасын қарап шықшы.', 4),
        (quat, nurmuhamed, 'Макетті тексеріп шықтым. Чаттағы іздеу жұмыс істейді.', 1.5),
        (nurmuhamed, quat, 'Шұғыл көмек керек, дереу хабарлас! Қорғау басталғалы жатыр.', 0.02),
    )
    now = time.time()
    timestamps = []
    for sender, recipient, body, hours in messages:
        message = store.send(sender, {
            'recipient': recipient, 'body': body, 'nonce': secrets.token_urlsafe(18),
        })
        timestamps.append((now - hours * 3600, message['id']))

    with store.connect() as db:
        db.executemany('UPDATE messages SET sent=? WHERE id=?', timestamps)
        db.execute('DELETE FROM sessions')
