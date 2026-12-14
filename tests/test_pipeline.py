"""Tests for the Elasticsearch pipeline with a mocked client (no live ES)."""

import hashlib
import warnings
from datetime import datetime
from unittest.mock import patch

import pytest
from scrapy.pipelines import ItemPipelineManager
from scrapy.utils.test import get_crawler

from edu_spiders.items import Course
from edu_spiders.pipelines import ElasticsearchPipeline


@pytest.fixture
def pipeline():
    with patch("edu_spiders.pipelines.Elasticsearch"):
        yield ElasticsearchPipeline()


def test_connects_to_local_elasticsearch_by_default():
    with patch("edu_spiders.pipelines.Elasticsearch") as mock_es_cls:
        pipeline = ElasticsearchPipeline.from_crawler(get_crawler())

    mock_es_cls.assert_called_once_with("http://localhost:9200")
    assert pipeline.index == "edu"


def test_url_and_index_come_from_settings():
    crawler = get_crawler(settings_dict={"ELASTICSEARCH_URL": "http://es:9200", "ELASTICSEARCH_INDEX": "courses"})

    with patch("edu_spiders.pipelines.Elasticsearch") as mock_es_cls:
        pipeline = ElasticsearchPipeline.from_crawler(crawler)

    mock_es_cls.assert_called_once_with("http://es:9200")
    assert pipeline.index == "courses"


def test_loads_without_scrapy_deprecation_warnings():
    crawler = get_crawler(settings_dict={"ITEM_PIPELINES": {"edu_spiders.pipelines.ElasticsearchPipeline": 300}})

    with patch("edu_spiders.pipelines.Elasticsearch"), warnings.catch_warnings():
        warnings.simplefilter("error")
        manager = ItemPipelineManager.from_crawler(crawler)

    assert [type(mw) for mw in manager.middlewares] == [ElasticsearchPipeline]


def test_get_id_hashes_id_and_title(pipeline):
    item = Course(id="CS 111", title="Intro")

    expected = hashlib.md5(b"CS 111Intro").hexdigest()
    assert pipeline.get_id(item) == expected


def test_get_id_returns_none_when_fields_missing(pipeline):
    assert pipeline.get_id(Course(title="Intro")) is None
    assert pipeline.get_id(Course(id="CS 111")) is None
    assert pipeline.get_id(Course()) is None


def test_process_item_indexes_document(pipeline):
    item = Course(id="CS 111", title="Intro", description="A course.")

    result = pipeline.process_item(item)

    assert result is item
    assert isinstance(item["timestamp"], datetime)
    pipeline.es.index.assert_called_once()
    kwargs = pipeline.es.index.call_args.kwargs
    assert kwargs["index"] == "edu"
    assert kwargs["id"] == hashlib.md5(b"CS 111Intro").hexdigest()
    assert kwargs["document"]["title"] == "Intro"
    assert kwargs["document"]["description"] == "A course."


def test_close_spider_closes_client(pipeline):
    pipeline.close_spider()

    pipeline.es.close.assert_called_once_with()


def test_course_item_fields():
    expected = {"site", "institute", "id", "title", "description", "credits", "category", "timestamp"}

    assert set(Course.fields) == expected
