import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_homepage_is_real_browser_application():
    response = client.get("/")
    assert response.status_code == 200
    assert "Evolve" in response.text
    assert "<title>Evolve — Autonomous Privacy Operations</title>" in response.text
    assert "Mission control" in response.text
    assert 'id="inspect"' in response.text
    assert 'id="approve"' in response.text
    assert "async function revoke(consentId)" in response.text
    assert '/api/consents/"+encodeURIComponent(consentId)+"/revoke' in response.text


def test_public_agent_artifacts_are_json_and_cors_enabled():
    manifest = client.get("/agent-manifest.json")
    network = client.get("/privacy_pilot.network.json")
    links = client.get("/links.json")

    assert manifest.status_code == network.status_code == links.status_code == 200
    assert manifest.headers["access-control-allow-origin"] == "*"
    assert network.headers["access-control-allow-origin"] == "*"
    assert links.headers["access-control-allow-origin"] == "*"

    manifest_data = manifest.json()
    assert manifest_data["networks"][0]["name"] == "privacy_pilot"
    assert manifest_data["networks"][0]["front_man"] == "privacy_pilot_assistant"
    assert manifest_data["networks"][0]["hocon"] == "./privacy_pilot.network.json"

    network_data = network.json()
    agent_names = {agent["name"] for agent in network_data["tools"]}
    assert {"privacy_pilot_assistant", "risk_analyst", "consent_advisor"} <= agent_names


def test_public_artifacts_support_cross_origin_preflight():
    response = client.options(
        "/agent-manifest.json",
        headers={"Origin": "https://peer.example", "Access-Control-Request-Method": "GET"},
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "*"


def test_browser_runtime_and_site_modules_are_served():
    for path in (
        "/web/site.js",
        "/runtime/index.js",
        "/runtime/engine.js",
        "/runtime/runner.js",
        "/runtime/sandbox-worker.js",
        "/runtime/generated/agent-runner.bundle.js",
    ):
        response = client.get(path)
        assert response.status_code == 200, path
        assert len(response.content) > 100, path


def test_manifest_registers_real_privacy_actions():
    manifest = client.get("/agent-manifest.json").json()
    assert manifest["actions"]["module"] == "./web/site-actions.js"
    assert set(manifest["actions"]["agentTools"]) == {
        "get_privacy_summary",
        "inspect_privacy_request",
    }
    assert client.get("/web/site-actions.js").status_code == 200
    network = client.get("/privacy_pilot.network.json").json()
    tool_names = {tool.get("name") for tool in network["tools"]}
    assert {
        "website_get_privacy_summary",
        "website_inspect_privacy_request",
    } <= tool_names


def test_optional_peer_link_is_consent_gated_and_private_by_default():
    manifest = client.get("/agent-manifest.json").json()
    assert manifest["peer_policy"]["mode"] == "open"
    assert "metadata-only fetch" in manifest["peer_policy"]["note"]
    assert "separate explicit visitor approval" in manifest["peer_policy"]["note"]
    network = client.get("/privacy_pilot.network.json").json()
    assert "privacy_rights_advisor" in network["link_slots"]
    front = next(t for t in network["tools"] if t["name"] == "privacy_pilot_assistant")
    assert "privacy_rights_advisor" in front["tools"]
    assert "never share passport IDs" in front["instructions"]
    assert "obtain explicit approval before each third-party task" in front["instructions"]



def test_default_inference_requires_server_key(monkeypatch):
    import app.main as main
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    response = client.post("/default-llm/v1/chat/completions", json={
        "model": "ignored",
        "messages": [{"role": "user", "content": "hello"}],
        "stream": True,
    })
    assert response.status_code == 503
    assert "not configured" in response.json()["detail"]
