"""Offline consistency tests for the Neo4j graph definition."""
from ml.build_graph import REGULATIONS, RELATIONSHIPS
from ml.regulation_registry import REGULATIONS as REGISTRY, RELATIONSHIPS as REGISTRY_RELATIONSHIPS


def test_graph_nodes_match_canonical_registry():
    graph_by_id = {item["id"]: item for item in REGULATIONS}
    registry_by_id = {item.id: item for item in REGISTRY}
    assert set(graph_by_id) == set(registry_by_id)
    for reg_id, source in registry_by_id.items():
        node = graph_by_id[reg_id]
        assert node["name"] == source.name
        assert node["year"] == source.year
        assert node["family"] == source.family
        assert node["scope"] == source.scope
        assert node["phased"] is source.phased
        assert node["effective_from"] == (
            source.effective_from.isoformat() if source.effective_from else None
        )


def test_graph_supersession_edges_match_canonical_registry():
    assert set(RELATIONSHIPS) == set(REGISTRY_RELATIONSHIPS)
    assert ("rbi_kyc_2025", "SUPERSEDES", "rbi_kyc_2016") in RELATIONSHIPS
    assert ("rbi_fraud_2026", "SUPERSEDES", "rbi_fraud_2024") in RELATIONSHIPS


def test_every_graph_relationship_references_known_nodes():
    node_ids = {item["id"] for item in REGULATIONS}
    assert all(source in node_ids and target in node_ids
               for source, _, target in RELATIONSHIPS)
