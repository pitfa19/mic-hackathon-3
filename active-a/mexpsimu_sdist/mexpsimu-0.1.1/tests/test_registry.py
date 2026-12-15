import pytest

from mexpsimu.exceptions import DatasetNotFoundError
from mexpsimu.registry import (
    default_data_dir,
    discover_datasets,
    list_presets,
    parse_scan_size_um,
    resolve_dataset_path,
)


def test_list_presets_finds_bundled_datasets():
    presets = list_presets()
    assert presets == [
        "PTO_BEPS_1d3um",
        "PTO_BEPS_1d7um",
        "PTO_BEPS_3um",
        "artificial_defect_cAFM",
    ]


def test_discover_datasets_maps_names_to_paths():
    datasets = discover_datasets()
    assert set(datasets) == {
        "PTO_BEPS_1d3um",
        "PTO_BEPS_1d7um",
        "PTO_BEPS_3um",
        "artificial_defect_cAFM",
    }
    for path in datasets.values():
        assert path.is_file()
        assert path.parent == default_data_dir()


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("PTO_BEPS_1d3um.npz", 1.3),
        ("PTO_BEPS_1d7um.npz", 1.7),
        ("PTO_BEPS_3um.npz", 3.0),
        ("no_size_here.npz", None),
        ("artificial_defect_cAFM.npz", None),
    ],
)
def test_parse_scan_size_um(name, expected):
    assert parse_scan_size_um(name) == expected


def test_resolve_dataset_path_by_preset_name():
    path = resolve_dataset_path("PTO_BEPS_1d3um")
    assert path.name == "PTO_BEPS_1d3um.npz"


def test_resolve_dataset_path_unknown_raises():
    with pytest.raises(DatasetNotFoundError):
        resolve_dataset_path("does_not_exist")
