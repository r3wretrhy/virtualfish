import os


def test_upgrade_missing_env(vf):
    out, _ = vf.run("vf upgrade doesnotexist", expected_exit_codes=(0,))
    assert b"does not exist" in out
    assert b"broken" not in out
    assert "doesnotexist" not in os.listdir(vf.homedir + "/.virtualenvs")


def test_upgrade_rebuild_missing_env(vf):
    out, _ = vf.run("vf upgrade --rebuild doesnotexist", expected_exit_codes=(0,))
    assert b"does not exist" in out
    assert "doesnotexist" not in os.listdir(vf.homedir + "/.virtualenvs")
