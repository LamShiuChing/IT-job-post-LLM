SECTOR_MAP = {
    "US": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
    "UK": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
    "CA": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
    "DE": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
}


def canonical_sectors() -> list[str]:
    return ["software_dev", "nursing", "retail"]


def it_subsector_canonicals() -> list[str]:
    return ["software_dev", "it_infra", "it_systems", "data_analytics"]


def indeed_name(country: str, canonical: str) -> str:
    return SECTOR_MAP[country][canonical]
