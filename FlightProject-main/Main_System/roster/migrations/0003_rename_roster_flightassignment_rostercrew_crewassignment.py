from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('roster', '0002_rostercrew'),
    ]

    operations = [
        migrations.RenameModel(
            old_name='Roster',
            new_name='FlightAssignment',
        ),
        migrations.RenameModel(
            old_name='RosterCrew',
            new_name='CrewAssignment',
        ),
    ]
