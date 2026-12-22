"""Chat-only deployments must never send chat credentials to embeddings."""

from unittest.mock import MagicMock

import pytest

from app.knowledge import milvus


def test_chat_key_does_not_authorize_embedding_requests(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "chat-only-test-key")
    monkeypatch.setattr(milvus.settings.embedding, "openai_api_key", None)
    client = MagicMock()
    monkeypatch.setattr(milvus, "OpenAI", client)
    store = milvus.MilvusStore.__new__(milvus.MilvusStore)

    with pytest.raises(ValueError, match="Missing API key"):
        store._embed_openai(["policy"])

    client.assert_not_called()


def test_search_without_embedding_credentials_returns_no_evidence(monkeypatch):
    monkeypatch.setattr(milvus.settings.embedding, "openai_api_key", None)
    store = milvus.MilvusStore.__new__(milvus.MilvusStore)
    store.backend = "openai"
    store.collection = MagicMock()
    store._embed_texts = MagicMock()

    assert store.search("policy") == ([], [])
    store._embed_texts.assert_not_called()
    store.collection.search.assert_not_called()


def test_dedicated_embedding_credentials_are_used(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "chat-only-test-key")
    monkeypatch.setattr(milvus.settings.embedding, "openai_api_key", "embedding-test-key")
    monkeypatch.setattr(milvus.settings.embedding, "openai_base_url", "https://embeddings.example/v1")
    client = MagicMock()
    monkeypatch.setattr(milvus, "OpenAI", client)
    client.return_value.embeddings.create.return_value.data = [MagicMock(embedding=[1.0, 0.0])]
    store = milvus.MilvusStore.__new__(milvus.MilvusStore)
    store.model_name = "embedding-test-model"

    assert store._embed_openai(["policy"]).tolist() == [[1.0, 0.0]]
    client.assert_called_once_with(api_key="embedding-test-key", base_url="https://embeddings.example/v1")
    client.return_value.embeddings.create.assert_called_once_with(model="embedding-test-model", input=["policy"])
