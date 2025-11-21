from django.db import models

# ----------------------------------------
# SERVICE BOOKING MODEL
# ----------------------------------------
class ServiceRequest(models.Model):
    # Patient Information
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    cid = models.CharField(max_length=11)
    gender = models.CharField(max_length=10)
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=100, null=True, blank=True)

    # Service Details
    service = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()

    # Emergency Contact
    emergency_name = models.CharField(max_length=100)
    emergency_phone = models.CharField(max_length=20)

    class Meta:
        db_table = "service_request"

    def __str__(self):
        return self.name


# ----------------------------------------
# VOLUNTEER REGISTRATION MODEL
# ----------------------------------------
class VolunteerRequest(models.Model):
    # Personal Info
    name = models.CharField(max_length=100)
    cid = models.CharField(max_length=11)
    gender = models.CharField(max_length=10)
    dob = models.DateField()

    permanent_address = models.CharField(max_length=255)
    present_address = models.CharField(max_length=255)

    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=100, null=True, blank=True)

    # Case Study (Optional)
    case_title = models.CharField(max_length=255, null=True, blank=True)
    pub_date = models.DateField(null=True, blank=True)
    journal = models.CharField(max_length=255, null=True, blank=True)
    proof = models.CharField(max_length=255, null=True, blank=True)

    interests = models.TextField(null=True, blank=True)
    other_interest = models.CharField(max_length=255, null=True, blank=True)

    # Declaration
    signature = models.CharField(max_length=255)
    sign_date = models.DateField()

    class Meta:
        db_table = "volunteer_request"

    def __str__(self):
        return self.name
