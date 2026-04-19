SECTOR_MAP = {
    "US": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
    "UK": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
    "CA": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
    "DE": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
}


def canonical_sectors() -> list[str]:
    return ["software_dev", "nursing", "retail"]


def indeed_name(country: str, canonical: str) -> str:
    return SECTOR_MAP[country][canonical]
