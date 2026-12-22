import datetime

from django.db import migrations

# CSVの誤記で「第25回ミニコンサート」（2001年）に混ざっていた、2014年（第37回）の曲
SONGS_2014 = [
    "摘草",
    "夏の曲",
    "さらし風手事",
    "Blue　Legend　碧の伝説",
    "飛天",
    "冬の曲",
    "沙羅",
    "星涼之賦",
]


def move_records(apps, schema_editor):
    Concert = apps.get_model("concerts", "Concert")
    ConcertRecord = apps.get_model("concerts", "ConcertRecord")

    records = ConcertRecord.objects.filter(
        concert__name="第25回ミニコンサート",
        concert__year=2001,
        score__name__in=SONGS_2014,
    )
    # まだ何も取り込んでいないDBでは、することがない
    if not records.exists():
        return

    concert, created = Concert.objects.get_or_create(
        name="第37回ミニコンサート",
        date=datetime.date(2014, 5, 10),
        defaults={
            "year": 2014,
            "place": "奈良女子大学講堂",
            "category": "ミニコンサート",
        },
    )
    for record in list(records):
        # 先にimport_dataを実行していた場合の重複を防ぐ（元の記録のほうを残す）
        ConcertRecord.objects.filter(concert=concert, score=record.score).delete()
        record.concert = concert
        record.save()


class Migration(migrations.Migration):

    dependencies = [
        ("concerts", "0006_alter_concert_name_concert_unique_concert_name_date"),
    ]

    operations = [
        migrations.RunPython(move_records, migrations.RunPython.noop),
    ]
