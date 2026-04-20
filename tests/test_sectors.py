from src.sectors import SECTOR_MAP, canonical_sectors, indeed_name, it_subsector_canonicals


def test_canonical_sectors():
    assert canonical_sectors() == ["software_dev", "nursing", "retail"]


def test_sector_map_covers_four_countries():
    assert set(SECTOR_MAP.keys()) == {"US", "UK", "CA", "DE"}


def test_every_country_has_all_three_sectors():
    for country, m in SECTOR_MAP.items():
        assert {"software_dev", "nursing", "retail"} <= set(m.keys()), country


def test_indeed_name_lookup():
    name = indeed_name("US", "software_dev")
    assert isinstance(name, str) and name


def test_it_subsector_canonicals_list():
    assert it_subsector_canonicals() == [
        "software_dev",
        "it_infra",
        "it_systems",
        "data_analytics",
    ]


def test_all_countries_have_it_subsectors():
    required = ["software_dev", "it_infra", "it_systems", "data_analytics"]
    for cc in ["US", "UK", "CA", "DE"]:
        for key in required:
            assert key in SECTOR_MAP[cc], f"{cc} missing {key}"


def test_it_subsector_indeed_labels():
    assert indeed_name("US", "it_infra") == "IT Infrastructure, Operations & Support"
    assert indeed_name("UK", "it_systems") == "IT Systems & Solutions"
    assert indeed_name("CA", "data_analytics") == "Data & Analytics"
    assert indeed_name("DE", "it_infra") == "IT Infrastructure, Operations & Support"


def test_v1_keys_still_present():
    for cc in ["US", "UK", "CA", "DE"]:
        for key in ["software_dev", "nursing", "retail"]:
            assert key in SECTOR_MAP[cc]
