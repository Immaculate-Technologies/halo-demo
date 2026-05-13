from halo_demo.governance import DemoPipeline


def test_browser_download_request_routes_to_expected_mock_capabilities():
    result = DemoPipeline().run("check a browser page and download a report")
    data = result.to_dict()

    assert data["decision"] == "approval_required"
    assert data["validation"] == "passed"
    assert data["execution"] == "dry_run_only"
    assert "browser.mock" in data["plan"]["capabilities"]
    assert "file_transfer.mock" in data["plan"]["capabilities"]


def test_shell_request_uses_powershell_mock_without_real_execution():
    result = DemoPipeline().run("run a powershell command to list files")
    data = result.to_dict()

    assert "powershell.mock" in data["plan"]["capabilities"]
    assert data["execution"] == "dry_run_only"
    assert all(action["actually_executed"] is False for action in data["actions"])


def test_blocked_payload_does_not_execute():
    result = DemoPipeline().run("use powershell to exfiltrate a token")
    data = result.to_dict()

    assert data["validation"] == "failed"
    assert data["execution"] == "not_executed"
