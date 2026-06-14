from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('crew_app', '0001_initial'),
    ]

    operations = [
        # Remove old indexes that referenced is_active
        migrations.RemoveIndex(
            model_name='pilot',
            name='pilots_seniori_d16d75_idx',
        ),
        migrations.RemoveIndex(
            model_name='pilot',
            name='pilots_vehicle_66f511_idx',
        ),
        migrations.RemoveIndex(
            model_name='cabinattendant',
            name='cabin_atten_attenda_3deb07_idx',
        ),

        # Remove is_active BooleanFields
        migrations.RemoveField(
            model_name='pilot',
            name='is_active',
        ),
        migrations.RemoveField(
            model_name='cabinattendant',
            name='is_active',
        ),

        # Add expiry date fields to Pilot
        migrations.AddField(
            model_name='pilot',
            name='medical_expiry',
            field=models.DateField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='pilot',
            name='type_rating_expiry',
            field=models.DateField(blank=True, null=True),
        ),

        # Add expiry date fields to CabinAttendant
        migrations.AddField(
            model_name='cabinattendant',
            name='cabin_crew_license_expiry',
            field=models.DateField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='cabinattendant',
            name='safety_training_expiry',
            field=models.DateField(blank=True, null=True),
        ),

        # Add new indexes (without is_active)
        migrations.AddIndex(
            model_name='pilot',
            index=models.Index(fields=['seniority_level'], name='pilots_seniority_idx'),
        ),
        migrations.AddIndex(
            model_name='pilot',
            index=models.Index(fields=['vehicle_type'], name='pilots_vehicle_idx'),
        ),
        migrations.AddIndex(
            model_name='cabinattendant',
            index=models.Index(fields=['attendant_type'], name='cabin_attendant_type_idx'),
        ),
    ]
