"""Sanity checks for the Scrapy project settings."""

from scrapy.settings import Settings

from edu_spiders import settings


def test_project_identity():
    assert settings.BOT_NAME == "edu_spiders"
    assert settings.SPIDER_MODULES == ["edu_spiders.spiders"]
    assert settings.NEWSPIDER_MODULE == "edu_spiders.spiders"


def test_crawl_politeness():
    assert settings.AUTOTHROTTLE_ENABLED is True
    assert settings.CONCURRENT_REQUESTS_PER_DOMAIN == 5
    assert settings.DEPTH_LIMIT == 4
    assert settings.DOWNLOAD_TIMEOUT == 15


def test_obeys_robots_with_honest_user_agent():
    assert settings.ROBOTSTXT_OBEY is True
    assert "edu-spiders" in settings.USER_AGENT
    assert "Mozilla" not in settings.USER_AGENT


def test_feed_export_encoding():
    assert settings.FEED_EXPORT_ENCODING == "utf-8"


def test_ajaxcrawl_setting_removed():
    # AJAXCRAWL_ENABLED was removed along with Scrapy's AjaxCrawl middleware.
    assert not hasattr(settings, "AJAXCRAWL_ENABLED")


def test_settings_load_into_scrapy():
    loaded = Settings()
    loaded.setmodule("edu_spiders.settings")

    assert loaded.get("BOT_NAME") == "edu_spiders"
    assert loaded.getlist("SPIDER_MODULES") == ["edu_spiders.spiders"]
