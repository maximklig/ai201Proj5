from datetime import datetime, timedelta, timezone
from app import create_app, db
from models import User, ListeningEvent, Song, friendships
from services.feed_service import get_friends_listening_now

app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"})

with app.app_context():
    db.create_all()
    nova = User(username="nova", email="nova@test.com")
    darius = User(username="darius", email="darius@test.com")
    db.session.add_all([nova, darius])
    db.session.flush()
    db.session.execute(friendships.insert().values(user_id=nova.id, friend_id=darius.id))
    db.session.execute(friendships.insert().values(user_id=darius.id, friend_id=nova.id))
    song = Song(title="Test Song", artist="Test Artist", shared_by=nova.id)
    db.session.add(song)
    db.session.flush()
    yesterday = datetime.now(timezone.utc) - timedelta(days=1)
    old_event = ListeningEvent(user_id=darius.id, song_id=song.id, listened_at=yesterday.replace(hour=23, minute=0))
    db.session.add(old_event)
    db.session.commit()
    feed = get_friends_listening_now(nova.id)
    print([f["friend"]["username"] for f in feed])