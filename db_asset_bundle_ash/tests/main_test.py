from db_asset_bundle_ash import main


def test_find_all_taxis():
    taxis = main.find_all_taxis()
    assert taxis.count() > 5
