from django.db import models

class FlightAssignment(models.Model):
    """
    Represents the final generated flight assignment (roster).
    Stores the processed and final version of data retrieved from APIs.
    """
    flight_number = models.CharField(max_length=10)
    flight_date = models.DateTimeField(auto_now_add=True)
    is_finalized = models.BooleanField(default=False)

    def __str__(self):
        return f"FlightAssignment for {self.flight_number} - {self.flight_date.strftime('%Y-%m-%d')}"

class RosterPassenger(models.Model):
    """
    Passengers included in the FlightAssignment.
    Important: Data is copied here from the API because we perform the seat assignments locally.
    """
    roster = models.ForeignKey(FlightAssignment, on_delete=models.CASCADE, related_name='passengers')
    original_passenger_id = models.IntegerField()
    name = models.CharField(max_length=100)
    seat_number = models.CharField(max_length=10)
    is_infant = models.BooleanField(default=False)

    related_passenger = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.name} - {self.seat_number}"

class CrewAssignment(models.Model):
    """
    Crew members assigned to the FlightAssignment (Pilots and Cabin Crew).
    """
    CREW_TYPE_CHOICES = (
        ('PILOT', 'Pilot'),
        ('CABIN', 'Cabin Crew'),
    )

    roster = models.ForeignKey(FlightAssignment, on_delete=models.CASCADE, related_name='crew_members')
    original_id = models.IntegerField()
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)
    crew_type = models.CharField(max_length=10, choices=CREW_TYPE_CHOICES)

    assigned_seat = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.role})"
