import os


def test_upgrade_rebuild_preserves_project_file(vf):
    vf.run("vf new test")
    vf.run("vf deactivate")
    project_file = os.path.join(vf.homedir, ".virtualenvs", "test", ".project")
    with open(project_file, "w") as f:
        f.write("/tmp/someproject\n")
    vf.run("vf upgrade --rebuild test")
    assert os.path.exists(project_file)
    with open(project_file) as f:
        assert f.read().strip() == "/tmp/someproject"
