import random
from datetime import date, timedelta
import uuid

from django.core.management.base import BaseCommand
from django.db.models import Sum

from apps.global_setup.models import Branch, Department, Ministry, Position, Region
from apps.finance.models import AccountingDonor, AccountingPledge, AccountingProject
from apps.membership.models import Member, MemberBranch


class Command(BaseCommand):
    help = "Seed dummy region/branch/member data for development"

    first_names = [
        "James", "Mary", "John", "Sarah", "Daniel", "Grace", "David", "Ruth", "Samuel", "Esther",
        "Joseph", "Rebecca", "Paul", "Lydia", "Peter", "Deborah", "Michael", "Naomi", "Joshua", "Hannah",
    ]
    last_names = [
        "Mwangi", "Otieno", "Kamau", "Njeri", "Achieng", "Kiplagat", "Wanjiru", "Mutiso", "Atieno", "Kariuki",
    ]

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding dummy setup + membership data..."))

        regions = self._seed_regions()
        branches = self._seed_branches(regions)
        self._seed_departments()
        self._seed_ministries()
        self._seed_positions()
        members = self._seed_members(branches)
        self._seed_finance(branches, members)

        self.stdout.write(self.style.SUCCESS("Dummy data seeded successfully."))

    def _seed_regions(self):
        seed = [
            ("RGN001", "Central Region", "Kanda ya Kati"),
            ("RGN002", "Coastal Region", "Kanda ya Pwani"),
            ("RGN003", "Western Region", "Kanda ya Magharibi"),
        ]
        regions = []
        for ref, name1, name2 in seed:
            region, _ = Region.objects.get_or_create(
                region_ref=ref,
                defaults={"name_lang1": name1, "name_lang2": name2},
            )
            regions.append(region)
        return regions

    def _seed_branches(self, regions):
        branch_seed = [
            ("BR001", "Main Sanctuary", regions[0]),
            ("BR002", "East Fellowship", regions[1]),
            ("BR003", "West Revival Center", regions[2]),
        ]
        branches = []
        for idx, (ref, name, region) in enumerate(branch_seed, start=1):
            branch, _ = Branch.objects.get_or_create(
                branch_ref=ref,
                defaults={
                    "name_lang1": name,
                    "region": region,
                    "region_ref": region.region_ref,
                    "latitude": -1.28 + (idx * 0.03),
                    "longitude": 36.82 + (idx * 0.03),
                    "is_collection": idx == 1,
                    "date_created": date.today() - timedelta(days=700 - (idx * 30)),
                },
            )
            branches.append(branch)
        return branches

    def _seed_departments(self):
        for ref, name in [("DPT001", "Youth"), ("DPT002", "Women Fellowship"), ("DPT003", "Men Fellowship")]:
            Department.objects.get_or_create(
                department_ref=ref,
                defaults={"name_lang1": name, "name_lang2": name, "leadership_type": "ELECTED"},
            )

    def _seed_ministries(self):
        for name in ["Choir", "Ushering", "Media", "Intercessory"]:
            Ministry.objects.get_or_create(name_lang1=name, defaults={"name_lang2": name})

    def _seed_positions(self):
        for name in ["Elder", "Deacon", "Secretary", "Treasurer"]:
            Position.objects.get_or_create(name_lang1=name, defaults={"name_lang2": name})

    def _seed_members(self, branches):
        target_count = 30
        existing = Member.objects.count()

        for i in range(existing, target_count):
            serial = i + 1
            first = random.choice(self.first_names)
            last = random.choice(self.last_names)
            gender = random.choice(["Male", "Female", "Other"])
            member = Member.objects.create(
                full_name=f"{first} {last}",
                gender=gender,
                date_of_birth=date.today() - timedelta(days=random.randint(16 * 365, 70 * 365)),
                country_of_birth="Kenya",
                region_of_birth=random.choice(["Nairobi", "Mombasa", "Kisumu", "Eldoret"]),
                district_of_birth=random.choice(["West", "East", "Central"]),
                email=f"{first.lower()}.{last.lower()}{serial}@example.org",
                phone_number=f"+2547{random.randint(10000000, 99999999)}",
                date_of_salvation=date.today() - timedelta(days=random.randint(30, 5000)),
                completed_growth_class=random.choice([True, False]),
                growth_class_level=random.choice(["Level 1", "Level 2", "Level 3"]),
                water_baptised=random.choice([True, False]),
                holy_spirit_baptised=random.choice([True, False]),
                num_child=random.randint(0, 5),
                num_dependant=random.randint(0, 4),
            )

            branch = random.choice(branches)
            MemberBranch.objects.get_or_create(
                member=member,
                branch=branch,
                defaults={
                    "member_ref": member.member_ref,
                    "branch_ref": branch.branch_ref,
                    "start_date": date.today() - timedelta(days=random.randint(30, 3650)),
                    "church_zone": random.choice(["North", "South", "East", "West"]),
                    "church_cell": random.choice(["A1", "B2", "C3", "D4"]),
                    "street_residence": random.choice(["Palm Street", "Victory Rd", "Grace Ave", "Hope Lane"]),
                    "house_number": str(random.randint(1, 400)),
                    "postal_address": f"P.O. Box {random.randint(100, 9999)}",
                },
            )

        return list(Member.objects.order_by("id")[:target_count])

    def _seed_finance(self, branches, members):
        donor_target = 12
        for index in range(donor_target):
            name = f"Donor {index + 1:02d}"
            AccountingDonor.objects.get_or_create(
                full_name=name,
                defaults={
                    "id": uuid.uuid4(),
                    "donor_type": random.choice(["Individual", "Church", "Corporate"]),
                    "member": random.choice(members) if index % 2 == 0 and members else None,
                    "phone": f"+2547{random.randint(10000000, 99999999)}",
                    "address": random.choice(["Nairobi", "Mombasa", "Kisumu", "Arusha"]),
                    "contact_person": random.choice(["Admin Office", "Treasurer", "Coordinator"]),
                },
            )

        projects_seed = [
            ("PRJ001", "Church Expansion"),
            ("PRJ002", "Youth Center Renovation"),
            ("PRJ003", "Media Studio Upgrade"),
            ("PRJ004", "Missions Outreach"),
            ("PRJ005", "Children Wing Development"),
            ("PRJ006", "Community Food Drive"),
        ]
        projects = []
        today = date.today()
        for idx, (code, name) in enumerate(projects_seed):
            branch = branches[idx % len(branches)]
            project, _ = AccountingProject.objects.get_or_create(
                project_code=code,
                defaults={
                    "id": uuid.uuid4(),
                    "branch": branch,
                    "branch_ref": branch.branch_ref,
                    "project_name": name,
                    "project_description": f"{name} campaign",
                    "start_date": today - timedelta(days=240 - (idx * 20)),
                    "end_date": today + timedelta(days=120 + (idx * 15)),
                    "target_amount": float(random.randint(50000, 180000)),
                    "total_pledged": 0,
                    "total_collected": 0,
                    "is_open": idx < 4,
                },
            )
            projects.append(project)

        donors = list(AccountingDonor.objects.order_by("full_name")[:donor_target])
        months = []
        for back in range(7, -1, -1):
            month_cursor = today - timedelta(days=back * 30)
            months.append(month_cursor.replace(day=min(15, month_cursor.day)))

        for project in projects:
            project_donors = random.sample(donors, k=min(4, len(donors)))
            for i, donor in enumerate(project_donors):
                pledge_date = months[(i + random.randint(0, 7)) % len(months)]
                pledge_amount = float(random.randint(3000, 20000))
                paid_amount = round(pledge_amount * random.uniform(0.35, 1.0), 2)
                AccountingPledge.objects.get_or_create(
                    donor=donor,
                    project=project,
                    defaults={
                        "id": uuid.uuid4(),
                        "income_account": None,
                        "pledge_code": f"PLG-{project.project_code}-{i + 1:02d}",
                        "pledge_description": f"Support for {project.project_name}",
                        "pledge_amount": pledge_amount,
                        "paid_amount": paid_amount,
                        "balance": round(max(pledge_amount - paid_amount, 0), 2),
                        "pledge_date": pledge_date,
                        "currency_ref": "TZS",
                        "branch": project.branch,
                        "branch_ref": project.branch_ref,
                    },
                )

            agg = AccountingPledge.objects.filter(project=project).aggregate(
                pledged_total=Sum("pledge_amount"),
                collected_total=Sum("paid_amount"),
            )
            project.total_pledged = agg["pledged_total"] or 0
            project.total_collected = agg["collected_total"] or 0
            project.save(update_fields=["total_pledged", "total_collected"])
