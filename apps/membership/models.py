# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = True` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
import uuid
from django.db import models
from django.db import IntegrityError, transaction

from apps.global_setup.models import (
    Branch,
    Position,
    Department,
    Leadershiprole,
    Ministry,
    Educationlevel,
    Institution,
    Occupationtype,
)


class Member(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    member_ref = models.CharField(unique=True, max_length=30)
    system_reg_no = models.CharField(unique=True, max_length=50, blank=True, null=True)
    full_name = models.CharField(max_length=100)
    # middle_name = models.CharField(max_length=100, blank=True, null=True)
    # last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    date_of_birth = models.DateField(blank=True, null=True)
    country_of_birth = models.CharField(max_length=100, blank=True, null=True)
    region_of_birth = models.CharField(max_length=100, blank=True, null=True)
    district_of_birth = models.CharField(max_length=100, blank=True, null=True)
    marital_status_id = models.UUIDField(blank=True, null=True)
    num_child = models.IntegerField(blank=True, null=True)
    num_dependant = models.IntegerField(blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    date_of_salvation = models.DateField(blank=True, null=True)
    completed_growth_class = models.BooleanField(blank=True, null=True)
    growth_class_level = models.CharField(max_length=100, blank=True, null=True)
    water_baptised = models.BooleanField(blank=True, null=True)
    date_of_water_baptism = models.DateField(blank=True, null=True)
    holy_spirit_baptised = models.BooleanField(blank=True, null=True)

    @classmethod
    def _next_member_ref(cls):
        """
        Generate next member reference as MEM000001, MEM000002, ...
        """
        last = cls.objects.order_by("-member_ref").values_list("member_ref", flat=True).first()
        if not last:
            return "MEM000001"

        digits = "".join(ch for ch in str(last) if ch.isdigit())
        if digits:
            return f"MEM{int(digits) + 1:06d}"
        return "MEM000001"

    def save(self, *args, **kwargs):
        """
        Auto-generate member_ref when not provided.
        Retries on rare race conditions for unique member_ref collisions.
        """
        if self.member_ref:
            return super().save(*args, **kwargs)

        for _ in range(5):
            self.member_ref = self._next_member_ref()
            try:
                with transaction.atomic():
                    return super().save(*args, **kwargs)
            except IntegrityError:
                self.member_ref = None
                continue

        # Fallback (extremely unlikely path)
        self.member_ref = f"MEM{uuid.uuid4().hex[:6].upper()}"
        return super().save(*args, **kwargs)

    class Meta:
        managed = True
        db_table = 'member'


class MemberBranch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # member_ref = models.ForeignKey(Member, models.DO_NOTHING, db_column='member_ref', to_field='member_ref', related_name='memberbranch_member_ref_set')
    member = models.ForeignKey(Member, models.DO_NOTHING,db_column='member_id')
    member_ref = models.CharField(max_length=30)
    branch = models.ForeignKey(Branch, models.DO_NOTHING,db_column='branch_id')
    branch_ref = models.CharField(max_length=30)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    church_zone = models.CharField(max_length=50, blank=True, null=True)
    church_cell = models.CharField(max_length=50, blank=True, null=True)
    street_residence = models.CharField(max_length=100, blank=True, null=True)
    house_number = models.CharField(max_length=20, blank=True, null=True)
    residence_detail = models.TextField(blank=True, null=True)
    housing_status_id = models.UUIDField(blank=True, null=True)
    postal_address = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'member_branch'
        unique_together = (('member', 'branch'),)


class MemberBranchChurchPosition(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    member = models.ForeignKey(Member, models.DO_NOTHING,db_column='member_id')
    member_ref = models.CharField(max_length=30)
    branch = models.ForeignKey(Branch, models.DO_NOTHING,db_column='branch_id')
    branch_ref = models.CharField(max_length=30)
    position = models.ForeignKey(Position, models.DO_NOTHING,db_column='position_id')
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'member_branch_church_position'
        unique_together = (('member', 'branch', 'position', 'start_date'),)


class MemberBranchDepartmentLeadership(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    member = models.ForeignKey(Member, models.DO_NOTHING,db_column='member_id')
    member_ref = models.CharField(max_length=30)
    branch = models.ForeignKey(Branch, models.DO_NOTHING,db_column='branch_id')
    branch_ref = models.CharField(max_length=30)
    # member_ref = models.ForeignKey(Member, models.DO_NOTHING, db_column='member_ref', to_field='member_ref', related_name='memberbranchdepartmentleadership_member_ref_set')
    department = models.ForeignKey(Department, models.DO_NOTHING,db_column='department_id')
    department_ref = models.CharField(max_length=30)
    leadership_role = models.ForeignKey(Leadershiprole, models.DO_NOTHING,db_column='leadership_role_id')
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)
    vote_count = models.IntegerField(blank=True, null=True)
    appointed_by = models.CharField(max_length=150, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'member_branch_department_leadership'
        unique_together = (('branch', 'member', 'department', 'leadership_role', 'start_date'),)


class MemberBranchMinistry(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    member = models.ForeignKey(Member, models.DO_NOTHING,db_column='member_id')
    member_ref = models.CharField(max_length=30)
    branch = models.ForeignKey(Branch, models.DO_NOTHING,db_column='branch_id')
    branch_ref = models.CharField(max_length=30)
    ministry = models.ForeignKey(Ministry, models.DO_NOTHING,db_column='ministry_id')
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'member_branch_ministry'
        unique_together = (('member', 'branch', 'ministry', 'start_date'),)


class MemberEducation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    member = models.ForeignKey(Member, models.DO_NOTHING,db_column='member_id')
    member_ref = models.CharField(max_length=30)
    education_level= models.ForeignKey(Educationlevel, models.DO_NOTHING,db_column='level_id')
    level_ref = models.CharField(max_length=20)
    institution= models.ForeignKey(Institution, models.DO_NOTHING,db_column='institution_id')
    institution_ref = models.CharField(max_length=30, blank=True, null=True)
    certificate = models.BinaryField(blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'member_education'
        unique_together = (('member', 'education_level'),)


class MemberOccupation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    member = models.ForeignKey(Member, models.DO_NOTHING,db_column='member_id')
    member_ref = models.CharField(max_length=30)
    occupation_type = models.ForeignKey(Occupationtype, models.DO_NOTHING,db_column='occupation_type_id')
    company_name = models.CharField(max_length=150, blank=True, null=True)
    specialisation = models.CharField(max_length=100, blank=True, null=True)
    type_of_work = models.CharField(max_length=100, blank=True, null=True)
    type_of_business = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'member_occupation'
        unique_together = (('member', 'occupation_type'),)


class AttendanceService(models.Model):
    SERVICE_TYPE_CHOICES = (
        ("SUNDAY", "Sunday Service"),
        ("MIDWEEK", "Midweek Service"),
        ("PRAYER", "Prayer Service"),
        ("YOUTH", "Youth Service"),
        ("SPECIAL", "Special Service"),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    service_date = models.DateField()
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES, default="SUNDAY")
    preacher_name = models.CharField(max_length=120, default="TBD")
    branch = models.ForeignKey(Branch, models.DO_NOTHING, db_column="branch_id")
    branch_ref = models.CharField(max_length=30, blank=True, null=True)
    children_male_count = models.PositiveIntegerField(default=0)
    children_female_count = models.PositiveIntegerField(default=0)
    adults_male_count = models.PositiveIntegerField(default=0)
    adults_female_count = models.PositiveIntegerField(default=0)
    saved_male_count = models.PositiveIntegerField(default=0)
    saved_female_count = models.PositiveIntegerField(default=0)
    notes = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = "attendance_service"
        unique_together = (("branch", "service_type", "service_date"),)
        ordering = ["-service_date", "-created_at"]

    def __str__(self):
        return f"{self.get_service_type_display()} - {self.service_date}"

    @property
    def total_children(self):
        return (self.children_male_count or 0) + (self.children_female_count or 0)

    @property
    def total_adults(self):
        return (self.adults_male_count or 0) + (self.adults_female_count or 0)

    @property
    def total_attendance(self):
        return self.total_children + self.total_adults

    @property
    def total_saved(self):
        return (self.saved_male_count or 0) + (self.saved_female_count or 0)

    def save(self, *args, **kwargs):
        if self.branch and not self.branch_ref:
            self.branch_ref = self.branch.branch_ref
        super().save(*args, **kwargs)


class AttendanceRecord(models.Model):
    STATUS_CHOICES = (
        ("PRESENT", "Present"),
        ("ABSENT", "Absent"),
        ("LATE", "Late"),
        ("EXCUSED", "Excused"),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    service = models.ForeignKey(AttendanceService, models.DO_NOTHING, related_name="records")
    member = models.ForeignKey(Member, models.DO_NOTHING, db_column="member_id")
    member_ref = models.CharField(max_length=30)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default="PRESENT")
    check_in_time = models.DateTimeField(blank=True, null=True)
    notes = models.CharField(max_length=255, blank=True, null=True)
    recorded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = "attendance_record"
        unique_together = (("service", "member"),)
        ordering = ["member_ref"]

    def __str__(self):
        return f"{self.member_ref} - {self.service}"

    def save(self, *args, **kwargs):
        if self.member and not self.member_ref:
            self.member_ref = self.member.member_ref
        super().save(*args, **kwargs)
