import pytest


@pytest.mark.parametrize(
    "version,reference,expected",
    [
        ("4.0.0", "3.9.0", 0),
        ("3.13.1", "2.7.18", 0),
        ("3.10.0", "3.9.0", 0),
        ("3.9.0", "3.10.0", 1),
        ("2.7.18", "3.0.0", 1),
        ("3.9.1", "3.9.0", 0),
        ("3.9.0", "3.9.1", 1),
        ("3.9.0", "3.9.0", 0),
    ],
)
def test_compare_py_versions(vf, version, reference, expected):
    _, _ = vf.run(
        "__vfsupport_compare_py_versions %s %s" % (version, reference),
        expected_exit_codes=(expected,),
    )
