from fastapi.testclient import TestClient
from app.main import app


def test_health_and_dashboard():
    with TestClient(app) as client:
        res = client.get("/health")
        assert res.status_code == 200
        assert res.json()["status"] == "ok"

        dash = client.get("/api/dashboard")
        assert dash.status_code == 200
        assert "ornaments" in dash.json()["counts"]


def test_crud_ornaments():
    with TestClient(app) as client:
        payload = {'huid_tag': 'HUID-9K4L2M', 'item_name': 'Bridal Temple Necklace Set', 'purity': '22K 916', 'net_weight_gm': 68.45, 'status': 'Active'}
        created = client.post("/api/ornaments", json=payload)
        assert created.status_code == 201
        item_id = created.json()["id"]

        listed = client.get("/api/ornaments")
        assert listed.status_code == 200
        assert any(r["id"] == item_id for r in listed.json())

        deleted = client.delete(f"/api/ornaments/{item_id}")
        assert deleted.status_code == 204
