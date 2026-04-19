from src.sectors import SECTOR_MAP, canonical_sectors, indeed_name


def test_canonical_sectors():
    assert canonical_sectors() == ["software_dev", "nursing", "retail"]


def test_sector_map_covers_four_countries():
    assert set(SECTOR_MAP.keys()) == {"US", "UK", "CA", "DE"}


def test_every_country_has_all_three_sectors():
    for country, m in SECTOR_MAP.items():
        assert set(m.keys()) == {"software_dev", "nursing", "retail"}, country


def test_indeed_name_lookup():
    name = indeed_name("US", "software_dev")
    assert isinstance(name, str) and name
