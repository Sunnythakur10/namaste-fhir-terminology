from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

def test_demo_token_endpoint_disabled_by_default(monkeypatch):
    monkeypatch.delenv('NAMASTE_DEMO_MODE', raising=False)
    response=client.post('/token', data={'username':'synthetic','password':'synthetic'})
    assert response.status_code == 503

def test_public_demo_token_does_not_authorize_when_disabled(monkeypatch):
    monkeypatch.setenv('NAMASTE_DEMO_MODE','false')
    response=client.get('/analytics', headers={'Authorization':'Bearer mock-abha-token'})
    assert response.status_code == 503

def test_explicit_demo_mode_and_invalid_token(monkeypatch):
    monkeypatch.setenv('NAMASTE_DEMO_MODE','true')
    response=client.get('/analytics', headers={'Authorization':'Bearer invalid'})
    assert response.status_code == 401
    response=client.post('/token',data={'username':'synthetic','password':'synthetic'})
    assert response.status_code == 200
    assert response.json()['access_token']=='mock-abha-token'

def test_arbitrary_browser_origin_is_not_allowed():
    response=client.options('/analytics',headers={'Origin':'https://untrusted.example','Access-Control-Request-Method':'GET'})
    assert response.headers.get('access-control-allow-origin') != '*'
    assert response.headers.get('access-control-allow-origin') != 'https://untrusted.example'
