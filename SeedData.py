# Initial Database Seeding Script For HabotConnect System Prototype
import os
import django
from datetime import timedelta
from django.utils import timezone

# Set Default Django Settings Path Environment Variable
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HabotServer.Settings')
django.setup()

from LsaApp.Models import Skill, Parent, LsaProfile, BookingRequest, Payment

# Entry Point Function To Populate Database Fixture Records
def PopulateSampleDatabaseData():
    print("Populating Sample Database Data Records...")

    # Clear Existing Records From Relational Database
    Payment.objects.all().delete()
    BookingRequest.objects.all().delete()
    LsaProfile.objects.all().delete()
    Parent.objects.all().delete()
    Skill.objects.all().delete()

    # Create Skill Entities
    autism = Skill.objects.create(
        name="Autism Support",
        description="Specialized Behavioural And Sensory Support For Autistic Children"
    )
    dyslexia = Skill.objects.create(
        name="Dyslexia Assistance",
        description="Phonetics, Multi-Sensory Reading, And Comprehension Guidance"
    )
    adhd = Skill.objects.create(
        name="ADHD Coaching",
        description="Focus Optimization, Time Management, And Executive Function Building"
    )
    speech = Skill.objects.create(
        name="Speech Therapy",
        description="Articulation, Communication Exercises, And Language Skill Support"
    )

    # Create Parent Profile Accounts
    parent_1 = Parent.objects.create(
        name="Sarah Jenkins",
        email="sarah.jenkins@example.com",
        phone="+1-555-0101"
    )
    parent_2 = Parent.objects.create(
        name="David Miller",
        email="david.miller@example.com",
        phone="+1-555-0102"
    )

    # Create Learning Support Assistant Profiles
    lsa_1 = LsaProfile.objects.create(
        name="Alexander Wright",
        bio="Certified Special Needs Specialist With 7+ Years Experience In Autism Spectrum Care",
        hourly_rate=45.00,
        is_available=True
    )
    lsa_1.skills.add(autism, adhd)

    lsa_2 = LsaProfile.objects.create(
        name="Emily Watson",
        bio="Licensed Pediatric Behavioral Assistant Focusing On Dyslexia And Reading Comprehension",
        hourly_rate=50.00,
        is_available=True
    )
    lsa_2.skills.add(dyslexia, speech)

    lsa_3 = LsaProfile.objects.create(
        name="Marcus Vance",
        bio="Special Education Assistant Expert In Executive Functioning Support And ADHD Coaching",
        hourly_rate=40.00,
        is_available=True
    )
    lsa_3.skills.add(adhd, autism, dyslexia)

    # Create Initial Booking Request Session
    now = timezone.now() + timedelta(days=2)
    start_time = now.replace(hour=9, minute=0, second=0, microsecond=0)
    end_time = start_time + timedelta(hours=2)

    booking = BookingRequest.objects.create(
        parent=parent_1,
        lsa=lsa_1,
        start_time=start_time,
        end_time=end_time,
        status=BookingRequest.STATUS_CONFIRMED
    )

    Payment.objects.create(
        booking=booking,
        amount=90.00,
        status=Payment.STATUS_SUCCESS,
        transaction_id="TXN-INITIAL-DEMO-001"
    )

    print("Database Population Completed Successfully!")

if __name__ == '__main__':
    PopulateSampleDatabaseData()
