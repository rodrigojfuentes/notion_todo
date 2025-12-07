"""Constants for notion_todo."""
from logging import Logger, getLogger

LOGGER: Logger = getLogger(__package__)

NAME = "Notion ToDo"
DOMAIN = "notion_todo"
VERSION = "0.0.1"
ATTRIBUTION = "Data provided by https://api.notion.com/v1"
NOTION_URL = "https://api.notion.com/v1"
NOTION_VERSION = "2025-09-03"
CONF_DATABASE_ID = "database_id"
TASK_DATE_PROPERTY = "%3B%3A%7Dz"
TASK_ASSIGNEE_PROPERTY = "IrEw"
TASK_STATUS_PROPERTY = "Yz%7Cr"
TASK_DESCRIPTION_PROPERTY = "notion%3A%2F%2Ftasks%2Fai_summary_property"
