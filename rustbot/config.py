"""Settings read from environment variables (or a .env file during development)."""
from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    """Process settings. Only DISCORD_TOKEN is required; everything else has a default."""
    discord_token: str
    battlemetrics_token: str | None
    state_path: str
    poll_interval: int
    log_level: str
    data_path: str
    database_url: str
    steam_api_key: str | None = None

    @classmethod
    def from_env(cls) -> "Settings":
        token = os.environ.get("DISCORD_TOKEN", "")
        if not token:
            raise RuntimeError("DISCORD_TOKEN is required")
        # Never below 10 s so BattleMetrics is not flooded.
        interval = max(10, int(os.environ.get("RUST_POLL_INTERVAL_SECONDS", "10")))
        return cls(
discord_token=token,battlemetrics_token=os.environ.get("BATTLEMETRICS_TOKEN"),state_path=os.environ.get("RUST_TRACKER_STATE_PATH", "/data/rustbot.sqlite3"),
poll_interval=interval,
log_level=os.environ.get("RUST_LOG_LEVEL", "INFO"),
data_path=os.environ.get("RUST_DATA_PATH", "data/rust_catalog.yml"),
database_url=os.environ.get("DATABASE_URL"),
steam_api_key=os.environ.get("STEAM_API_KEY") or None,
)
