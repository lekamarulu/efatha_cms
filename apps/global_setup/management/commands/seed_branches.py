from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Optional

from django.core.management.base import BaseCommand
from django.db import transaction

from apps.global_setup.models import Branch, Region


@dataclass(frozen=True)
class RegionSeed:
    region_ref: str
    name_lang1: str
    name_lang2: Optional[str] = None


@dataclass(frozen=True)
class BranchSeed:
    branch_ref: str
    name_lang1: str
    region_ref: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    is_collection: Optional[bool] = False
    date_created: Optional[date] = None


REGIONS = [
    RegionSeed("REG-001", "Central", "Kati"),
    RegionSeed("REG-002", "Coastal", "Pwani"),
    RegionSeed("REG-003", "Lake", "Ziwa"),
]

BRANCHES = [
    BranchSeed("BR-001", "Central HQ", "REG-001", -6.7924, 39.2083, False, date(2026, 2, 1)),
    BranchSeed("BR-002", "Central West", "REG-001", -6.8102, 39.2783, False, date(2026, 2, 2)),
    BranchSeed("BR-003", "Coastal East", "REG-002", -6.8290, 39.2894, False, date(2026, 2, 3)),
    BranchSeed("BR-004", "Lake North", "REG-003", -2.5164, 32.9172, False, date(2026, 2, 4)),
]


class Command(BaseCommand):
    help = "Seed sample regions and branches. Safe to re-run; only fills missing fields."

    def handle(self, *args, **options):
        with transaction.atomic():
            region_map = {}
            for seed in REGIONS:
                region, created = Region.objects.get_or_create(
                    region_ref=seed.region_ref,
                    defaults={
                        "name_lang1": seed.name_lang1,
                        "name_lang2": seed.name_lang2,
                    },
                )
                if not created:
                    updates = {}
                    if not region.name_lang1 and seed.name_lang1:
                        updates["name_lang1"] = seed.name_lang1
                    if not region.name_lang2 and seed.name_lang2:
                        updates["name_lang2"] = seed.name_lang2
                    if updates:
                        Region.objects.filter(pk=region.pk).update(**updates)
                        region.refresh_from_db(fields=list(updates.keys()))
                region_map[seed.region_ref] = region

            created_count = 0
            updated_count = 0
            for seed in BRANCHES:
                region = region_map.get(seed.region_ref)
                if region is None:
                    continue

                branch, created = Branch.objects.get_or_create(
                    branch_ref=seed.branch_ref,
                    defaults={
                        "name_lang1": seed.name_lang1,
                        "region": region,
                        "region_ref": seed.region_ref,
                        "latitude": seed.latitude,
                        "longitude": seed.longitude,
                        "is_collection": seed.is_collection,
                        "date_created": seed.date_created,
                    },
                )
                if created:
                    created_count += 1
                    continue

                updates = {}
                if not branch.name_lang1 and seed.name_lang1:
                    updates["name_lang1"] = seed.name_lang1
                if not branch.region_id and region:
                    updates["region"] = region
                if not branch.region_ref and seed.region_ref:
                    updates["region_ref"] = seed.region_ref
                if branch.latitude is None and seed.latitude is not None:
                    updates["latitude"] = seed.latitude
                if branch.longitude is None and seed.longitude is not None:
                    updates["longitude"] = seed.longitude
                if branch.is_collection is None and seed.is_collection is not None:
                    updates["is_collection"] = seed.is_collection
                if branch.date_created is None and seed.date_created is not None:
                    updates["date_created"] = seed.date_created

                if updates:
                    Branch.objects.filter(pk=branch.pk).update(**updates)
                    updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded branches. Created: {created_count}, updated (filled blanks): {updated_count}."
            )
        )
