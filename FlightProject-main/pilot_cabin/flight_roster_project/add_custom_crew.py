import os
import django
from datetime import date, timedelta
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'flight_roster.settings')
django.setup()

from crew_app.models import Pilot, CabinAttendant, VehicleType, Language, PilotSeniorityLevel, AttendantType, Gender

def run():
    print("Adding Legendary Turkish Pilots and Foreign Pilots...")

    # Make sure we have a vehicle
    vehicle = VehicleType.objects.first()
    if not vehicle:
        vehicle = VehicleType.objects.create(
            code='B777', name='Boeing 777', total_seats=396,
            business_seats=42, economy_seats=354, min_pilots=2,
            max_pilots=4, min_cabin_crew=10, max_cabin_crew=16,
            standard_menu='Standard Menu'
        )
    
    # Make sure we have some languages
    lang_en, _ = Language.objects.get_or_create(code='ENG', defaults={'name':'English'})
    lang_tr, _ = Language.objects.get_or_create(code='TUR', defaults={'name':'Turkish'})
    
    pilots_data = [
        # Legendary Turkish Pilots
        ("Vecihi", "Hürkuş", 45, Gender.MALE, "Turkey", PilotSeniorityLevel.SENIOR, 15000, "VCH-1925"),
        ("Sabiha", "Gökçen", 32, Gender.FEMALE, "Turkey", PilotSeniorityLevel.SENIOR, 12000, "SBH-1936"),
        ("Cengiz", "Topel", 30, Gender.MALE, "Turkey", PilotSeniorityLevel.SENIOR, 10000, "CNG-1964"),
        ("Ahmet", "Ali Çelikten", 40, Gender.MALE, "Turkey", PilotSeniorityLevel.SENIOR, 11000, "AHM-1916"),
        
        # Foreign Legendary/Modern Pilots
        ("Amelia", "Earhart", 39, Gender.FEMALE, "USA", PilotSeniorityLevel.SENIOR, 14000, "AML-1932"),
        ("Charles", "Lindbergh", 35, Gender.MALE, "USA", PilotSeniorityLevel.SENIOR, 13000, "CHL-1927"),
        ("Chesley", "Sullenberger", 58, Gender.MALE, "USA", PilotSeniorityLevel.SENIOR, 15000, "SULLY-2009"),
        ("Bessie", "Coleman", 34, Gender.FEMALE, "USA", PilotSeniorityLevel.SENIOR, 8000, "BSS-1921"),
        
        # Some generic foreign pilots
        ("Jean-Luc", "Picard", 50, Gender.MALE, "France", PilotSeniorityLevel.SENIOR, 14000, "JLP-1701"),
        ("Han", "Solo", 40, Gender.MALE, "Corellia", PilotSeniorityLevel.SENIOR, 20000, "HS-MFLCN"),
        ("Kara", "Thrace", 28, Gender.FEMALE, "Caprica", PilotSeniorityLevel.JUNIOR, 6000, "STRB-01"),
    ]

    added_pilots = 0
    for fname, lname, age, gender, nat, sen, ran, lic in pilots_data:
        if not Pilot.objects.filter(license_number=lic).exists():
            p = Pilot.objects.create(
                first_name=fname,
                last_name=lname,
                age=age,
                gender=gender,
                nationality=nat,
                seniority_level=sen,
                vehicle_type=vehicle,
                allowed_range=ran,
                license_number=lic,
                medical_expiry=date.today() + timedelta(days=365),
                type_rating_expiry=date.today() + timedelta(days=365)
            )
            p.known_languages.add(lang_en, lang_tr)
            added_pilots += 1

    cabin_data = [
        ("Nezahat", "Onbaşı", 25, Gender.FEMALE, "Turkey", AttendantType.CHIEF, "NZH-001"),
        ("Florence", "Nightingale", 30, Gender.FEMALE, "UK", AttendantType.CHIEF, "FLR-002"),
        ("Ellen", "Church", 26, Gender.FEMALE, "USA", AttendantType.CHIEF, "ELN-003"),
        ("Heinrich", "Kubis", 28, Gender.MALE, "Germany", AttendantType.CHIEF, "HNR-004"),
        ("Sarah", "Connor", 33, Gender.FEMALE, "USA", AttendantType.REGULAR, "SRH-005"),
        ("Arthur", "Dent", 42, Gender.MALE, "UK", AttendantType.REGULAR, "ART-042"),
    ]

    added_cabin = 0
    for fname, lname, age, gender, nat, atype, emp in cabin_data:
        if not CabinAttendant.objects.filter(employee_number=emp).exists():
            c = CabinAttendant.objects.create(
                first_name=fname,
                last_name=lname,
                age=age,
                gender=gender,
                nationality=nat,
                attendant_type=atype,
                employee_number=emp,
                cabin_crew_license_expiry=date.today() + timedelta(days=365),
                safety_training_expiry=date.today() + timedelta(days=365)
            )
            c.allowed_vehicle_types.add(vehicle)
            c.known_languages.add(lang_en)
            added_cabin += 1

    print(f"Success! Added {added_pilots} new pilots and {added_cabin} new cabin crew members.")

if __name__ == '__main__':
    run()
